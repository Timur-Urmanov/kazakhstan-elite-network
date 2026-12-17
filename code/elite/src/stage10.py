"""Этап 10, только Казахстан: цена и контроль в сделках, этапы приватизации, финансирование государственных программ, действующая связь с властью, покрытие данных, тождество людей.
Запускается после stage9."""
import json,math,os,re,sys
from collections import Counter,defaultdict
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import stage7 as S7,stage8 as S8,stage9 as S9
from stage7 import ANNUAL,POS,YRS,FIRST,EDG,TR,L,save,can,IN2012,fisher
from stage9 import U,G,I,O,M,N,FMLY,TOP50
from sources10 import *
PRIM={"официальное сообщение покупателя","проспект","аудированная отчётность","отчётность","указ","постановление","официальный обзор"}
def src_level(q):
    K={x["id"]:x.get("type") for x in L("sources")};k=[K.get(s) or SRC10.get(s,{}).get("kind") for s in q];return "первичный документ или отчётность" if any(x=="primary" or x in PRIM for x in k) else "пресса или справка"
# ---------- 1. сделки: цена, доля, контроль, форма
def listed_status(n,date):
    """Был ли человек в рейтинге на дату сделки. Рейтинг выходит в мае."""
    m=re.search(r"(\d{4})(?:-(\d\d))?",date or "")
    if not m: return "дата сделки неизвестна"
    y=int(m[1]);mo=int(m[2]) if m[2] else None;inn=lambda k:(can(n) in {can(x) for x in IN2012} if k==2012 else n in ANNUAL.get(k,{}) or can(n) in ANNUAL.get(k,{}));first=min([k for k in [2012]+YRS if inn(k)],default=None)
    if y<2012 or y==2012 and mo and mo<5: return "рейтинга ещё не было"
    if first is None: return "в рейтингах нет"
    A=inn(y-1) if y>2012 else None;B=inn(y);last=B if mo and mo>=5 else A if mo else (A if A==B else None)
    if last: return "в последнем рейтинге до сделки"
    if last is None: return "неизвестно: год известен, месяц нет"
    return "вошёл в рейтинг после сделки" if first>y or first==y and mo<5 else "был раньше, к сделке выбыл"
era=lambda n:"прежняя элита" if can(n) in {can(x) for x in IN2012} or n in ANNUAL[2013] or can(n) in ANNUAL[2013] else "новичок"
def rate(date):
    if date in FX: return FX[date]
    k=next((FX[d] for d in (date[:7],date[:4]) if d in FX),None);assert k,date;return k
def stake_pct(x):
    k=(x["asset"],x["date"])
    if k in STAKE: return STAKE[k]
    m=re.search(r"(\d+(?:,\d+)?)\s?%",x["stake"] or "");return float(m[1].replace(",",".")) if m else None
