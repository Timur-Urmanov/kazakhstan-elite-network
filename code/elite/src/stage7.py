"""Этап 7: связи на дату прогноза, ежегодная панель, кривые удержания, бывшие участники, порядок событий, расстояния до власти.
Читает готовые таблицы data/elite, поэтому запускается после build.py."""
import json, math, os, re, sys
from collections import Counter, defaultdict
from itertools import combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import csv, numpy as np, networkx as nx
from paths import DATA
from annual_panel import ANNUAL, ROWS, FIRST, LIST_SOURCES, PERSON_FAMILY_SWITCH
L = lambda n: json.load(open(f"{DATA}/{n}.json"))
def save(name, rows):
    json.dump(rows, open(f"{DATA}/{name}.json","w"), ensure_ascii=False, indent=1)
    if isinstance(rows,list) and rows and isinstance(rows[0],dict):
        K = list(dict.fromkeys(k for r in rows for k in r))
        with open(f"{DATA}/{name}.csv","w",newline="",encoding="utf-8-sig") as f:
            w = csv.writer(f); w.writerow(K); [w.writerow([json.dumps(r.get(k),ensure_ascii=False) if isinstance(r.get(k),(list,dict)) else r.get(k) for k in K]) for r in rows]
EDG = [e for e in L("edges") if e["used_in_model"] and not e["derived"] and e["role"]!="excluded"]; TR = L("transfers"); NODE = {n["label"]:n for n in L("nodes")}
GROUPS = {x["name"]:x["group"] for x in L("economic_groups")}; grp = lambda n: GROUPS.get(n,n)
SUCC = {"Н. Каппаров":"Каппарова"}; can = lambda n: SUCC.get(n,n); FIRST = {**FIRST,"Каппарова":FIRST["Н. Каппаров"]}; YRS = sorted(ANNUAL)
FAM = {"Т. Кулибаев":"Кулибаевы","Д. Кулибаева":"Кулибаевы","Н. Каппаров":"Каппаровы","Каппарова":"Каппаровы","Софья Сарсенова":"Сарсеновы","Ф. Махмудов":"Махмудовы","С. Махмудов":"Махмудовы","Д. Назарбаева":"Д. Назарбаева и Н. Алиев","Н. Алиев":"Д. Назарбаева и Н. Алиев","Б. Утемуратов":"Утемуратовы","А. Утемуратов":"Утемуратовы"}; fam = lambda n: FAM.get(n,n)
UNIT = {"строка":can,"семья":fam,"группа":grp}
# ============ 1. связи на дату прогноза ============
CUT = "2013-04"   # рейтинг опубликован 29.04.2013
BEFORE, AFTER, UNSURE = "до","после","неизвестно"
def timing(e, cut=CUT):
    """Существовала ли связь к дате отсечения. Кровное родство существует всегда. Год первого упоминания — это «не позже»."""
    cy, cm = int(cut[:4]), int(cut[5:7])
    if e["layer"]=="kin": return BEFORE
    if e["start_basis"]=="event" and not e["undated"] and e["role"]!="past":
        d = e["event_date"] or ""
        if e["start"]!=cy: return BEFORE if e["start"]<cy else AFTER
        return UNSURE if len(d)<7 else BEFORE if int(d[5:7])<=cm else AFTER
    if e["undated"]: return UNSURE
    if e["start"]<cy: return BEFORE
    return UNSURE       # упомянута позже, а началась неизвестно когда
def transfer_timing(d, cut=CUT): return (BEFORE if d[:4]<cut[:4] else AFTER) if d[:4]!=cut[:4] else UNSURE if len(d)<7 else BEFORE if d[:7]<=cut else AFTER
SOE = {"Казатомпром","Самрук-Қазына","КазМунайГаз","Казахойл","КазТрансОйл","Продкорпорация"}; STATE_SELLERS = {"Минфин","Самрук-Қазына","КазМунайГаз"}
DEFS = ["своя должность в органах власти","плюс госкомпании","плюс родня и супруги","плюс совладельцы и коллеги","плюс приватизация, помощь и заказы"]
def linked_sets(E, T, limit=2026):
    """Пять вложенных определений по заданному набору связей. limit: годы после него не считаются."""
    last = lambda e: min(limit, e["end"] or e["last_confirmed"])
    strict = {e["source_label"] for e in E if e["layer"]=="office" and e["target_label"] not in SOE}; off = {e["source_label"] for e in E if e["layer"]=="office"}
    kin = off|{o for e in E if e["layer"] in ("kin","marriage") for s,o in ((e["source_label"],e["target_label"]),(e["target_label"],e["source_label"])) if s in off}
    biz = [e for e in E if e["layer"] in ("own","mgmt")]; by = defaultdict(list); [by[e["target_label"]].append(e) for e in biz]
    co = kin|{e["source_label"] for e in biz for q in by[e["target_label"]] if q["source_label"] in kin and q["source_label"]!=e["source_label"] and max(e["start"],q["start"])<=min(last(e),last(q))}
    own = defaultdict(set); [own[e["target_label"]].add(e["source_label"]) for e in E if e["layer"]=="own"]
    st = {n for e in E if e["layer"] in ("priv","aid","procure") for n in (e["source_label"],e["target_label"])}|{n for e in E if e["layer"]=="aid" for n in own[e["source_label"]]}|{n for t in T for n in (t["seller"],t["buyer"]) if {t["seller"],t["buyer"]}&STATE_SELLERS}
    return dict(zip(DEFS,(strict,off,kin,co,co|st)))
