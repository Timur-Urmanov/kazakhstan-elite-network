"""Этап 9, только Казахстан: происхождение капитала всех имён панели, расширенная выборка сделок и её смещение, приватизация, проверка должностей,
профессиональные общности, группы по связям на дату, собственность до и после 2019 и 2022 годов, альтернативные причинные модели. Запускается после stage8."""
import json,math,os,re,sys
from collections import Counter,defaultdict
from itertools import combinations
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,networkx as nx
from scipy import stats
import stage7 as S7,stage8 as S8
from stage7 import ANNUAL,POS,YRS,FIRST,EDG,TR,L,save,can,grp,fam,fisher
from sources9 import *
from sources8 import ASSETS8,SRC8
TOP50=S8.TOP50;LAST={n:max(y for y in YRS if n in ANNUAL[y]) for n in FIRST if any(n in ANNUAL[y] for y in YRS)};is_former=lambda n:LAST.get(n,2026)<2026
NAMES=sorted({n for y in YRS for n in ANNUAL[y]});split=lambda s:[x for x in s.split(";") if x]
# ---------- 1. происхождение капитала
DESCR=("торговля","управление","брокерский","продажа прежн")
def origin_registry():
    """Каждое имя панели. Степень: что известно о начале капитала, а не о нынешних активах."""
    R={x["name"]:x for x in L("capital_registry")};F={x["name"]:x for x in L("capital_first_money")};N9={r[0]:r for r in ORIGIN9};I={x["name"]:x for x in L("initial_capital")};out=[]
    for n in NAMES:
        r,f,q=R[n],F.get(n,{}),N9.get(n);g=lambda i:q[i] if q else None
        money=f.get("first_money") if f.get("kind") not in ("не описано","продажа крупного актива") else None;money=None if (money or "").startswith("не описаны") else money;money=money or g(4);biz=f.get("first_business") or r["first_business"] or g(2);year=f.get("first_year") or g(3);asset=r["first_major_asset"]
        kind=f.get("kind") if f.get("kind") not in (None,"не описано") else g(5) if g(5) and g(5)!="не описано" else None
        state="; ".join(x for x in (r["privatisation"] and "приватизация: "+r["privatisation"],r["state_contracts"] and "заказы: "+r["state_contracts"],r["state_aid"] and "помощь: "+r["state_aid"]) if x) or None
        lvl="1. описаны первые деньги" if money and kind!="наёмная работа" else "2. известно первое дело" if biz else "3. известен только первый крупный актив" if asset else "4. известны только другие обстоятельства" if state or r["partners"] or r["inheritance"] or f or q else "5. в прочитанных источниках не найдено"
        src=sorted(set(r["source_ids"])|set(f.get("source_ids",[]))|set((g(7) or "").split()));missing=[a for a,b in (("первые деньги",money),("первое дело",biz),("год начала",year),("первый крупный актив",asset)) if not b]
        own=f.get("level") if money and f.get("first_money") else (q[6] if q else f.get("level") or (I.get(n,{}).get("level") if biz or asset else None))
        out.append(dict(name=n,first_listed=FIRST[n],last_listed=LAST[n],peak_usd_m=max(ANNUAL[y].get(n,0) for y in YRS),degree=lvl,before_business=f.get("before_business") or g(1),first_business=biz,start_year=year,first_money=money,kind=kind,first_major_asset=asset,state_resource=state,inheritance=r["inheritance"] or (kind if kind and kind.startswith("наследование") else None),loan=f.get("loan"),source_level=own if own not in (None,"нет сведений") else "пресса или справка" if src and (biz or asset) else "нет сведений",primary_document=False,missing=missing,source_ids=src,new_this_iteration=n in N9))
    return out
def origin_summary(R):
    T=sum(x["peak_usd_m"] for x in R);c=Counter(x["degree"] for x in R);now=ANNUAL[2026];W=sum(now.values());k=Counter((x["kind"] or "").split(",")[0].split(":")[0].split(";")[0] for x in R if x["kind"])
    big=sorted((x for x in R if x["degree"][0] in "345"),key=lambda x:-x["peak_usd_m"])[:15];st=[x["degree"][0]=="1" for x in R];pk=[x["peak_usd_m"] for x in R]
    u=stats.mannwhitneyu([p for p,s in zip(pk,st) if s],[p for p,s in zip(pk,st) if not s])
    return dict(names=len(R),by_degree=dict(sorted(c.items())),capital_2026_with_first_money=round(sum(now.get(x["name"],0) for x in R if x["degree"][0]=="1")/W,4),capital_2026_nothing=round(sum(now.get(x["name"],0) for x in R if x["degree"][0]=="5")/W,4),kinds=dict(k.most_common()),primary_documents=0,median_peak_described=float(np.median([p for p,s in zip(pk,st) if s])),median_peak_other=float(np.median([p for p,s in zip(pk,st) if not s])),size_difference_p=round(float(u.pvalue),5),largest_without_start=[dict(name=x["name"],peak_usd_m=x["peak_usd_m"],degree=x["degree"]) for x in big],with_state_resource=sum(bool(x["state_resource"]) for x in R),note="«Не найдено» означает «нет в прочитанных источниках». Описанные случаи — это более крупные и более публичные люди, поэтому частоты видов нельзя переносить на всех.")