def deal_table():
    D=[dict(x) for x in L("asset_deals")];T={(t["asset"],t["date"]):t["stake"] for t in TR};out=[]
    for x in D:
        if not x["stake"]: x["stake"]=T.get((x["asset"],x["date"]),"")
        f=FIXDATE.get((x["asset"],x["date"]));x["previous_date"]=x["date"] if f else None;x["correction"]=f[1] if f else None
        if f: x["date"]=f[0];x["source_ids"]=x["source_ids"]+f[2].split()
    for d,a,k,s,b,q in NEWDEALS: D.append(dict(id="T096",date=d,year=int(d[:4]),asset=a,stake=k,sellers=s,buyers=b,sellers_listed=[],buyers_listed=[n for n in b if n in FIRST],recipient=U,source_ids=q.split(),previous_date=None,correction=None,move="другой → участник"))
    for x in D:
        k=(x["asset"],x["date"]);p=PRICE.get(k);v=VALUE.get(k);st=stake_pct(x);c=CONTROL.get(k,"нет записи");c=(YES if st and st>50 else HALF if st==50 else NO if st else YES if x["stake"] in ("контроль","контрольный пакет","госпакет") else None) if c=="нет записи" else c
        usd=fx=None
        if p and p[0] is not None and p[2]!=NM:
            if p[1]=="USD": usd=float(p[0]);fx="цена в долларах"
            else: r=rate(x["date"]);usd=p[0]*1000/r[0];fx=r[1] or f"приближённый курс {r[0]:g}, не сверен"
        ss=[(n,era(n)) for n in x["sellers_listed"]];bs=[(n,era(n)) for n in x["buyers_listed"]];se="прежняя элита" if any(e=="прежняя элита" for _,e in ss) else "новичок" if ss else "вне рейтингов";be="прежняя элита" if any(e=="прежняя элита" for _,e in bs) else "новичок" if bs else None
        ch=("внутри семьи" if x["recipient"]==FMLY else f"{se} → "+{U:be,G:"государство",I:"иностранная компания",M:"публичный рынок",O:"другой частный",N:"получатель не установлен"}.get(x["recipient"],""))
        src=sorted(set(x["source_ids"])|set((p[4] if p else "").split())|set((v[2] if v else "").split())|set(FINANCE.get(k,("",""))[1].split()));named=lambda q:[n for n in q if n in FIRST]
        out.append(dict(id=x["id"],date=x["date"],year=int(re.search(r"\d{4}",x["date"]).group()) if re.search(r"\d{4}",x["date"] or "") else None,asset=x["asset"],stake_text="91,8% банка у всех продавцов вместе" if k==("АТФ Банк","2007") else x["stake"],stake_pct=st,sellers=x["sellers"],buyers=x["buyers"],sellers_listed=x["sellers_listed"],buyers_listed=x["buyers_listed"],recipient=x["recipient"],channel=ch,
            price_kind=p[2] if p else "не раскрыта",price_original=(p[0] if p and p[2]!=NM else None),currency=p[1]+(" млрд" if p and p[1]=="KZT" else " млн") if p and p[1] and p[2]!=NM else None,price_usd_m=round(usd,2) if usd is not None else None,price_note=p[3] or None if p else None,fx_basis=fx,price_covers_pct=SCOPE[k][0] if k in SCOPE else None,price_scope=SCOPE[k][1] or "вся проданная доля" if k in SCOPE else None,price_check=SCOPE[k][2] if k in SCOPE else None,implied_100_usd_m=round(usd/SCOPE[k][0]*100,1) if usd is not None and k in SCOPE and SCOPE[k][0] else None,closing=OPEN_DEALS.get(k,"возражений в источниках нет"),
            stake_value_kzt_bn=v[0] if v else None,stake_value_note=v[1] if v else None,control_transferred=c or "не установлено",form=FORM.get(k,"продажа, форма по прессе"),form_documented=k in FORM,
            owner_before="назван" if named(x["sellers"]) or x["sellers"][:1] and x["sellers"][0] in S9.STATE_T|{"государство"} else "не установлен",owner_after="назван" if x["buyers_listed"] or x["recipient"] in (G,M) else "компания без раскрытого владельца" if x["recipient"] in (I,N) and "не " not in " ".join(x["buyers"]) else "назван прессой" if x["recipient"]==O else "не установлен",
            financing=FINANCE[k][0] if k in FINANCE else None,buyer_status={n:listed_status(n,x["date"]) for n in x["buyers_listed"]},seller_era=se,buyer_era=be,document_level=src_level(src),previous_date=x["previous_date"],correction=x["correction"],source_ids=src))
    return out
def value_flows(D):
    """Доли по числу и по цене. Неизвестная цена остаётся неизвестной и в сумму не входит."""
    S_=[x for x in D if x["sellers_listed"] and x["recipient"]!=FMLY];out=[]
    for nm,ok in (("точные цены",{EX}),("точные цены и нижние границы",{EX,LB}),("все, включая оценки",{EX,LB,ES})):
        P=[x for x in S_ if x["price_kind"] in ok];T=sum(x["price_usd_m"] for x in P);KT=sum(x["price_usd_m"] for x in P if x["recipient"]!=N);kn=[x for x in S_ if x["recipient"]!=N]
        for r in (U,G,I,O,M,N):
            q=[x for x in S_ if x["recipient"]==r];p=[x for x in P if x["recipient"]==r];v=sum(x["price_usd_m"] for x in p);out.append(dict(prices=nm,recipient=r,deals=len(q),share_by_count=round(len(q)/len(kn),4) if r!=N else None,priced=len(p),usd_m=round(v,1),share_by_value=round(v/KT,4) if r!=N else None))
    return out