def fisher(a,b,c,d):
    n=a+b+c+d; r=a+b; k=a+c; pr=lambda x:math.comb(r,x)*math.comb(n-r,k-x)/math.comb(n,k); p0=pr(a); return min(1,sum(pr(x) for x in range(max(0,k-(n-r)),min(r,k)+1) if pr(x)<=p0*(1+1e-9)))
def adjust(rows, key="p_two_sided", tag=""):
    p = [r[key] for r in rows]; m=len(p); o=sorted(range(m),key=lambda i:p[i]); run=0
    for k,i in enumerate(o): run=max(run,min(1,(m-k)*p[i])); rows[i]["p_holm"+tag]=round(run,4)
    run=1
    for k in range(m-1,-1,-1): i=o[k]; run=min(run,p[i]*m/(k+1)); rows[i]["q_bh"+tag]=round(run,4)
def variants():
    t = [(e,timing(e)) for e in EDG]; pre = [e for e,k in t if k==BEFORE]; sure = [e for e,k in t if k!=AFTER]; tt = [(x,transfer_timing(x["date"])) for x in TR]
    known = [e for e in pre if e["published"] and min(e["published"])<=2013]; alive = [e for e in pre if e["layer"]=="kin" or (e["end"] or 2026)>=2013]
    Tp = [x for x,k in tt if k==BEFORE]; Ts = [x for x,k in tt if k!=AFTER]
    return {"как в v6: связи за все годы (утечка)":linked_sets(EDG,TR),"существовали до рейтинга 2013 года":linked_sets(pre,Tp,2013),"вместе с недатированными":linked_sets(sure,Ts,2013),"действовали в 2013 году":linked_sets(alive,[],2013),"были известны из публикаций до конца 2013 года":linked_sets(known,[],2013)}
B13 = [n for n in ANNUAL[2013]]; TOP50 = {y:{can(n) for n in list(ANNUAL[y])[:50]} for y in YRS}
def political_timing():
    V = variants(); out=[]
    for v,S in V.items():
        R=[]
        for d in DEFS:
            a = [n for n in B13 if n in S[d]]; z = [n for n in B13 if n not in S[d]]; f = lambda q:sum(can(n) in TOP50[2026] for n in q); ever = lambda q: sum(sum(can(n) in TOP50[y] for y in range(2014,2027)) for n in q)/max(1,len(q))
            R.append(dict(variant=v,definition=d,linked_2013=len(a),linked_stayed=f(a),unlinked_2013=len(z),unlinked_stayed=f(z),linked_share=round(f(a)/len(a),3) if a else None,unlinked_share=round(f(z)/len(z),3) if z else None,mean_years_linked=round(ever(a),2),mean_years_unlinked=round(ever(z),2),p_two_sided=round(fisher(f(a),len(a)-f(a),f(z),len(z)-f(z)),4),linked_names=a))
        adjust(R); out += R
    adjust(out,tag="_all_variants")
    return out
def political_bounds():
    """Точные границы p: связь каждого участника с недоказанной датой может быть, а может не быть."""
    V = variants(); lo = V["существовали до рейтинга 2013 года"]; hi = V["вместе с недатированными"]; out=[]
    for d in DEFS:
        a = {n for n in B13 if n in lo[d]}; u = [n for n in B13 if n in hi[d] and n not in a]; s = lambda q:sum(can(n) in TOP50[2026] for n in q); us,ul = s(u),len(u)-s(u); A,B = s(a),len(a)-s(a); S = s(B13); P=[]
        for i in range(us+1):
            for j in range(ul+1): P.append((fisher(A+i,B+j,S-A-i,50-S-B-j),i,j))
        out.append(dict(definition=d,certain=len(a),uncertain=len(u),uncertain_names=u,p_min=round(min(P)[0],4),p_max=round(max(P)[0],4),assignments=len(P)))
    return out
def timing_register():
    """Каждая связь, которая меняет ответ: что было до рейтинга, что возникло позже и что найдено позже."""
    out=[]
    for e in EDG:
        if e["layer"] not in ("office","kin","marriage","own","mgmt","priv","aid","procure"): continue
        if not ({e["source_label"],e["target_label"]}&set(B13)): continue
        k = timing(e); pub = min(e["published"]) if e["published"] else None
        out.append(dict(edge_id=e["id"],source=e["source_label"],target=e["target_label"],layer=e["layer"],start=e["start"],start_basis=e["start_basis"],timing_2013=k,first_published=pub,found_later=(k==BEFORE and pub is not None and pub>2013),source_ids=e["source_ids"]))
    return out