# ---------- 2. сделки
STATE_T={"Государство","Минфин","Самрук-Қазына","КазМунайГаз"};PROXY={"Halyk Bank":["Т. Кулибаев","Д. Кулибаева"],"Казкоммерцбанк":["Субханбердин"],"Kazakhmys PLC":["Вл. Ким"]};FOREIGN={"Baring Vostok","UniCredit"}
REVIEWED={("Jusan / Alatau City Bank","2025-07"),("Kcell (KC Holding)","2025-10"),("Kcell (KC Holding)","2026-04"),("Корпорация Казахмыс","2025-12-05"),("Казахтелеком","2024-12"),("Меломан-Марвин","2025"),("Unit Telecom","2025-08"),("Unit Telecom","2026-08-03"),("Казфосфат","2021-05-25")}   # уже были в реестре и названы в тех же обзорах Forbes
NO_MOVE=re.compile("дальнейшее не найдено|стоимость не раскрыта|итог не прочитан")
def deals():
    """Одна строка — одна сделка с активом: все продавцы и все покупатели вместе."""
    D=[];m=defaultdict(lambda:[[],[],set()])
    for t in TR:
        k=m[t["asset"],t["date"]]
        if t["seller"] and t["seller"] not in k[0]: k[0].append(t["seller"])
        if t["buyer"] not in k[1]: k[1].append(t["buyer"])
        k[2]|=set(t["source_ids"])
    def add(date,asset,stake,s,b,cls,price,src,route,note=""):
        s=[p for x in s for p in PROXY.get(x,[x])];b=[p for x in b for p in PROXY.get(x,[x])];y=re.search(r"\d{4}",date or "");y=int(y.group()) if y else None;sp=[x for x in s if x in FIRST];bp=[x for x in b if x in FIRST]
        if cls==U and sp and bp and all(fam(x)==fam(z) for x in sp for z in bp): cls=FMLY
        D.append(dict(date=date,year=y,asset=asset,stake=stake,sellers=s,buyers=b,sellers_listed=sp,buyers_listed=bp,recipient=cls,price=price,seller_group_left=bool(sp) and all(is_former(x) for x in sp),any_seller_left=any(is_former(x) for x in sp),buyer_listed_before=[x for x in bp if y and FIRST[x]<=max(y,2013)],route=route,source_ids=src,note=note))
    for (a,d),(s,b,q) in m.items():
        bb=[p for x in b for p in PROXY.get(x,[x])];c=U if any(x in FIRST for x in bb) else G if set(b)&STATE_T else I if set(b)&FOREIGN else O;add(d,a,"",s,b,c,None,sorted(q),"реестр прежних версий")
    for a,b,c,d,e,f,s,x in ASSETS8:
        if s=="реестр" or NO_MOVE.search(c): continue      # перехода собственности источник не подтверждает
        if a=="Нуриева" and "Казкоммерцбанка" in b:      # тот же покупатель и тот же банк в 2015 году: одна сделка
            d0=next(x for x in D if x["asset"]=="Казкоммерцбанк" and x["date"]=="2015");d0["sellers"].append(a);d0["sellers_listed"].append(a);d0["any_seller_left"]=True;d0["source_ids"]=sorted(set(d0["source_ids"])|set(s.split()));continue
        cls=N if not e else U if f else G if e=="государство" else O
        to={"структура Клебанова":["Клебанов"],"Байсеитов и В. Ли":["Байсеитов","В. Ли"]}.get(e,[e] if e else ["не установлен"]);add(d or "",b,c,[a],to,cls,None,s.split(),"поиск по бывшим участникам")
    for d,a,k,s,b,c,p,q,n in DEALS9: add(d,a,k,split(s),split(b),c,p,q.split(),"обзоры Forbes" if set(q.split())&{"D22","D23","P25","P26","FAM26","BNK25"} else "статья о сделке",n)
    for d,a,k,s,b,p,q in BUYS9: add(d,a,k,[s],split(b),U,p,q.split(),"обзоры Forbes" if set(q.split())&{"D22","D23","P25","P26","FAM26","BNK25"} else "статья о сделке")
    for x in D: x["in_forbes_reviews"]=x["route"]=="обзоры Forbes" or (x["asset"],x["date"]) in REVIEWED
    for i,x in enumerate(sorted(D,key=lambda x:(x["year"] or 9999,x["date"],x["asset"])),1): x["id"]=f"T{i:03d}"
    return sorted(D,key=lambda x:x["id"])
def clopper(k,n): return (round(float(stats.beta.ppf(.025,k,n-k+1)),4) if k else 0.,round(float(stats.beta.ppf(.975,k+1,n-k)),4) if k<n else 1.)
def recipient_share(Q,label,reps=4000,seed=9):
    """Доля сделок, в которых актив получил участник рейтингов. Границы: все неизвестные получатели — чужие или свои."""
    Q=[x for x in Q if x["recipient"]!=FMLY];kn=[x for x in Q if x["recipient"]!=N];k=sum(x["recipient"]==U for x in kn);n=len(kn);u=len(Q)-n;c=defaultdict(list);[c["; ".join(sorted(x["sellers_listed"]))].append(x) for x in kn];C=list(c.values());rng=np.random.default_rng(seed);b=[]
    for _ in range(reps):
        q=[x for i in rng.integers(0,len(C),len(C)) for x in C[i]];b.append(sum(x["recipient"]==U for x in q)/len(q))
    per=[sum(x["recipient"]==U for x in q)/len(q) for q in C];lo,hi=clopper(k,n)
    return dict(sample=label,deals=len(Q),known=n,to_listed=k,share=round(k/n,4),lo=lo,hi=hi,unknown=u,bound_low=round(k/(n+u),4),bound_high=round((k+u)/(n+u),4),sellers=len(C),share_per_seller=round(float(np.mean(per)),4),cluster_lo=round(float(np.quantile(b,.025)),4),cluster_hi=round(float(np.quantile(b,.975)),4),by_recipient=dict(Counter(x["recipient"] for x in Q).most_common()))