def value_sensitivity(D):
    """Насколько доля участников по стоимости держится на одной сделке."""
    out=[]
    for nm,ok in (("точные цены",{EX}),("все, включая оценки",{EX,LB,ES})):
        P=[x for x in D if x["sellers_listed"] and x["recipient"] not in (FMLY,N) and x["price_kind"] in ok];f=lambda Q:sum(x["price_usd_m"] for x in Q if x["recipient"]==U)/sum(x["price_usd_m"] for x in Q);T=sum(x["price_usd_m"] for x in P);big=sorted(P,key=lambda x:-x["price_usd_m"]);dr=[(f([y for y in P if y is not x]),x) for x in big];lo,hi=min(dr,key=lambda t:t[0]),max(dr,key=lambda t:t[0]);rng=np.random.default_rng(17);b=[f([P[i] for i in rng.integers(0,len(P),len(P))]) for _ in range(4000)]
        out.append(dict(prices=nm,deals=len(P),total_usd_m=round(T,1),share_to_listed=round(f(P),4),boot_lo=round(float(np.quantile(b,.025)),4),boot_hi=round(float(np.quantile(b,.975)),4),lowest_without_one=round(lo[0],4),without_lowest=lo[1]["asset"],highest_without_one=round(hi[0],4),without_highest=hi[1]["asset"],top3_share=round(sum(x["price_usd_m"] for x in big[:3])/T,4),top3=[x["asset"] for x in big[:3]]))
    return out
def price_audit(D):
    """Каждая известная цена: за какую долю она заплачена и сходится ли с долей в сделке."""
    out=[]
    for x in D:
        k=(x["asset"],x["date"])
        if k not in SCOPE: continue
        s,c=x["stake_pct"],x["price_covers_pct"];out.append(dict(id=x["id"],date=x["date"],asset=x["asset"],stake_pct=s,price_usd_m=x["price_usd_m"],price_original=x["price_original"],currency=x["currency"],price_kind=x["price_kind"],price_covers_pct=c,scope=x["price_scope"],result=x["price_check"],implied_100_usd_m=x["implied_100_usd_m"],before_audit=WAS.get(k),closing=x["closing"],source_ids=x["source_ids"]))
    return out
def value_checks(D):
    """Как меняется доля участников по цене при других допущениях."""
    P=[x for x in D if x["sellers_listed"] and x["recipient"] not in (FMLY,N) and x["price_kind"]==EX];out=[]
    def row(nm,w): v=[(x,w(x)) for x in P];T=sum(b for _,b in v);out.append(dict(assumption=nm,total_usd_m=round(T,1),share_to_listed=round(sum(b for x,b in v if x["recipient"]==U)/T,4)))
    p=lambda x:x["price_usd_m"];ap=lambda x:bool(x["fx_basis"]) and ("приближ" in x["fx_basis"]);atf=lambda x:x["asset"]=="АТФ Банк"
    row("основной расчёт",p);row("у АТФ Банка только доли Булата и Алидара Утемуратовых на 01.01.2007",lambda x:p(x)*(13.69+9.61)/91.8 if atf(x) else p(x));row("без сделок, закрытие которых не подтверждено",lambda x:0 if x["closing"]!="возражений в источниках нет" else p(x));row("приближённые курсы: тенге дороже на 10%",lambda x:p(x)*1.1 if ap(x) else p(x));row("приближённые курсы: тенге дешевле на 10%",lambda x:p(x)*.9 if ap(x) else p(x));return out
FORBES_FIELDS={"usd_m","peak_usd_m","last_usd_m","first_usd_m","wealth_usd_m","position","rank","best_position","last_position","threshold_usd_m","threshold_next_year","usd_m_2026","points","econ_usd_m_2026","median_usd_m","total_usd_m","rank_2026","age","capital_usd_m"}
def third_party_fields():
    """Где в таблицах лежат чужие оценки. На эти поля CC BY не распространяется."""
    out=[];skip={"value_sensitivity","value_checks","deal_channels","value_flows"}
    for f in sorted(os.listdir(S7.DATA)):
        if not f.endswith(".json") or f in ("third_party_fields.json","data_dictionary.json","data_dictionary_v7.json","page_data.json"): continue
        n=f[:-5];d=L(n)
        if n in skip or not isinstance(d,list) or not d or not isinstance(d[0],dict): continue
        k=sorted({a for r in d for a in r}&FORBES_FIELDS)
        if k: full=n in ("annual_panel","trajectories","forbes_panel","wealth_history");out.append(dict(table=n,fields=k,rows=len(d),content="строки рейтингов почти целиком" if full else "отдельные оценки или расчёты по ним",owner="Forbes Kazakhstan",license="не лицензируется этим проектом"))
    return out
def channels(D):
    out=[];K=Counter(x["channel"] for x in D)
    for k,n in K.most_common(): q=[x for x in D if x["channel"]==k];p=[x for x in q if x["price_kind"] in (EX,LB)];out.append(dict(channel=k,deals=n,with_price=len(p),usd_m=round(sum(x["price_usd_m"] for x in p),1) if p else None,control_moved=sum(x["control_transferred"]==YES for x in q)))
    return out