# ============ 2. ежегодная панель ============
BANDS = [("топ-5",1,5),("6–10",6,10),("11–25",11,25),("26–50",26,50),("51–75",51,75)]; OUT="вне списка"
band = lambda p: next(b for b,i,j in BANDS if i<=p<=j)
def positions(unit):
    """Место единицы в каждом году: лучшее место среди её строк и сумма капитала."""
    f = UNIT[unit]; P={}
    for r in ROWS:
        d = P.setdefault(r["year"],{}).setdefault(f(r["name"]),dict(pos=r["position"],usd=0,lines=0)); d["usd"]+=r["usd_m"]; d["lines"]+=1; d["pos"]=min(d["pos"],r["position"])
    if unit!="строка":
        for y,D in P.items():
            for i,(n,d) in enumerate(sorted(D.items(),key=lambda t:-t[1]["usd"])): d["pos"]=i+1
    return P
POS = {u:positions(u) for u in UNIT}
def spells(ys):
    out=[]; 
    for y in ys:
        if out and out[-1][1]==y-1: out[-1][1]=y
        else: out.append([y,y])
    return out
def presence(unit):
    P = POS[unit]; N = {n for D in P.values() for n in D}; out=[]
    for n in sorted(N):
        ys = [y for y in YRS if n in P[y]]; sp = spells(ys); t50 = [y for y in ys if P[y][n]["pos"]<=50]
        out.append(dict(unit=unit,name=n,first_confirmed=ys[0],first_confirmed_note="2013 или раньше: список 2012 года не прочитан" if ys[0]==2013 else "в списках 2013 года и позже не найден",last_confirmed=ys[-1],years_listed=len(ys),years_in_top50=len(t50),spells=[f"{a}–{b}" if a<b else str(a) for a,b in sp],gaps=[f"{a[1]+1}–{b[0]-1}" if a[1]+1<b[0]-1 else str(a[1]+1) for a,b in zip(sp,sp[1:])],re_entries=len(sp)-1,best_position=min(P[y][n]["pos"] for y in ys),first_usd_m=P[ys[0]][n]["usd"],last_usd_m=P[ys[-1]][n]["usd"],peak_usd_m=max(P[y][n]["usd"] for y in ys),in_2026=2026 in ys,group=grp(n) if unit=="строка" else None))
    return out
def trajectories(): return [dict(name=n,points=[[y,POS["строка"][y][n]["pos"],POS["строка"][y][n]["usd"]] if n in POS["строка"][y] else [y,None,None] for y in YRS]) for n in sorted({n for D in POS["строка"].values() for n in D},key=lambda n:(-sum(n in POS["строка"][y] for y in YRS),n))]
def transitions(unit, years=None):
    """Переходы соседних лет. В 2013–2023 годах список кончается на 50-м месте: «вне списка» тогда включает места 51–75."""
    P = POS[unit]; N = {n for D in P.values() for n in D}; C=Counter(); ys=[(a,a+1) for a in YRS[:-1] if years is None or years[0]<=a+1<=years[1]]
    for a,b in ys:
        for n in N:
            s = band(P[a][n]["pos"]) if n in P[a] and P[a][n]["pos"]<=75 else OUT; t = band(P[b][n]["pos"]) if n in P[b] and P[b][n]["pos"]<=75 else OUT
            if s!=OUT or t!=OUT: C[s,t]+=1
    S = [b for b,_,_ in BANDS]+[OUT]; return [dict(unit=unit,period=f"{ys[0][1]}–{ys[-1][1]}",from_state=s,to_state=t,count=C[s,t],share=round(C[s,t]/sum(C[s,q] for q in S),4) if s!=OUT and sum(C[s,q] for q in S) else None) for s in S for t in S if C[s,t] or s!=OUT]
def yearly(unit):
    P = POS[unit]; out=[]
    for k in (5,10,25,50):
        for a,b in zip(YRS,YRS[1:]):
            f = lambda y:{n for n,d in P[y].items() if d["pos"]<=k}; A,B=f(a),f(b); w=sum(P[a][n]["usd"] for n in A)
            out.append(dict(unit=unit,depth=k,start=a,end=b,size=len(A),stayed=len(A&B),stayed_share=round(len(A&B)/len(A),4),capital_weighted=round(sum(P[a][n]["usd"] for n in A&B)/w,4)))
    return out
def retention(unit):
    """Доля первых 50 каждого года, которая находится в первых 50 через k лет. Возвраты засчитываются."""
    P = POS[unit]; f = lambda y:{n for n,d in P[y].items() if d["pos"]<=50}; return [dict(unit=unit,cohort=a,year=b,after_years=b-a,size=len(f(a)),present=len(f(a)&f(b)),share=round(len(f(a)&f(b))/len(f(a)),4)) for a in YRS for b in YRS if b>=a]