def recipients(D):
    A=[x for x in D if x["sellers_listed"]];fm=[x for x in A if x["any_seller_left"]];now=[x for x in A if not x["any_seller_left"]];v=[recipient_share(A,"все продажи участников рейтингов"),recipient_share(fm,"продавал выбывший участник"),recipient_share(now,"продавал участник, который остался в списке 2026 года")]
    v+=[recipient_share([x for x in A if x["in_forbes_reviews"]],"все продажи, названные в 6 обзорах Forbes 2022–2026 годов"),recipient_share([x for x in A if not x["in_forbes_reviews"]],"остальные продажи, найденные адресным поиском")]
    e,l=[x for x in A if x["year"] and x["year"]<=2018],[x for x in A if x["year"] and x["year"]>=2019];v+=[recipient_share(e,"сделки до 2018 года включительно"),recipient_share(l,"сделки 2019–2026 годов")]
    # кто из покупателей уже был в рейтинге
    q=[x for x in A if x["recipient"]==U];old=sum(bool(x["buyer_listed_before"]) for x in q);v[0]["buyer_already_listed"]=old;v[0]["buyer_entered_later"]=len(q)-old;return v
def detection(D):
    """Сделку между двумя участниками могут описать и в разделе продавца, и в разделе покупателя. При вероятности описания s в каждом разделе её находят с вероятностью 1-(1-s)², а сделку с чужим — с вероятностью s."""
    R=[]
    for lab,f in (("обзоры Forbes",lambda x:x["in_forbes_reviews"]),("продавал выбывший участник",lambda x:x["any_seller_left"]),("все продажи участников рейтингов",lambda x:True)):
        Q=[x for x in D if x["sellers_listed"] and f(x) and x["recipient"] not in (FMLY,N)];k=sum(x["recipient"]==U for x in Q);n=len(Q);o=n-k
        for nm,r in (("без поправки",1.),("s = 0,7: 1,3 раза",1.3),("s = 0,3: 1,7 раза",1.7),("предел двойного упоминания: 2 раза",2.),("сделки внутри рейтинга замечают в 3 раза чаще",3.),("в 5 раз чаще",5.)): R.append(dict(sample=lab,assumption=nm,ratio=r,to_listed=k,other=o,corrected_share=round((k/r)/(k/r+o),4)))
        R.append(dict(sample=lab,assumption="во сколько раз чаще нужно замечать, чтобы настоящая доля была 25%",ratio=round(3*k/o,2),to_listed=k,other=o,corrected_share=.25))
    return R
def replication(D):
    """Первый вывод — 7 из 10 — и что с ним стало."""
    f=[x for x in D if x["any_seller_left"]];old=[x for x in L("former_assets") if x["to"]];banks=[x for x in old if x["buyer_in_lists"]]
    return dict(first_claim="7 из 10 активов с установленным получателем перешли участникам рейтингов",inside_family=[x["asset"] for x in banks if x["name"]=="Софья Сарсенова"],same_bank_counted_twice=[x["name"]+": "+x["asset"] for x in banks if "Казкоммерц" in x["asset"]],buyer_itself_left_later=[x["name"]+": "+x["asset"] for x in banks if x["to"]=="Джаксыбековы"],independent_after_cleaning=dict(to_listed=5,known=8,note="Без передачи внутри семьи и с одним счётом Казкоммерцбанка"),expanded=recipient_share(f,"расширенная выборка, продавал выбывший"))
def ownership_periods(D):
    P=[("до 1999",0,1999),("2000–2008",2000,2008),("2009–2018",2009,2018),("2019–2021",2019,2021),("2022–2026",2022,2026)];out=[]
    def mv(x):
        if x["recipient"]==FMLY: return "внутри семьи"
        sS=bool(set(x["sellers"])&STATE_T) or any("государств" in s.lower() or "Baiterek" in s for s in x["sellers"]);sL=bool(x["sellers_listed"])
        if x["recipient"]==G: return "участник → государство" if sL else "другой → государство"
        if sS: return "государство → участник" if x["buyers_listed"] else "государство → другой"
        if sL: return {U:"участник → участник",M:"участник → публичный рынок",I:"участник → иностранная компания",O:"участник → другой частный",N:"участник → получатель не установлен"}[x["recipient"]]
        return "другой → участник" if x["buyers_listed"] else "прочее"
    for x in D: x["move"]=mv(x)
    for p,a,b in P:
        q=[x for x in D if x["year"] and a<=x["year"]<=b];c=Counter(x["move"] for x in q);out.append(dict(period=p,years=min(b,2026)-max(a,1991)+1,deals=len(q),per_year=round(len(q)/(b-max(a,1991)+1),2),moves=dict(c.most_common()),listed_to_state=c["участник → государство"],state_to_listed=c["государство → участник"]))
    return out