def buyers_at_date(D): return [dict(status=k,buyers=v) for k,v in Counter(s for x in D if x["sellers_listed"] and x["recipient"]==U for s in x["buyer_status"].values()).most_common()]
PEAK={n:max(ANNUAL[y].get(n,0) for y in YRS) for n in FIRST}
def coverage(D):
    """Что известно: доля наблюдений и доля капитала. Вес сделки — сумма наибольших оценок её участников из рейтинга; это не цена."""
    out=[];W=lambda x:sum(PEAK.get(can(n),PEAK.get(n,0)) for n in set(x["sellers_listed"]+x["buyers_listed"]))
    def add(t,f,Q,ok,w): T=sum(map(w,Q));out.append(dict(table=t,field=f,total=len(Q),known=sum(map(ok,Q)),by_count=round(sum(map(ok,Q))/len(Q),4),by_capital=round(sum(w(x) for x in Q if ok(x))/T,4) if T else None))
    for f,ok in (("точная цена",lambda x:x["price_kind"]==EX),("точная цена, нижняя граница или оценка",lambda x:x["price_usd_m"] is not None),("размер доли",lambda x:x["stake_pct"] is not None),("переход контроля",lambda x:x["control_transferred"]!="не установлено"),("прежний владелец назван",lambda x:x["owner_before"]=="назван"),("новый владелец назван",lambda x:x["owner_after"].startswith("назван")),("источник денег",lambda x:bool(x["financing"])),("форма сделки описана источником",lambda x:x["form_documented"]),("первичный документ или отчётность",lambda x:x["document_level"].startswith("первичный"))): add("сделки",f,D,ok,W)
    R=L("origin_registry")
    for f,ok in (("первые деньги",lambda x:x["degree"][0]=="1"),("первое дело",lambda x:bool(x["first_business"])),("год начала",lambda x:bool(x["start_year"])),("первый крупный актив",lambda x:bool(x["first_major_asset"])),("хоть что-то о начале",lambda x:x["degree"][0]!="5"),("первичный документ",lambda x:x["primary_document"])):
        add("происхождение, по наибольшей оценке",f,R,ok,lambda x:x["peak_usd_m"])
        Q=[x for x in R if x["name"] in ANNUAL[2026]];add("происхождение, список 2026 года",f,Q,ok,lambda x:ANNUAL[2026][x["name"]])
    F=L("former_participants");add("выбывшие","причина выхода названа",F,lambda x:x["reason"]!="неизвестно",lambda x:x["last_usd_m"]);B=[e for e in EDG if e["layer"] in ("office","own","mgmt")]
    for k,nm in (("office","должности"),("own","владение"),("mgmt","управление")):
        q=[e for e in B if e["layer"]==k];w=lambda e:PEAK.get(can(e["source_label"]),0)
        for f,ok in (("дата начала",lambda e:e["start_basis"]=="event" and not e["undated"]),("дата окончания",lambda e:bool(e["end"])),("год первой публикации",lambda e:e["first_published"] is not None)): add("связи: "+nm,f,q,ok,w)
    return out
# ---------- 2. приватизация по событиям
def privatisation_events(): return [dict(object=a,date=b,stage=EVK[c],who=d,owner_kind={"И":"иностранная компания","К":"казахстанский владелец","Г":"государство","Н":"не установлен"}[e],stake_pct=f,price_usd_m=g,is_ownership=c!="У",note=i or None,document_level=src_level(h.split()),source_ids=h.split()) for a,b,c,d,e,f,g,h,i in PEV]
def privatisation_summary(E):
    o=defaultdict(list);[o[x["object"]].append(x) for x in E];mg=[k for k,q in o.items() if any(not x["is_ownership"] for x in q)];bought=[k for k in mg if any(not x["is_ownership"] for x in o[k]) and any(x["stage"]==EVK["П"] and x["who"].split(":")[0].split(",")[0].split(" ")[0] in {y["who"].split(" ")[0] for y in o[k] if not y["is_ownership"]} for x in o[k])]
    return dict(objects=len(o),events=len(E),management_events=sum(not x["is_ownership"] for x in E),objects_with_management=mg,manager_later_bought=bought,priced=[dict(object=x["object"],date=x["date"],who=x["who"],usd_m=x["price_usd_m"],stake_pct=x["stake_pct"]) for x in E if x["price_usd_m"]],with_primary=sum(x["document_level"].startswith("первичный") for x in E),foreign_to_kazakh=len(F2K),foreign_stayed=F2K_STAY,note="Передача в управление не считается покупкой. Объекты выбраны по известности, доли на всю приватизацию переносить нельзя.")