NONWEALTH = {("Н. Каппаров",2015):"смерть",("Н. Бизаков",2018):"правило рейтинга",("И. Школьник",2018):"правило рейтинга",("Ломтадзе",2023):"правило рейтинга",("Боранбаев",2022):"следствие"}
def km(sub=None, unit="строка", start=2013, confirm=1, label=""):
    """Каплан — Мейер для первого выхода из первых 50. Вход: первый год наблюдения в первых 50; без выхода к 2026 году — цензура.
    confirm=2: выходом считаются только два пропущенных года подряд."""
    P = POS[unit]; f = {y:{n for n,d in P[y].items() if d["pos"]<=50} for y in YRS}; N = sorted(set.union(*f.values())); obs=[]
    for n in N:
        if sub is not None and n not in sub: continue
        ys=[y for y in YRS if n in f[y]]; e=ys[0]
        if start is not None and e!=start: continue
        out=None
        for y in range(e+1,2027):
            if all(n not in f[q] for q in range(y,min(2027,y+confirm))) and y+confirm-1<=2026: out=y; break
        obs.append((n,(out or 2026)-e,out is not None))
    S=1; v=0; R=[dict(after_years=0,at_risk=len(obs),exits=0,survival=1.0,lo=1.0,hi=1.0)]
    for t in range(1,14):
        r=sum(d>=t for _,d,_ in obs); x=sum(d==t and ev for _,d,ev in obs)
        if not r: break
        S*=1-x/r; v+=x/(r*(r-x)) if r>x else 0; se=S*math.sqrt(v); R.append(dict(after_years=t,at_risk=r,exits=x,survival=round(S,4),lo=round(max(0,S-1.96*se),4),hi=round(min(1,S+1.96*se),4)))
    return dict(label=label,unit=unit,people=len(obs),exits=sum(x for *_,x in obs),confirm_years=confirm,curve=R,obs=obs)
def logrank(A, B, reps=20000, seed=7):
    """Перестановочный лог-ранг: метки групп перемешиваются."""
    D = np.array([d for _,d,_ in A+B]); X = np.array([x for *_,x in A+B]); g = np.array([1]*len(A)+[0]*len(B)); T=sorted(set(D[X]))
    def st(g):
        o=e=0
        for t in T: r=D>=t; x=(D==t)&X; o+=(x&(g==1)).sum(); e+=x.sum()*(r&(g==1)).sum()/r.sum()
        return o-e
    s=st(g); rng=np.random.default_rng(seed); c=sum(abs(st(rng.permutation(g)))>=abs(s)-1e-9 for _ in range(reps)); return round(float(s),3),round((c+1)/(reps+1),4)
def survival():
    C=[km(label="список 2013 года"),km(label="список 2013 года, выход — два года подряд",confirm=2),km(unit="семья",label="семьи"),km(unit="группа",label="группы")]
    new=km(start=None,sub={n for n in {n for D in POS["строка"].values() for n in D} if min(y for y in YRS if n in POS["строка"][y] )>2013},label="вошедшие в 2014 году и позже"); C.append(new); V=variants(); K=V["существовали до рейтинга 2013 года"]; tests=[]
    for d in DEFS:
        S={can(n) for n in K[d]}; a=km(sub=S); b=km(sub={can(n) for n in B13}-S); s,p=logrank(a["obs"],b["obs"]); tests.append(dict(definition=d,linked=a["people"],linked_exits=a["exits"],unlinked=b["people"],unlinked_exits=b["exits"],observed_minus_expected=s,p_two_sided=p))
    adjust(tests); [c.pop("obs") for c in C]; return dict(curves=C,link_tests=tests,note="Вход до 2013 года неизвестен: для первой кривой отсчёт идёт от 2013 года, а не от появления в списке.")
def hazard():
    """Годовой риск выхода из первых 50 по месту и стажу. Интервал Уилсона; наблюдения одного человека зависимы."""
    P=POS["строка"]; R=[]
    def wil(x,n): z=1.96; p=x/n; c=(p+z*z/2/n)/(1+z*z/n); h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return round(max(0,c-h),4),round(min(1,c+h),4)
    cell=defaultdict(lambda:[0,0,set()])
    for a,b in zip(YRS,YRS[1:]):
        for n,d in P[a].items():
            if d["pos"]>50: continue
            x=not(n in P[b] and P[b][n]["pos"]<=50); t=a-FIRST[n]+1 if n in FIRST else 1
            per="2014–2019" if b<=2019 else "2020–2021" if b<=2021 else "2022–2026"
            for k in (("место",band(d["pos"])),("стаж в списках","2013 или раньше" if FIRST.get(n,a)==2013 else "1–2 года" if t<=2 else "3 года и больше"),("период",per),("все","все")): c=cell[k]; c[0]+=1; c[1]+=x; c[2].add(n)
    return [dict(factor=k,level=l,person_years=c[0],people=len(c[2]),exits=c[1],annual_exit=round(c[1]/c[0],4),lo=wil(c[1],c[0])[0],hi=wil(c[1],c[0])[1]) for (k,l),c in cell.items()]