def ownership_tests(D):
    """Доля перехода к государству среди продаж участников: до 2022 и после. Основа — только найденные сделки."""
    A=[x for x in D if x["sellers_listed"] and x["recipient"] not in (FMLY,N) and x["year"]];a=[x["recipient"]==G for x in A if x["year"]>=2022];b=[x["recipient"]==G for x in A if x["year"]<2022];W=POS["строка"];fp={"Т. Кулибаев","Д. Кулибаева","Д. Назарбаева","Н. Алиев"};sh=[]
    for y in YRS:
        q={n:d["usd"] for n,d in W[y].items() if d["pos"]<=50};T=sum(q.values());sh.append(dict(year=y,first_president_family=round(sum(v for n,v in q.items() if n in fp)/T,4),lines=sum(n in q for n in fp),capital_usd_m=round(sum(v for n,v in q.items() if n in fp))))
    Y=S8.person_years();c=[r["name"] for r in Y];per=lambda y:(0,0) if y+1<=2019 else (1,0) if y+1<=2021 else (0,1);m=S8.logit([[1,r["log_ratio"],*per(r["year"])] for r in Y],[r["exit"] for r in Y],["константа","размер","переходы 2019→2021","переходы 2021→2026"],c)
    return dict(to_state_after_2022=[sum(a),len(a)],to_state_before_2022=[sum(b),len(b)],fisher_p=round(fisher(sum(a),len(a)-sum(a),sum(b),len(b)-sum(b)),4),family_share=sh,exit_by_period=m,note="Сделок после 2019 года найдено больше, потому что больше прочитано свежих обзоров. Сравнивать можно состав сделок, но не их число.")
# ---------- 3. приватизация
def privatisation():
    out=[]
    for o,y,w,f,fk,p,l,c,ck,n,s,d in PRIV9: yy=re.findall(r"\d{4}",y);out.append(dict(object=o,year=y,first_year=int(yy[0]),method=w,first_recipient=f,first_kind=fk,price=p,later_owners=l or None,owner_now=c,owner_now_kind=ck,listed_in_chain=split(n),source_ids=s.split(),disagreement=d or None))
    q=[x for x in out if x["first_year"]<=2001];return out,dict(objects=len(out),of_1990s=len(q),first_recipient=dict(Counter(x["first_kind"] for x in q).most_common()),owner_now=dict(Counter(x["owner_now_kind"] for x in q).most_common()),first_foreign_now_listed=sum(x["first_kind"]=="иностранная компания" and "участник" in x["owner_now_kind"] for x in q),first_recipient_was_listed_later=sum(x["first_kind"] in ("компания будущих участников","участник") for x in q),price_known=sum(bool(x["price"]) for x in q),returned_to_state=sum(x["owner_now_kind"]=="государство" for x in out),note="Это крупнейшие объекты, о которых пишут до сих пор, а не выборка. По числу объектов приватизации 1990-х судить нельзя.")
# ---------- 4. должности
def verification():
    """Чем подтверждена каждая запись о должности."""
    V=defaultdict(list);[V[r[0]].append(r) for r in DECREES9];KND={**{x["id"]:(x["type"],x["publisher"]) for x in L("sources")}};out=[]
    reg=lambda s:s.replace("аким ","").replace(" области","");
    for a in L("akims"):
        m=[r for r in V.get(a["person"],[]) if a["region"].split()[0][:6] in r[1]];hit=next((r for r in m if (r[2]=="назначение" and r[3][:7]==a["start"][:7]) or (r[2]=="освобождение" and (a["end"] or "")[:7]==r[3][:7]) or (r[2] in("в должности","переназначение") and a["start"][:4]<=r[3][-4:] and (a["end"] or "2027")[:4]>=r[3][:4])),None)
        out.append(dict(person=a["person"],office="аким",organisation=a["region"],start=a["start"],end=a["end"],status=("подтверждено указом или официальным сообщением" if hit else "только Википедия"),confirmed_part=hit[2] if hit else None,document=f"{hit[5]}, {hit[3]}" if hit else None,source_ids=a["source_ids"]+([hit[4]] if hit else [])))
    for o in L("officials"):
        k=[KND.get(s,("secondary","")) for s in o["source_ids"]];st="первичный документ" if any(t=="primary" for t,_ in k) else "только Википедия" if k and all("ikipedia" in p or "Википедия" in p for _,p in k) else "слова участника" if k and all(t=="testimony" for t,_ in k) else "пресса или справка";out.append(dict(person=o["person"],office=o["office"],organisation=o["organisation"],start=o["start"],end=o["end"],status=st,confirmed_part=None,document=None,source_ids=o["source_ids"]))
    ad=[dict(person=r[0],office=r[1],event=r[2],date=r[3],source_ids=[r[4]],basis=r[5]) for r in DECREES9];c=Counter(x["status"] for x in out);return out,ad,dict(records=len(out),by_status=dict(c.most_common()),documents_read=len(ad),conflicts=[dict(person=a,office=b,note=n,source_ids=s.split()) for a,b,n,s in CONFLICTS9],note="Подтверждена обычно только одна граница срока: назначение или освобождение. В найденных указах расхождений с датами таблиц нет.")
# ---------- 5. профессиональные общности
def work_ties():
    g=defaultdict(list);[g[r[0]].append(r) for r in WORK9];J=defaultdict(list)
    for r in L("ownership_relations"): J[frozenset((r["a"],r["b"]))].append(r)
    K={frozenset((e["source_label"],e["target_label"])) for e in EDG if e["layer"] in ("kin","marriage")};out=[]
    for o,q in g.items():
        for a,b in combinations(q,2):
            j=J.get(frozenset((a[1],b[1])),[]);out.append(dict(organisation=o,a=a[1],b=b[1],a_role=a[2],b_role=b[2],a_when=a[3],b_when=b[3],overlap="не доказано" if "не указано" in (a[3],b[3]) or o.startswith("Казком") else "одна организация, периоды близкие",later_joint_business=sorted({x["asset"] for x in j if x["asset"]!="Казкоммерцбанк"}),kin=frozenset((a[1],b[1])) in K,source_ids=sorted({s for s in (a[4]+" "+b[4]).split()})))
    return out