# ---------- 3. действующая связь
def alive(e,y,upper):
    """Связь доказана к апрелю года y и ещё не закончилась. Нижняя оценка: без даты окончания связь считается до последнего подтверждения. Верхняя: до сих пор."""
    if S7.timing(e,f"{y}-04")!="до": return False
    if e["layer"]=="kin": return True
    if e["layer"] in ("aid","procure","priv","deal"): return y-3<=e["start"]<=y
    d=e.get("end_date") or ""
    if e["end"]: return e["end"]>y or e["end"]==y and not (len(d)>=7 and d[:7]<=f"{y}-04")
    return True if upper or e["layer"]=="marriage" else e["last_confirmed"]>=y
def active_sets(y,upper=False,drop=()):
    E=[dict(e,last_confirmed=max(e["last_confirmed"],y)) for e in EDG if e["layer"] not in drop and alive(e,y,upper)];T=[t for t in TR if S7.transfer_timing(t["date"],f"{y}-04")=="до" and y-3<=int(t["date"][:4])];return S7.linked_sets(E,T,y)
def panel(upper=False,drop=()):
    Y=S8.person_years();C={};out=[]
    for r in Y:
        y=r["year"]
        if y not in C: C[y]=(active_sets(y,upper,drop),S7.linked_sets([e for e in EDG if e["layer"] not in drop and S7.timing(e,f"{y}-04")=="до"],[t for t in TR if S7.transfer_timing(t["date"],f"{y}-04")=="до"],y))
        raw={r["name"]}|({"Н. Каппаров"} if r["name"]=="Каппарова" and y<2016 else set());a,c=C[y];out.append(dict(r,active={d:bool(raw&a[d]) for d in S7.DEFS},ever={d:bool(raw&c[d]) for d in S7.DEFS}))
    return out
def active_models():
    """Выход за год: действующая связь, прошедшая связь, связи не было."""
    out=[]
    for nm,up,drop in (("нижняя оценка срока",False,()),("верхняя оценка срока",True,()),("нижняя, без помощи государства",False,("aid",)),("верхняя, без помощи государства",True,("aid",)),("нижняя, без помощи и заказов",False,("aid","procure"))):
        P=panel(up,drop)
        for d in (S7.DEFS[3],S7.DEFS[4]):
            A=[r["active"][d] for r in P];Z=[r["ever"][d] and not r["active"][d] for r in P];y=[r["exit"] for r in P];c=[r["name"] for r in P];cell=lambda q:[sum(e for e,k in zip(y,q) if k),sum(q)];nev=[not a and not z for a,z in zip(A,Z)]
            for adj in (False,True):
                X=[[1,a]+([z] if cell(Z)[0]>0 else [])+([r["log_ratio"],r["veteran"]] if adj else []) for r,a,z in zip(P,A,Z)];T=["константа","действующая связь"]+(["прошедшая связь"] if cell(Z)[0]>0 else [])+(["размер","в списке с 2013 года"] if adj else []);m=S8.logit(X,y,T,c)
                out.append(dict(variant=nm,definition=d,adjusted=adj,active=cell(A),former=cell(Z),never=cell(nev),terms=[t for t in m["terms"] if "связь" in t["term"]]))
    return out
def losses():
    """Что было после потери связи. Окна помощи и сделок здесь не участвуют: только должности, родня и общие компании."""
    P=panel();D={(r["name"],r["year"]):r for r in P};d=S7.DEFS[3];out=[]
    for (n,y),r in sorted(D.items(),key=lambda t:(t[0][1],t[0][0])):
        q=D.get((n,y+1))
        if r["active"][d] and q and not q["active"][d]:
            up=active_sets(y+1,True)[d];raw={n}|({"Н. Каппаров"} if n=="Каппарова" else set());en=[e for e in EDG if alive(e,y,False) and not alive(e,y+1,False) and e["layer"] in ("office","own","mgmt","marriage")];own=[e for e in en if e["source_label"] in raw];doc=any(e["end"] for e in own);w=lambda k:D[n,y+1+k]["log_ratio"] if (n,y+1+k) in D else None
            out.append(dict(name=n,year=y+1,ended=[f'{e["source_label"]} — {e["target_label"]}' for e in own] or ["связь через родню или партнёра"],end_documented=doc,only_unconfirmed=bool(raw&up),size_before=round(r["log_ratio"],3),size_at=round(q["log_ratio"],3),size_plus_2=round(w(2),3) if w(2) is not None else None,left_within_3=any((n,y+1+k) in D and D[n,y+1+k]["exit"] for k in range(3)),source_ids=sorted({s for e in own for s in e["source_ids"]})))
    return out