# ============ 3. бывшие участники ============
REASONS = {   # причина названа источником
"Н. Каппаров":("смерть","Forbes в рейтинге 2015 года пишет о его смерти","названа","F15A"),
"Н. Бизаков":("неизвестно","Окончательно выпал после 2020 года, причина не названа. Пропуск 2018 года редакция объяснила: МВД не подтвердило гражданство, сославшись на закон о персональных данных","названа только для 2018 года","F18A"),
"И. Школьник":("изменение или правило рейтинга","В 2018 году редакция не оценивала его: МВД не подтвердило гражданство, сославшись на закон о персональных данных","названа","F18A"),
"Ломтадзе":("изменение или правило рейтинга","Американский Forbes отнёс его к Грузии; в 2022 году оценка была $3 млрд","названа","F23A"),
"Боранбаев":("следствие","Редакция не включила его в 2022 году: он был под следствием, активы могли сильно сократиться","названа","F22A"),
"Сатыбалды":("неизвестно","Выпал после 2018 года, причина не названа. В 2022 году редакция объяснила, что не включила его из-за следствия и передачи государству 28% «Казахтелекома»","названа только для 2022 года","F22A"),
"Каппарова":("неизвестно","Нурлан Каппаров умер в 2015 году. Семья была в списках 2019–2021 и 2023–2025 годов, причина выхода в 2026 году не названа","не названа","F25R")}
def leavers():
    P=POS["строка"]; now={n for n in P[2026]}; gnow=defaultdict(float); fnow=defaultdict(float)
    for n,d in P[2026].items(): gnow[grp(n)]+=d["usd"]; fnow[fam(n)]+=d["usd"]
    out=[]
    for x in presence("строка"):
        n=x["name"]
        if n in now: continue
        raw = "Н. Каппаров" if n=="Каппарова" else n; r=REASONS.get(n,("неизвестно","Причина в прочитанных источниках не названа","не названа","")); ly=x["last_confirmed"]; last=P[ly][n]; thr=min(d["usd"] for d in P[min(2026,ly+1)].values())
        ctx=[dict(asset=t["asset"],buyer=t["buyer"],date=t["date"],stake=t["stake"],source_ids=t["source_ids"]) for t in TR if t["seller"] in (n,raw) and ly-2<=int(t["date"][:4])<=ly+2]
        g=grp(n); cap="семья в списке 2026 года" if fam(n) in fnow else "группа в списке 2026 года" if g in gnow and g!=n else "не прослежен"
        out.append(dict(name=n,first_confirmed=x["first_confirmed"],last_confirmed=ly,years_listed=x["years_listed"],peak_usd_m=x["peak_usd_m"],last_usd_m=last["usd"],last_position=last["pos"],threshold_next_year=thr,distance_to_threshold=round(last["usd"]/thr,2),reason=r[0],reason_detail=r[1],reason_status=r[2],reason_source=r[3],sales_near_exit=ctx,capital_after_exit=cap,group=g,group_usd_m_2026=round(gnow.get(g,0)) if g!=n else None,recorded_links=sum(n in (e["source_label"],e["target_label"]) for e in EDG)))
    return sorted(out,key=lambda x:(-x["peak_usd_m"],x["name"]))
def leavers_summary(R):
    c=Counter(x["reason"] for x in R); k=Counter(x["capital_after_exit"] for x in R); near=sum(x["distance_to_threshold"]<=1.5 and x["reason"]=="неизвестно" for x in R)
    return dict(people=len(R),by_reason=dict(c),by_capital=dict(k),unknown_reason_near_threshold=near,unknown_reason_with_recorded_sale=sum(bool(x["sales_near_exit"]) and x["reason"]=="неизвестно" for x in R))
# ============ 4. люди против групп ============
def people_vs_groups():
    out=[]
    for u in UNIT:
        P=POS[u]; T={y:sum(d["usd"] for d in P[y].values() if d["pos"]<=50) for y in YRS}; A={n for n,d in P[2013].items() if d["pos"]<=50}
        for y in YRS: B={n:d for n,d in P[y].items() if d["pos"]<=50}; out.append(dict(unit=u,year=y,units_2013=len(A),present=len(A&set(B)),present_share=round(len(A&set(B))/len(A),4),capital_share=round(sum(d["usd"] for n,d in B.items() if n in A)/T[y],4),top5_share=round(sum(sorted((d["usd"] for d in B.values()),reverse=True)[:5])/T[y],4)))
    return out
# ============ 5. что было раньше: капитал или связь ============
def order_of_events():
    """Для каждого вошедшего после 2013 года: первый список, первая связь с участником списка 2013 года, что известно о капитале."""
    F={x["name"]:x for x in L("newcomer_features")}; old={can(n) for n in B13}|{"Н. Каппаров"}; cap={x["name"]:x for x in L("initial_capital")}; out=[]
    for n,y0 in sorted(FIRST.items(),key=lambda t:(t[1],t[0])):
        if y0==2013 or can(n) in old or n=="Каппарова": continue
        T=[]
        for e in EDG:
            if n not in (e["source_label"],e["target_label"]): continue
            o=e["target_label"] if e["source_label"]==n else e["source_label"]
            if e["layer"] in ("kin","marriage") and o in old: T.append((0 if e["layer"]=="kin" else e["start"],"родство или брак",o,e["layer"]=="kin" or e["start_basis"]=="event"))
        for t in TR:
            if n in (t["seller"],t["buyer"]):
                o=t["buyer"] if t["seller"]==n else t["seller"]
                if o in old: T.append((int(t["date"][:4]),"сделка: "+t["asset"],o,True))
        mine=[e for e in EDG if e["source_label"]==n and e["layer"] in ("own","mgmt") and e["role"]!="past"]
        for e in mine:
            for q in EDG:
                if q["source_label"] in old and q["source_label"]!=n and q["target_label"]==e["target_label"] and q["layer"] in ("own","mgmt") and q["role"]!="past":
                    a=max(e["start"],q["start"]); b=min(e["end"] or e["last_confirmed"],q["end"] or q["last_confirmed"])
                    if a<=b: w=e if e["start"]>=q["start"] else q; T.append((a,"общая компания: "+e["target_label"],q["source_label"],w["start_basis"]=="event"))
        T.sort(key=lambda t:(t[0],not t[3])); f=T[0] if T else None; c=cap.get(n,{}); u0=ANNUAL[y0][n]
        if not f: k="связь не найдена"
        elif f[0]<y0: k="связь раньше списка"
        elif f[3]: k="список раньше первой найденной связи"
        else: k="порядок неизвестен: дата связи — первое упоминание"
        out.append(dict(name=n,first_listed=y0,first_usd_m=u0,first_tie_year=(f[0] or None) if f else None,first_tie=f"{f[1]}, {f[2]}" if f else "",first_tie_dated=f[3] if f else None,order=k,initial_capital=c.get("initial_capital","не установлено"),capital_level=c.get("level","нет сведений"),recorded_links=sum(n in (e["source_label"],e["target_label"]) for e in EDG),in_2026=n in ANNUAL[2026],usd_m_2026=ANNUAL[2026].get(n)))
    return out