# ---------- 6. группы по связям на дату
def active(e,y):
    """Доказана ли связь к апрелю года y: датированное начало раньше или источник уже упоминал её; конец не раньше года."""
    if S7.timing(e,f"{y}-04")!="до": return False
    return e["layer"]=="kin" or e["layer"]=="marriage" and (e["end"] or 2026)>=y or (e["end"] or max(e["last_confirmed"] or e["start"],2026 if not e["end"] else 0))>=y
def components(y,rule="родство и общие компании",limit=4,raw=False):
    P=[n for n in POS["строка"][y] if POS["строка"][y][n]["pos"]<=50];P=set(P);H=nx.Graph();H.add_nodes_from(P);own=defaultdict(set)
    for e in EDG:
        a,b=can(e["source_label"]),can(e["target_label"])
        if e["layer"] in ("kin","marriage") and a in P and b in P and a!=b and active(e,y): H.add_edge(a,b,why="родство")
        if e["layer"]=="own" and a in P and e["role"]!="past" and active(e,y): own[e["target_label"]].add(a)
    sold={(can(n),x["asset"]) for x in deals() if x["recipient"]!=M and x["year"] for n in x["sellers_listed"] if x["year"]<y or len(x["date"])>=7 and x["date"][:7]<=f"{y}-04"}
    if rule!="только родство":
        for c,q in own.items():
            q={n for n in q if (n,c) not in sold}
            if 2<=len(q)<=limit:
                for a,b in combinations(sorted(q),2): H.has_edge(a,b) or H.add_edge(a,b,why=c)
    J=H.copy()
    while True:      # цепочка через одного человека не делает всех группой: рвём мосты, пока связей меньше половины возможных
        cut=[]
        for c in nx.connected_components(J):
            q=J.subgraph(c);k=len(c)
            if k>3 and q.number_of_edges()<k*(k-1)/4: cut+=[min(nx.bridges(q),key=lambda e:(-min(len(nx.node_connected_component(nx.restricted_view(q,[],[e]),e[0])),k-len(nx.node_connected_component(nx.restricted_view(q,[],[e]),e[0]))),tuple(sorted(e))))] if nx.has_bridges(q) else [max(q.edges,key=lambda e:(round(nx.edge_betweenness_centrality(q)[e],9),tuple(sorted(e))))]
        if not cut: break
        J.remove_edges_from(cut)
    return ([frozenset(c) for c in nx.connected_components(H)] if raw else [frozenset(c) for c in nx.connected_components(J)]),H
def dynamic_groups():
    Y_,E=[],[];C={y:components(y) for y in YRS}
    for y in YRS:
        U_=POS["строка"][y];T=sum(d["usd"] for n,d in U_.items() if d["pos"]<=50)
        for c in sorted(C[y][0],key=lambda c:-sum(U_[n]["usd"] for n in c)):
            if len(c)>1: Y_.append(dict(year=y,members=sorted(c),size=len(c),usd_m=round(sum(U_[n]["usd"] for n in c)),share=round(sum(U_[n]["usd"] for n in c)/T,4),bonds=sorted({C[y][1][a][b]["why"] for a,b in combinations(sorted(c),2) if C[y][1].has_edge(a,b)})))
    for a,b in zip(YRS,YRS[1:]):
        A,B=C[a][0],C[b][0];PA,PB=set().union(*A),set().union(*B)
        for c in B:
            if len(c)<2: continue
            src=[x for x in A if x&c];old=c&PA
            if len(src)>1: E.append(dict(year=b,kind="слияние",members=sorted(c),was=sorted(sorted(x) for x in src if len(x)>1) or None))
            elif not src: E.append(dict(year=b,kind="группа вошла целиком",members=sorted(c),was=None))
            elif c-PA: E.append(dict(year=b,kind="в список вошёл ещё один член группы",members=sorted(c),was=sorted(sorted(x) for x in src)))
        for c in A:
            if len(c)<2: continue
            dst=[x for x in B if x&c]
            if len(dst)>1: E.append(dict(year=b,kind="распад связи",members=sorted(c),was=None))
            elif not dst: E.append(dict(year=b,kind="группа вышла целиком",members=sorted(c),was=None))
            elif c-PB: E.append(dict(year=b,kind="из списка вышел член группы",members=sorted(c),was=None))
    for r in Y_: r["key"]="; ".join(r["members"])
    return Y_,sorted(E,key=lambda e:(e["year"],e["kind"],e["members"])),C
def group_comparison(C):
    """Сколько групп 2013 года осталось, если не пользоваться знаниями 2026 года."""
    out=[];base=[n for n in POS["строка"][2013] if POS["строка"][2013][n]["pos"]<=50];U26={n:d["usd"] for n,d in POS["строка"][2026].items() if d["pos"]<=50};T=sum(U26.values())
    def row(nm,g13,g26,note):
        G=set(map(g13,base));H_={g26(n) for n in U26};S=G&H_ if nm.startswith("вручную") else {g for g in G if set(g)&set(U26)};cap=sum(v for n,v in U26.items() if (g26(n) in G if nm.startswith("вручную") else any(n in g for g in G)));out.append(dict(definition=nm,groups_2013=len(G),remained=len(S),share=round(len(S)/len(G),4),capital_2026=round(cap/T,4),note=note))
    m={n:c for c in C[2013][0] for n in c};k,_=components(2013,"только родство");mk={n:c for c in k for n in c};row("каждый отдельно",lambda n:(n,),lambda n:(n,),"без групп");row("только родство на 2013 год",lambda n:mk[n],lambda n:(n,),"группа осталась, если в списке 2026 года есть хотя бы один её член 2013 года");row("родство и общие компании, известные к 2013 году",lambda n:m[n],lambda n:(n,),"то же правило; будущих связей нет");row("вручную, состав 2026 года",grp,grp,"состав собран с учётом поздних сведений, поэтому в нём есть знание будущего");P=[]
    for y in YRS:
        p=sorted(n for n in POS["строка"][y] if POS["строка"][y][n]["pos"]<=50);m={n:c for c in C[y][0] for n in c};a={(x,z) for x,z in combinations(p,2) if m[x]==m[z]};b={(x,z) for x,z in combinations(p,2) if grp(x)==grp(z)};P.append(dict(year=y,pairs_by_date=len(a),pairs_manual=len(b),common=len(a&b),only_by_date=[f"{x} — {z}" for x,z in sorted(a-b)],only_manual=[f"{x} — {z}" for x,z in sorted(b-a)]))
    return out,P