def link_dates():
    """Три разные даты одной связи: началась, закончилась, впервые описана."""
    return [dict(edge_id=e["id"],source=e["source_label"],target=e["target_label"],layer=e["layer"],started=e["event_date"] or e["start"] if e["start_basis"]=="event" and not e["undated"] else None,start_not_later=e["start"],ended=e["end_date"] or e["end"],end_status="дата известна" if e["end"] else "дата окончания неизвестна",first_documented=e["first_published"],years_to_document=e["first_published"]-e["start"] if e["first_published"] and e["start_basis"]=="event" and not e["undated"] else None,source_ids=e["source_ids"]) for e in EDG if e["layer"] in ("office","own","mgmt","aid","procure","priv","deal","marriage")]
def programme_layer():
    """Отдельный слой. В признак связи с властью и в прежний граф он не входит."""
    E=[]
    for p in PROG:
        a=lambda s,t,r,k=p["source_ids"]:E.append(dict(layer="финансирование государственных программ",programme_id=p["id"],source=s,target=t,role=r,start=p["start"],end=p["end"],used_in_power_feature=False,source_ids=k))
        a(p["funder"],p["programme"],p["kind"])
        for b in p["state_bodies"]: a(b,p["programme"],"координирует")
        for b in p["partners"]: a(b,p["programme"],"технологический партнёр")
    E.append(dict(layer="финансирование государственных программ",programme_id="PF1",source="Freedom Holding Corp.",target="Bilim Group",role="владеет 60% компании, через чью платформу выдают доступ",start="2026-09-09",end=None,used_in_power_feature=False,source_ids=["FBIL"]));return E
# ---------- 4. качество
def groups_retention():
    """Группы 2013 года по датированным связям: сколько из них представлено в каждом году."""
    Gr=S9.components(2013)[0];out=[]
    for y in YRS: P={n:d["usd"] for n,d in POS["строка"][y].items() if d["pos"]<=50};k=[g for g in Gr if set(g)&set(P)];out.append(dict(year=y,groups_2013=len(Gr),present=len(k),share=round(len(k)/len(Gr),4),capital_share=round(sum(v for n,v in P.items() if any(n in g for g in Gr))/sum(P.values()),4)))
    return out
def identity(): return [dict(stem=a,people=b,decision=c,basis=d) for a,b,c,d in IDENT10]
from stage7_tables import TABLES
def main():
    D=deal_table();save("deal_details",D);save("value_flows",value_flows(D));save("value_sensitivity",value_sensitivity(D));save("price_audit",price_audit(D));save("value_checks",value_checks(D));save("deal_channels",channels(D));save("buyer_status_at_deal",buyers_at_date(D));save("coverage",coverage(D))
    E=privatisation_events();save("privatisation_events",E);save("privatisation_events_summary",privatisation_summary(E));save("foreign_to_kazakh",[dict(object=a,foreign_holder=b,received=c,kazakh_control=d,when=e,known=f,missing=g,source_ids=h.split()) for a,b,c,d,e,f,g,h in F2K])
    save("programme_funding",PROG);save("programme_links",programme_layer());save("case_openai_timeline",[dict(date=a,event=b,source_ids=c.split()) for a,b,c in CASE_TIMELINE]);save("case_openai_facts",[dict(question=a,status=b,finding=c,source_ids=d.split()) for a,b,c,d in CASE_FACTS])
    save("active_link_models",active_models());save("link_losses",losses());save("link_dates",link_dates());save("groups_by_date_retention",groups_retention());save("identity_register",identity());save("sources_v7_4",[dict(id=k,**v) for k,v in SRC10.items()]);save("not_read_4",[dict(source=a,why=b) for a,b in NOT_READ10])
    save("third_party_fields",third_party_fields())
    save("data_dictionary_v7",[dict(table=t,meaning=m,rows=len(L(t)),fields=sorted({k for r in L(t) for k in r}) if isinstance(L(t),list) else sorted(L(t))) for t,m in TABLES.items() if t!="data_dictionary_v7"])
if __name__=="__main__": main();print("этап 10 готов")