# ============ 6. движение активов по периодам ============
PERIODS=[("1991–1999",1991,1999),("2000–2008",2000,2008),("2009–2018",2009,2018),("2019–2021",2019,2021),("2022–2026",2022,2026)]
STATE={"Государство","Минфин","Самрук-Қазына","КазМунайГаз","Samsung и государство"}
def asset_moves():
    """Переходы собственности из реестра. «Участник списка» — был в любом списке Forbes до года сделки включительно или в списке 2013 года для более ранних сделок."""
    A={(x["asset"],x["date"][:4],x["buyer"]):x for x in L("asset_history")}; out=[]
    for t in TR:
        y=int(t["date"][:4]); seen=lambda n:n is not None and (n in FIRST and FIRST[n]<=max(y,2013)); s,b=t["seller"],t["buyer"]
        same=s and b and (grp(s)==grp(b) or fam(s)==fam(b)); kind="нет сведений о продавце" if not s else "государство → частный" if s in STATE else "частный → государство" if b in STATE else "внутри одной группы или семьи" if same else "между участниками списков" if seen(s) and seen(b) else "участник списка → человек или компания вне списков" if seen(s) else "вход участника списка: продавец вне списков" if seen(b) else "вне списков"
        m=re.search(r"[$₸]\s?[\d,.]+\s?(?:млн|млрд)?|[\d,.]+\s?(?:млн|млрд)\s?₸",t["stake"]); out.append(dict(asset=t["asset"],date=t["date"],period=next(p for p,a,c in PERIODS if a<=y<=c),seller=s,buyer=b,stake=t["stake"],price=m.group() if m else None,financing="деньги компании" if t["asset"]=="Bank Kassa Nova" else None,ultimate_beneficiary_confirmed=b in NODE and NODE[b]["type"]=="person" if b else None,state_involved=bool({s,b}&STATE),move=kind,source_ids=t["source_ids"]))
    return out
# ============ 7. образование: порядок и зависимость ============
EDU=[("klass","1. Одноклассники"),("parallel","2. Одна параллель"),("overlap","3. Одна школа, годы учёбы пересекались"),("generations","4. Одна школа, разные поколения"),("groupmates","5. Однокурсники или учебная группа"),("faculty","6. Один факультет или специальность"),("service","7. Совместная служба"),("friend","8. Названная источником дружба")]
def education_registry():
    A=L("edges"); S=[e for e in A if e["layer"]=="school"]; out=[]; pair=lambda k,a,b,inst,note,ids,ev:out.append(dict(kind=dict(EDU)[k],a=a,b=b,institution=inst,basis=ev,note=note,source_ids=ids))
    for a,b in combinations(S,2):
        if a["target_label"]!=b["target_label"] or a["source_label"]==b["source_label"]: continue
        x,y=a["study_to"] or a["grad_hi"],b["study_to"] or b["grad_hi"]; known=a["study_to"] and b["study_to"]; ids=sorted(set(a["source_ids"]+b["source_ids"]))
        if not known: continue
        if x==y: pair("parallel",a["source_label"],b["source_label"],a["target_label"],"Класс и знакомство не доказаны",ids,f"выпуск {x}")
        elif a["study_from"] and b["study_from"] and max(a["study_from"],b["study_from"])<=min(x,y): pair("overlap",a["source_label"],b["source_label"],a["target_label"],"Учились в одни годы, знакомство не доказано",ids,f"{a['study_from']}–{x} и {b['study_from']}–{y}")
        else: pair("generations",a["source_label"],b["source_label"],a["target_label"],"Выпуски разных лет; период учёбы одного из двух неизвестен" if not(a["study_from"] and b["study_from"]) else "Годы учёбы не пересекались",ids,f"выпуски {x} и {y}")
    for e in A:
        k={"klass":"klass","group":"groupmates","coserv":"service","friend":"friend"}.get(e["layer"])
        if k: pair(k,e["source_label"],e["target_label"],"" ,e["fact"],e["source_ids"],"названо источником" if k!="service" else "совпадение места и лет")
    f=defaultdict(list); [f[e["target_label"]].append(e) for e in A if e["layer"]=="faculty"]
    for t,q in f.items():
        for a,b in combinations(q,2): pair("faculty",a["source_label"],b["source_label"],t,"Один факультет, годы могли не совпадать",sorted(set(a["source_ids"]+b["source_ids"])),"факультет назван")
    return out