# ---------- 7. причинные модели
KW,KV,KP="размер","в списке с 2013 года","связь с властью"
def glm(X,y):
    b=np.zeros(X.shape[1])
    for _ in range(60):
        p=1/(1+np.exp(-np.clip(X@b,-30,30)));d=np.linalg.solve(X.T@(X*(p*(1-p))[:,None])+1e-4*np.eye(len(b)),X.T@(y-p)-1e-4*b);b+=d
        if abs(d).max()<1e-9: break
    return b
sig=lambda z:1/(1+np.exp(-z))
def mediation_once(P,W_,V,y,interaction=True):
    """Эффекты на годовой риск выхода. Посредник — логарифм размера, его распределение при каждом P берётся из остатков."""
    n=len(y);Z=np.c_[np.ones(n),P,V];a=np.linalg.lstsq(Z,W_,rcond=None)[0];res=W_-Z@a;f=lambda p,w:np.c_[np.ones(n),np.full(n,p) if np.isscalar(p) else p,w,V]+0.;g=lambda p,w:np.c_[f(p,w),(np.full(n,p) if np.isscalar(p) else p)*w] if interaction else f(p,w);b=glm(g(P,W_),y);w=lambda p:np.c_[np.ones(n),np.full(n,p),V]@a+res;r=lambda p,m:float(sig(g(p,w(m))@b).mean());r00,r11,r10,r01=r(0,0),r(1,1),r(1,0),r(0,1);return np.array([r00,r11,r11-r00,r10-r00,r11-r10,(r11-r10)/(r11-r00) if abs(r11-r00)>1e-6 else np.nan,a[1]])
def mediation(Y,reps=2000,seed=21,interaction=True):
    P=np.array([r["link_broad"] for r in Y],float);W_=np.array([r["log_ratio"] for r in Y]);V=np.array([r["veteran"] for r in Y],float);y=np.array([r["exit"] for r in Y],float);e=mediation_once(P,W_,V,y,interaction);ix=defaultdict(list);[ix[r["name"]].append(i) for i,r in enumerate(Y)];K=list(ix.values());rng=np.random.default_rng(seed);B=[]
    for _ in range(reps):
        q=np.concatenate([K[i] for i in rng.integers(0,len(K),len(K))]).astype(int)
        try: B.append(mediation_once(P[q],W_[q],V[q],y[q],interaction))
        except np.linalg.LinAlgError: pass
    B=np.array(B);lo,hi=np.nanquantile(B,[.025,.975],axis=0);N_=["риск без связи","риск при связи","полный эффект","прямой эффект","через размер","доля через размер","связь и логарифм размера"];return [dict(quantity=k,estimate=round(float(v),4),lo=round(float(l),4),hi=round(float(h),4)) for k,v,l,h in zip(N_,e,lo,hi)]
def ols(X,y,names,cl):
    X=np.array(X,float);y=np.array(y,float);A=np.linalg.pinv(X.T@X);b=A@X.T@y;e=y-X@b;G_=defaultdict(lambda:np.zeros(X.shape[1]))
    for x,r,c in zip(X,e,cl): G_[c]+=x*r
    k=len(G_);V=A@sum(np.outer(g,g) for g in G_.values())@A*k/(k-1);s=np.sqrt(np.diag(V));return dict(n=len(y),clusters=k,terms=[dict(term=t,coef=round(float(c),4),se=round(float(q),4),p=round(float(2*stats.norm.sf(abs(c/q))),4)) for t,c,q in zip(names,b,s)])
def lagged(Y):
    """Что идёт раньше: связь → рост размера или размер → новая связь."""
    D={(r["name"],r["year"]):r for r in Y};out=[]
    for h in (1,3):
        yr=[y for y in YRS[:-1] if y+h<=YRS[-2]];dm=lambda y:[float(y==k) for k in yr[1:]]
        q=[(r,D[r["name"],r["year"]+h]) for r in Y if (r["name"],r["year"]+h) in D];m=ols([[1,r["link_broad"],r["log_ratio"],r["veteran"]]+dm(r["year"]) for r,_ in q],[s["log_ratio"]-r["log_ratio"] for r,s in q],["константа",KP,KW,KV]+[f"год {k}" for k in yr[1:]],[r["name"] for r,_ in q]);out.append(dict(model=f"связь в году t → рост размера за {h} г., только оставшиеся в списке",n=m["n"],clusters=m["clusters"],terms=m["terms"][1:4]))
    ev=[(r,D[r["name"],r["year"]+1]["link_broad"]) for r in Y if not r["link_broad"] and (r["name"],r["year"]+1) in D];m=S8.logit([[1,r["log_ratio"]] for r,_ in ev],[float(x) for _,x in ev],["константа",KW],[r["name"] for r,_ in ev],ridge=1e-4);out.append(dict(model="размер в году t → новая связь к году t+1, среди тех, у кого связи нет",n=m["n"],events=m["events"],clusters=m["clusters"],terms=m["terms"][1:]));return out