def education_order():
    """Что появилось раньше: выпуск или общее дело. Независимые наблюдения — деловые сообщества, а не пары."""
    R=L("ownership_relations"); S={(e["source_label"],e["target_label"]):e["study_to"] for e in L("edges") if e["layer"] in ("school","univ") and e["study_to"]}; out=[]
    for x in L("school_pairs"):
        j=[r for r in R if {r["a"],r["b"]}=={x["a"],x["b"]} and r["relation"].startswith("simultaneous")]
        if not j: continue
        inst=x["institution"]; g=[S.get((n,inst)) for n in (x["a"],x["b"])]; y=min(r["from_year"] for r in j)
        out.append(dict(institution=inst,a=x["a"],b=x["b"],cohort=x["cohort"],graduated=g,first_joint_business=y,asset=j[0]["asset"],order="неизвестно" if None in g else "учёба раньше дела" if max(g)<y else "дело раньше выпуска",community="; ".join(x["communities"])))
    return out
# ============ 8. администрация: знаменатели ============
COHORTS=[("Премьер-министры с 1991 года","Аппарат премьера","Премьер-министр"),("Председатели Нацбанка с 1992 года","Нацбанк","Председатель"),("Министры финансов с 1991 года","Минфин","Министр"),("Руководители «Самрук-Казыны» с 2008 года","Самрук-Қазына","Председатель правления|глава фонда")]
def admin_denominators():
    E=EDG; F=set(FIRST); out=[]; BANK=re.compile("банк|bank|БТА|Kaspi|Halyk",re.I)
    for nm,t,fx in COHORTS:
        O_=[e for e in E if e["layer"]=="office" and e["target_label"]==t and re.search(("^"+fx) if "|" not in fx else fx,e["fact"])]; P=sorted({e["source_label"] for e in O_}); start={p:min(e["start"] for e in O_ if e["source_label"]==p) for p in P}; end={p:max(e["end"] or 2026 for e in O_ if e["source_label"]==p) for p in P}
        biz=lambda p,f:[e for e in E if e["source_label"]==p and e["layer"] in ("own","mgmt") and f(e)]; B=[p for p in P if biz(p,lambda e:e["start"]<start[p])]; A=[p for p in P if biz(p,lambda e:e["start"]>=end[p] or (e["end"] or e["last_confirmed"])>end[p])]; bk=[p for p in P if biz(p,lambda e:BANK.search(e["target_label"]) and e["target_label"]!="Нацбанк")]
        out.append(dict(cohort=nm,people=len(P),business_before=len(B),business_before_names=B,business_after=len(A),business_after_names=A,bank_role_any_time=len(bk),bank_names=bk,ever_in_forbes=sum(p in F for p in P),forbes_names=[p for p in P if p in F],business_not_checked=sum(not biz(p,lambda e:True) for p in P)))
    return out
# ============ 9. расстояние до административной элиты ============
def distances():
    layers={"личные":("kin","marriage","friend","klass","group"),"деловые":("own","mgmt","deal"),"личные и деловые":("kin","marriage","friend","klass","group","own","mgmt","deal")}; out=[]
    def act(e,y,m):
        if m=="документированные сроки": return y in e["observed_years"] or (e["term"] and e["start"]<=y<=(e["end"] or e["last_confirmed"])) or e["layer"]=="kin"
        return e["start"]<=y<=(e["end"] or 2026) or e["layer"]=="kin"
    for y in (2013,2021,2026):
        for m in ("документированные сроки","верхняя граница"):
            offn={e["source_label"] for e in EDG if e["layer"]=="office" and act(e,y,m)}; ever={e["source_label"] for e in EDG if e["layer"]=="office" and e["start"]<=y}
            for ln,ls in layers.items():
                G=nx.Graph(); G.add_nodes_from(n for n in ANNUAL[y]); G.add_edges_from((e["source_label"],e["target_label"]) for e in EDG if e["layer"] in ls and act(e,y,m))
                for who,S in (("действующие чиновники",offn),("все, кто занимал должность к этому году",ever)):
                    src=[n for n in S if n in G]; D=nx.multi_source_dijkstra_path_length(G,src) if src else {}; q=[D.get(n) for n in list(ANNUAL[y])[:50]]; c=Counter("нет пути" if d is None else "сам" if d==0 else "1 шаг" if d==1 else "2 шага" if d==2 else "3–4 шага" if d<=4 else "5 и больше" for d in q)
                    out.append(dict(year=y,mode=m,layers=ln,officials=who,officials_in_registry=len(S),**{k:c.get(k,0) for k in ("сам","1 шаг","2 шага","3–4 шага","5 и больше","нет пути")}))
    return out