def link_changes(Y):
    """Появление связи: что именно появилось и как менялся размер. Исчезновений нет: определение накопительное."""
    D={(r["name"],r["year"]):r for r in Y};out=[]
    for (n,y),r in sorted(D.items(),key=lambda t:(t[0][1],t[0][0])):
        if not r["link_broad"] and (n,y+1) in D and D[n,y+1]["link_broad"]:
            raw={n};ty=[e for e in EDG if S7.timing(e,f"{y+1}-04")=="до" and S7.timing(e,f"{y}-04")!="до" and (e["source_label"] in raw or e["target_label"] in raw or e["layer"] in("aid","priv") and any(q["source_label"] in raw and q["layer"]=="own" and q["target_label"]==e["source_label"] for q in EDG))];w=lambda k:D[n,y+k]["log_ratio"] if (n,y+k) in D else None
            why=sorted({e["layer"] for e in ty});kind="помощь государства банку" if "aid" in why else "заказы государства" if "procure" in why else "сделка с госактивом или должность" if why else "изменение у родни или партнёров";out.append(dict(name=n,year=y+1,kind=kind,before_2=round(w(-1),3) if w(-1) is not None else None,before=round(w(0),3),after=round(w(1),3),after_3=round(w(3),3) if w(3) is not None else None,source_ids=sorted({s for e in ty for s in e["source_ids"]})))
    return out
def placebo(Y):
    """Будущая связь не может удерживать человека в списке сегодня. Если она «предсказывает» удержание, работает видимость или отбор."""
    V=S7.variants();allv=V["как в v6: связи за все годы (утечка)"][S7.DEFS[4]];raw=lambda n,y:{n}|({"Н. Каппаров"} if n=="Каппарова" and y<2016 else set());q=[r for r in Y if not r["link_broad"]];fut=[bool(raw(r["name"],r["year"])&allv) for r in q];a=[r["exit"] for r,f in zip(q,fut) if f];b=[r["exit"] for r,f in zip(q,fut) if not f];return dict(future_linked=[int(sum(a)),len(a)],never_linked=[int(sum(b)),len(b)],fisher_p=round(fisher(int(sum(a)),len(a)-int(sum(a)),int(sum(b)),len(b)-int(sum(b))),4),people_future=len({r["name"] for r,f in zip(q,fut) if f}),note="Отчасти это арифметика: чтобы связь возникла позже, человек должен был остаться на виду. Наблюдения одного человека зависимы, поэтому p занижено.")
def evalue(rr): rr=rr if rr>=1 else 1/rr;return rr+math.sqrt(rr*(rr-1))
def confounding(Y):
    """Насколько сильной должна быть неизмеренная причина, чтобы полностью создать связь «власть — удержание»."""
    M={x["model"]:x for x in S8.models(Y)};out=[]
    for k in ("только связь с властью","размер, стаж и связь с властью"):
        t=next(x for x in M[k]["terms"] if x["term"].startswith("связь"));hi=math.exp(t["coef"]+1.96*t["se"]);out.append(dict(model=k,odds_ratio=t["odds_ratio"],ci_high=round(hi,3),e_value=round(evalue(t["odds_ratio"]),2),e_value_ci=1.0 if hi>=1 else round(evalue(hi),2),note="Выходов около 10% в год, поэтому отношение шансов близко к отношению рисков"))
    return out
def collider(reps=400,n=4000,seed=33):
    """Учебная имитация, не оценка по данным. Связь помогает войти в список и не влияет на удержание. Что увидит исследователь, который смотрит только на участников списка."""
    rng=np.random.default_rng(seed);out=[]
    for g in (0.,.5,1.):
        R=[];C_=[]
        for _ in range(reps):
            P=rng.random(n)<.2;T=rng.standard_normal(n);w=T+g*P+rng.standard_normal(n)*.5;s=np.argsort(-w)[:200];x=T[s]*1.+rng.standard_normal(len(s));ex=x<np.quantile(x,.1);p=P[s];C_.append(T[s][p].mean()-T[s][~p].mean());R.append(ex[p].mean()/max(ex[~p].mean(),1e-9))
        out.append(dict(link_effect_on_entry=g,ability_gap_inside_list=round(float(np.mean(C_)),3),median_risk_ratio_exit=round(float(np.median(R)),3),simulated=True))
    return out