# ============ 10. что можно и чего нельзя оценить ============
IDENT=[("Сохранение места в списке Forbes","измеряется","Сплошная панель 2013–2026. Список 2012 года не прочитан",""),("Риск выхода по месту и стажу","измеряется","Та же панель. Порог списка меняется, места 51–75 видны только с 2024 года",""),
("Вероятность попасть в список для жителя, выпускника или предпринимателя","не идентифицируется","Числитель отобран по результату","Выпуски по годам, список средних компаний с владельцами, отслеживание обеих групп с одной даты"),
("Межпоколенческая мобильность внутри списка","не идентифицируется","Профессия и доход родителей неизвестны ни для кого","Анкеты или архивные сведения о родителях"),
("Межпоколенческая мобильность населения","частично","Обследования LiTS и база GDIM Всемирного банка: образование детей и родителей","Микроданные; самых богатых обследования не захватывают"),
("Роль образования","не идентифицируется","Известна школа или вуз 20 из 93 узлов","Такие же выпускники вне элиты"),("Роль родства и знакомств","не идентифицируется","Связи ищутся у тех, кто уже известен","Одинаковый поиск связей для контрольной группы"),
("Переход из среднего бизнеса в крупнейший","не идентифицируется","Нет панели средних компаний с конечными владельцами","Реестр юридических лиц с владельцами и отчётностью по годам"),
("Влияние связи с властью на удержание","только описание","Связи до 2013 года неполны и собраны задним числом","Список связей, составленный по публикациям до 2013 года одинаково для всех 50")]
# ============ 11. происхождение капитала: что описано по каждому, кто был в списках ============
def capital_registry():
    """Восемь полей для каждой строки панели. Пусто — не найдено; это не доказывает самостоятельное происхождение."""
    O={x["name"]:x for x in L("capital_origins")}; I={x["name"]:x for x in L("initial_capital")}; out=[]
    for n in sorted({r["name"] for r in ROWS},key=lambda n:(-max(ANNUAL[y].get(n,0) for y in YRS),n)):
        o,i=O.get(n,{}),I.get(n,{}); E=[e for e in EDG if n in (e["source_label"],e["target_label"])]; own={e["target_label"] for e in E if e["layer"]=="own" and e["source_label"]==n}; t0=[t for t in TR if t["buyer"]==n and t["seller"] in STATE]; nf=lambda v:None if v in (None,"","не найдено","не установлено") else v
        f=dict(first_business=nf(o.get("first_business")),first_major_asset=nf(o.get("first_major_asset")),initial_capital=nf(i.get("initial_capital")),privatisation="; ".join(sorted({t["asset"] for t in t0}|{e["target_label"] for e in E if e["layer"]=="priv"})) or None,state_contracts="; ".join(sorted({f'{e["target_label"]}, {e["start"]}' for e in E if e["layer"]=="procure"})) or None,state_aid="; ".join(sorted({f'{e["source_label"]}, {e["start"]}' for e in EDG if e["layer"]=="aid" and (e["source_label"]==n or e["source_label"] in own)})) or None,partners="; ".join(sorted({q["source_label"] for q in EDG if q["layer"]=="own" and q["target_label"] in own and q["source_label"]!=n}))[:300] or None,inheritance="семья внесена в список после смерти Н. Каппарова" if n=="Каппарова" else None)
        k=sum(v is not None for v in f.values()); src=sorted(set(o.get("source_ids",[]))|set(i.get("source_ids",[]))|{s for e in E if e["layer"] in ("priv","procure","aid") for s in e["source_ids"]})
        out.append(dict(name=n,first_confirmed=FIRST.get(n),**f,soviet_career=None,loans_and_guarantees=None,source_level=i.get("level","нет сведений"),fields_found=k,fields_total=10,source_ids=src))
    return out
from stage7_tables import TABLES
def main():
    save("capital_registry",capital_registry())
    PT=political_timing(); save("political_timing",PT); save("political_bounds",political_bounds()); T=timing_register(); save("tie_timing_2013",T)
    save("annual_panel",ROWS); save("annual_list_sources",[dict(year=y,source_id=a,status=b,url=c,rows=len(ANNUAL.get(y,{}))) for y,(a,b,c) in LIST_SOURCES.items()]); save("trajectories",trajectories())
    save("presence",[r for u in UNIT for r in presence(u)]); save("transitions",[r for u in UNIT for p in (None,(2014,2019),(2020,2023),(2025,2026)) for r in transitions(u,p)]); save("yearly_stability",[r for u in UNIT for r in yearly(u)]); save("retention",[r for u in UNIT for r in retention(u)])
    save("survival",survival()); save("exit_hazard",hazard()); R=leavers(); save("former_participants",R); save("former_summary",leavers_summary(R)); save("people_vs_groups",people_vs_groups()); O=order_of_events(); save("order_of_events",O)
    M=asset_moves(); save("asset_moves",M); save("education_registry",education_registry()); save("education_order",education_order()); save("admin_denominators",admin_denominators()); save("distance_to_power",distances()); save("identifiability",[dict(parameter=a,status=b,why=c,needed=d) for a,b,c,d in IDENT])
    save("data_dictionary_v7",[dict(table=t,meaning=m,rows=len(L(t)),fields=sorted({k for r in L(t) for k in r}) if isinstance(L(t),list) else sorted(L(t))) for t,m in TABLES.items() if t!="data_dictionary_v7"])
if __name__=="__main__": main(); print("этап 7 готов")