MODELS=[
("A","Размер — общая причина","размер → связь; размер → удержание","Богатым легче получить и сохранить доступ. Связь сама ничего не удерживает.","После поправки на размер связи не остаётся"),
("B","Размер — посредник","связь → размер → удержание","Связь помогает вырасти, а рост удаляет от порога. Поправка на размер стирает настоящий эффект.","После поправки на размер связи не остаётся; рост после появления связи"),
("C","Прямая защита","связь → удержание, в обход размера","Связь помогает не выпасть при том же размере.","После поправки на размер связь сохраняется"),
("D","Обратная причинность","удержание и размер → связь","Должности, помощь и заказы приходят к тем, кто уже наверху.","Размер предсказывает появление связи; рост начинается до неё"),
("E","Ранняя общая причина","стартовая позиция 1990-х → связь, размер и удержание","Приватизация, управление комбинатом или семья дали сразу и капитал, и доступ.","Нужны данные до первого рейтинга"),
("F","Видимость","размер и известность → связь найдена","О крупных пишут больше, поэтому у них находят больше связей.","Будущая связь «предсказывает» удержание сегодня"),
("G","Отбор в список","связь → попадание в рейтинг ← способности","Мы видим только тех, кто уже вошёл. Если связь помогает войти, внутри списка её носители в среднем слабее, и защита может выглядеть меньше, чем есть.","Нужна контрольная выборка вне списка"),
]
def testability(R):
    return [
dict(question="Связана ли власть с удержанием до поправок",status="проверено",answer="да: отношение шансов выхода 0,41",data="649 человеко-лет",needed=None),
dict(question="Сохраняется ли связь при одинаковом размере",status="проверено, точность низкая",answer="явной связи нет: 0,81, интервал включает и защиту, и вред",data="67 выходов",needed="больше выходов: рейтинги глубже 50 мест"),
dict(question="Размер — общая причина или посредник (A против B)",status="нельзя проверить",answer="обе модели дают одинаковые уравнения для одного года",data=None,needed="размер капитала до появления связи; датированные связи 1990-х"),
dict(question="Связь → последующий рост размера (B)",status="проверено частично",answer=R["grow"],data="только оставшиеся в списке",needed="оценки капитала до и после даты связи, в том числе у выбывших"),
dict(question="Размер → новая связь (D)",status="проверено частично",answer=R["gain"],data="мало событий; часть дат — первое упоминание",needed="реестры помощи, закупок и назначений с датами"),
dict(question="Помогает ли потеря связи выпасть",status="нельзя проверить",answer="в накопительном признаке потерь нет; отдельный признак действующей связи есть в четвёртой итерации, но потерь слишком мало",data=None,needed="даты ухода с должности и выхода из общих компаний"),
dict(question="Роль позиции 1990-х (E)",status="нельзя проверить",answer="первые деньги не подтверждены документом ни у одного участника",data=None,needed="реестры приватизации, отчётность и состав учредителей 1991–2000 годов"),
dict(question="Видимость в прессе (F)",status="проверено частично",answer=R["plac"],data="связи, найденные или возникшие позже",needed="одинаковый поиск по каждому имени, с учётом числа публикаций"),
dict(question="Отбор в список (G)",status="нельзя проверить",answer="известно направление ошибки, но не размер",data="учебная имитация",needed="предприниматели, которые могли войти, но не вошли"),
dict(question="Насколько сильной должна быть скрытая причина",status="посчитано",answer=R["ev"],data="E-value",needed=None)]
from stage7_tables import TABLES
def main():
    R=origin_registry();save("origin_registry",R);save("origin_summary",origin_summary(R));D=deals();P=ownership_periods(D);save("asset_deals",D);save("recipient_shares",recipients(D));save("recipient_detection",detection(D));save("recipient_replication",replication(D));save("ownership_periods",P);save("ownership_tests",ownership_tests(D));save("deals_not_closed",[dict(date=a,asset=b,stake=c,seller=d,buyer=e,source_ids=[s]) for a,b,c,d,e,s in NOT_CLOSED])
    a,s=privatisation();save("privatisation",a);save("privatisation_summary",s);a,b,s=verification();save("office_verification",a);save("office_documents",b);save("office_verification_summary",s);save("work_ties",work_ties());save("education_additions_3",[dict(name=a,institution=b,year=c,source_ids=[d]) for a,b,c,d in EDU9])
    g,e,C=dynamic_groups();save("groups_by_date",g);save("groups_by_date_events",e);a,b=group_comparison(C);save("groups_by_date_comparison",a);save("groups_by_date_pairs",b)
    Y=S8.person_years();md=mediation(Y);lg=lagged(Y);lc=link_changes(Y);pb=placebo(Y);ev=confounding(Y);c1=lambda x:str(x).replace(".",",");t=lg[0]["terms"][0];t3=lg[1]["terms"][0];z=lg[2]["terms"][0]
    save("causal_mediation",md);save("causal_mediation_no_interaction",mediation(Y,interaction=False));save("causal_lagged",lg);save("causal_link_changes",lc);save("causal_placebo",pb);save("causal_confounding",ev);save("causal_selection_simulation",collider());save("causal_models",[dict(id=a,name=b,arrows=c,meaning=d,prediction=e) for a,b,c,d,e in MODELS])
    save("causal_testability",testability(dict(grow=f'прирост логарифма размера: {c1(round(t["coef"],2))} за год (p = {c1(round(t["p"],2))}), {c1(round(t3["coef"],2))} за три года (p = {c1(round(t3["p"],3))}); ответа нет',gain=f'крупные получают связь чаще: отношение шансов {c1(round(z["odds_ratio"],1))}, но новых связей всего {lg[2]["events"]}, четыре из них — одна программа помощи банкам',plac=f'выходы среди тех, у кого связь появится или найдётся позже: {pb["future_linked"][0]} из {pb["future_linked"][1]}, у остальных {pb["never_linked"][0]} из {pb["never_linked"][1]}',ev=f'без поправок — {c1(ev[0]["e_value"])}, для границы интервала {c1(ev[0]["e_value_ci"])}')))
    save("sources_v7_3",[dict(id=k,**v) for k,v in SRC9.items()]);save("not_read",[dict(source=a,why=b) for a,b in NOT_READ])
    save("data_dictionary_v7",[dict(table=t,meaning=m,rows=len(L(t)),fields=sorted({k for r in L(t) for k in r}) if isinstance(L(t),list) else sorted(L(t))) for t,m in TABLES.items() if t!="data_dictionary_v7"])
if __name__=="__main__": main();print("этап 9 готов")
