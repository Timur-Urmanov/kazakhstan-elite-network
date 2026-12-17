"""Этап 3: воспроизводство элиты, поколения, четыре вида ресурсов, разрезы, сценарии пропусков, мобильность."""
import math
from temporal import *
from forbes_panel import PANEL, BIRTH, SECTOR, SUCCESSOR
from registry import HYP, EDU_OTHER, TRANSFERS
from itertools import combinations
import forbes_power as FP
PEOPLE = RANK+[n for n in EXTRA if EXTRA[n][0]=="person"]
E_ = [EDGES[i] for i in USABLE]
# --- 1. смена состава рейтинга
def turnover():
    """Одинаковая глубина с обеих сторон. Попадание первых N одного года в первые N другого."""
    Y = sorted(PANEL); rows = []; can = lambda s: [SUCCESSOR.get(n,n) for n in s]
    for k in (10,20,30,50):
        for a,b in combinations(Y,2):
            A,B = can(list(PANEL[a])[:k]),can(list(PANEL[b])[:k]); S = sorted(set(A)&set(B)); wa = {SUCCESSOR.get(x,x):v[0] for x,v in PANEL[a].items()}; wb = {SUCCESSOR.get(x,x):v[0] for x,v in PANEL[b].items()}
            rows.append(dict(depth=k,start=a,end=b,years=b-a,stayed=len(S),left=k-len(S),stayed_share=round(len(S)/k,3),annual_exit_rate=round(1-(len(S)/k)**(1/(b-a)),4),spearman=round(spear([wa[n] for n in S],[wb[n] for n in S]),3) if len(S)>3 else None,capital_start_of_stayers=round(sum(wa[n] for n in S)/sum(wa[n] for n in A),3),capital_end_of_stayers=round(sum(wb[n] for n in S)/sum(wb[n] for n in B),3)))
    return rows
def extended_presence():
    """Отдельно: кто из первых 50 прежнего года есть в расширенном списке 2026 года (75 строк)."""
    can = lambda s: {SUCCESSOR.get(n,n) for n in s}; return [dict(start=y,in_top50_2026=len(can(list(PANEL[y])[:50])&can(list(PANEL[2026])[:50])),in_extended_75_2026=len(can(list(PANEL[y])[:50])&can(PANEL[2026])),note="разная глубина, для сравнения темпа обновления не подходит") for y in (2013,2020,2021)]
def ranks(v):
    o = sorted(range(len(v)), key=lambda i:v[i]); r=[0]*len(v); i=0
    while i<len(v):
        j=i
        while j+1<len(v) and v[o[j+1]]==v[o[i]]: j+=1
        for k in range(i,j+1): r[o[k]]=(i+j)/2
        i=j+1
    return r
def spear(a,b): return float(np.corrcoef(ranks(a),ranks(b))[0,1])
def exit_tests(reps=100_000):
    """Связано ли сохранение в рейтинге 2013→2026 с размером состояния, возрастом, отраслью. Перестановочный тест."""
    rng = np.random.default_rng(3); out = []; names = list(PANEL[2013]); fin = {SUCCESSOR.get(n,n) for n in list(PANEL[2026])[:50]}; st = np.array([SUCCESSOR.get(n,n) in fin for n in names])
    for nm,v in (("log состояния 2013", [math.log(PANEL[2013][n][0]) for n in names]),("возраст в 2013", [PANEL[2013][n][1] for n in names])):
        ok = np.array([x is not None for x in v]); x = np.array([q for q in v if q is not None],float); s = st[ok]; d = x[s].mean()-x[~s].mean(); o = np.array([x[p[:s.sum()]].mean()-x[p[s.sum():]].mean() for p in (rng.permutation(len(x)) for _ in range(reps//5))])
        out.append(dict(factor=nm,n=int(ok.sum()),stayed=int(s.sum()),mean_stayed=round(float(x[s].mean()),2),mean_left=round(float(x[~s].mean()),2),difference=round(float(d),3),p_two_sided=round(float((np.sum(np.abs(o)>=abs(d)-1e-12)+1)/(len(o)+1)),4)))
    return out
def leavers():
    last = {}; 
    for y in sorted(PANEL):
        for n in PANEL[y]: last[n] = y
    f = {}
    for y in sorted(PANEL,reverse=True):
        for n in PANEL[y]: f[n] = y
    return [dict(name=n,first_listed=f[n],last_listed=y,peak_usd_m=max(PANEL[q][n][0] for q in PANEL if n in PANEL[q]),links_in_registry=sum(n in (e["source"],e["target"]) and not e["derived"] for e in E_)) for n,y in sorted(last.items(),key=lambda t:-max(PANEL[q][t[0]][0] for q in PANEL if t[0] in PANEL[q])) if y<2026]
# --- 2. поколения
ERAS = [("до 1991",-9999,1991),("1992–1999",1992,1999),("2000–2009",2000,2009),("2010–2018",2010,2018),("после 2019",2019,9999)]
era = lambda y: next(n for n,a,b in ERAS if a<=y<=b)
def entry(n):
    """Первая датированная роль или сделка. Если её нет — только верхняя граница (первое упоминание)."""
    L = [e for e in E_ if e["source"]==n and e["layer"] in ("own","mgmt","office","priv","deal")]
    ev = [e["start"] for e in L if e["start_basis"]=="event"]; fb = [y for y in PANEL if n in PANEL[y]]; up = min([e["start"] for e in L if e["role"]!="past"]+fb+[2026])
    return (min(ev),"документ") if ev and min(ev)<=up else (up,"не позже")
def generations():
    P = [dict(node=n,in_2026=n in W,usd_m=W.get(n),birth_year=BIRTH.get(n),age25_year=BIRTH[n]+25 if n in BIRTH else None,age25_era=era(BIRTH[n]+25) if n in BIRTH else None,entry_year=entry(n)[0],entry_basis=entry(n)[1],entry_era=era(entry(n)[0]) if entry(n)[1]=="документ" else "не установлено",
        power="прямая" if n in FP.A else "косвенная" if n in FP.B else "не найдена",office_years=admin(n)["years"],kin_links=sum(e["layer"] in ("kin","marriage") and n in (e["source"],e["target"]) for e in E_)) for n in RANK]
    S = []
    for key in ("age25_era","entry_era"):
        for g in [x[0] for x in ERAS]+["не установлено",None]:
            q = [p for p in P if p[key]==g]
            if q: w = sorted(p["usd_m"] for p in q); S.append(dict(grouping="возраст 25 лет" if key=="age25_era" else "первая датированная роль",generation=g or "возраст неизвестен",people=len(q),capital_share=round(sum(w)/TOTAL,4),median_usd_m=w[len(w)//2],direct_power=sum(p["power"]=="прямая" for p in q),indirect_power=sum(p["power"]=="косвенная" for p in q),held_office=sum(p["office_years"]>0 for p in q),with_kin=sum(p["kin_links"]>0 for p in q)))
    return P,S
# --- 3. четыре вида ресурсов, без общей суммы
RK = {"Президент":5,"Премьер-министр":4,"Вице-премьер":4,"Руководитель":2}
def admin(n):
    L = [e for e in E_ if e["source"]==n and e["layer"]=="office" and e["role"]!="excluded"]; yrs=set()
    for e in L:
        if e["role"]!="past": yrs |= set(range(e["start"],(e["end"] or e["last_confirmed"])+1))
    def lv(e):
        f,t = e["fact"],e["target"]
        if f=="Президент" : return 5
        if f.startswith(("Премьер","Вице-премьер")) or "первый заместитель премьер" in f or "спикер" in f: return 4
        if f in ("Министр","Председатель","Аким","Министр энергетики, индустрии и торговли") or "секретарь Совбеза" in f or "министр финансов" in f or t=="Администрация президента": return 3
        return 2 if "Советник" not in f and "Сенатор"!=f else 1
    return dict(years=len(yrs),organisations=len({e["target"] for e in L}),top_level=max(map(lv,L),default=0))
def resources():
    out = []
    for n in PEOPLE:
        mine = [e for e in E_ if n in (e["source"],e["target"]) and not e["derived"]]; own = {e["target"] for e in mine if e["layer"]=="own" and e["source"]==n}; a = admin(n)
        pr = [e for e in mine if e["layer"]=="priv"]; tr = [t for t in TRANSFERS if n in (t[1],t[2]) and ({t[1],t[2]}&{"Минфин","Самрук-Қазына","КазМунайГаз"})]
        via = [e for e in E_ if e["layer"]=="aid" and e["source"] in own]
        out.append(dict(node=n,in_2026=n in W,econ_usd_m_2026=W.get(n),econ_peak_listed=max([PANEL[y][n][0] for y in PANEL if n in PANEL[y]],default=None),econ_assets=len(own),
            social_kin=len({x for e in mine if e["layer"] in ("kin","marriage") for x in (e["source"],e["target"])}-{n}),social_friends=len({x for e in mine if e["layer"] in ("klass","group","friend") for x in (e["source"],e["target"])}-{n}),social_groups=len({e["target"] for e in mine if e["layer"] in ("alumni","school","univ","faculty")}),
            admin_years=a["years"],admin_orgs=a["organisations"],admin_level=a["top_level"],state_privatisation=len(pr),state_transfers=len(tr),state_orders=sum(e["layer"]=="procure" for e in mine),state_aid_direct=sum(e["layer"]=="aid" for e in mine),state_aid_to_own_assets=len(via)))
    return out
def resource_overlap(R):
    F = {"экономический":lambda r:(r["econ_usd_m_2026"] or 0)>=1000 or (r["econ_peak_listed"] or 0)>=1000,"социальный":lambda r:r["social_kin"]+r["social_friends"]>=2,"административный":lambda r:r["admin_level"]>=2,"доступ к ресурсам государства":lambda r:r["state_privatisation"]+r["state_transfers"]+r["state_orders"]+r["state_aid_direct"]+r["state_aid_to_own_assets"]>0}
    k = {n:{r["node"] for r in R if f(r)} for n,f in F.items()}; return dict(sizes={n:len(v) for n,v in k.items()},overlaps=[dict(a=a,b=b,both=len(k[a]&k[b])) for a,b in combinations(k,2)],all_four=sorted(set.intersection(*k.values())),three=sorted(n for n in PEOPLE if sum(n in v for v in k.values())==3))
# --- 4. центральность во времени, разрезы, удаление людей
def temporal_centrality(mode, scen="econ"):
    acc = {n:[0,0,0] for n in PEOPLE}
    for y in YEARS:
        G = graph(select(y,mode,SCEN[scen][1])); H = G.subgraph([n for n in G if G.degree(n)]); b = nx.betweenness_centrality(H,normalized=False); ap = set(nx.articulation_points(H))
        for n in H:
            if n in acc: acc[n][0]+=b[n]; acc[n][1]+=n in ap; acc[n][2]+=1
    r = len(RANK); ids = LID(SCEN[scen][1],mode); base = int(reach(ids,mode)[:r,:r].sum()); rows=[]
    for n,(b,a,k) in acc.items():
        if k: rows.append(dict(node=n,in_2026=n in W,mode=mode,mean_betweenness=round(b/len(YEARS),2),articulation_years=a,active_years=k))
    top = sorted(rows,key=lambda x:(-x["mean_betweenness"],-x["articulation_years"]))[:40]
    for x in top:
        n=x["node"]; Q = reach([i for i in ids if n not in (EDGES[i]["source"],EDGES[i]["target"])],mode)[:r,:r]; own = 2*0
        x["paths_lost"] = base-int(Q.sum())-(int(reach(ids,mode)[:r,:r][IX[n]].sum()+reach(ids,mode)[:r,:r][:,IX[n]].sum())-2 if n in W else 0)
    return top
def min_cuts(mode, y=2026, k=12, scen="econ"):
    G = graph(select(y,mode,SCEN[scen][1])); T = sorted(W,key=lambda n:-W[n])[:k]; rows=[]
    for a,b in combinations(T,2):
        if G.has_edge(a,b) or not nx.has_path(G,a,b): rows.append(dict(a=a,b=b,mode=mode,size=None,cut=["прямая связь"] if G.has_edge(a,b) else [],connected=G.has_edge(a,b))); continue
        c = nx.minimum_node_cut(G,a,b); rows.append(dict(a=a,b=b,mode=mode,size=len(c),cut=sorted(c),connected=True))
    return rows
def removal(pr, n):
    """Сравнение на одном наборе: состояния всех, кроме n. До удаления n ещё соединяет, но его деньги не считаются."""
    own = W.get(n,0); T = TOTAL-own; w = dict(W); w[n] = 0 if n in W else w.get(n,0); w = {k:v for k,v in w.items() if k in W}
    sb,cb = comps(pr,w); pa = [p for p in pr if n not in p]; sa,ca = comps(pa,w)
    def ordered(pp): G = nx.Graph(); G.add_nodes_from(RANK); G.add_edges_from(pp); return sum((k:=sum(x in W and x!=n for x in c))*(k-1) for c in nx.connected_components(G))
    return dict(node=n,in_2026=n in W,excluded_usd_m=own,remaining_usd_m=T,share_before=round(max(sb.values())/T,4),share_after=round(max(sa.values())/T,4),connectivity_loss=round((max(sb.values())-max(sa.values()))/T,4),pairs_before=ordered(pr),pairs_after=ordered(pa))
def person_removal(mode, y, scen="econ", k=12):
    pr = pairs(select(y,mode,SCEN[scen][1])); P_ = [n for n in PEOPLE if any(n in p for p in pr)]; one = sorted((removal(pr,n) for n in P_),key=lambda x:(-x["connectivity_loss"],-(x["pairs_before"]-x["pairs_after"])))
    G = nx.Graph(); G.add_edges_from(pr); seq=[]; gone=[]
    for j in range(1,k+1):
        c = [n for n in G if n in PEOPLE]
        if not c: break
        b = nx.betweenness_centrality(G); n = max(c,key=lambda x:(b[x],x)); gone.append(n); G.remove_node(n); T = TOTAL-sum(W.get(x,0) for x in gone); w = {x:(0 if x in gone else v) for x,v in W.items()}
        seq.append(dict(removed=j,node=n,in_2026=n in W,excluded_total_usd_m=TOTAL-T,share_before=round(max(comps(pr,w)[0].values())/T,4),share_after=round(max(comps(list(G.edges()),w)[0].values())/T,4)))
    return dict(year=y,mode=mode,base=round(top_share(pr),4),single=one[:15],sequence=seq)
# --- 5. сценарии пропущенных связей
def universe(y): return [n for n in PEOPLE if LO[IX[n]]<=y<=HI[IX[n]]]
def missing_pools(y):
    """Все сценарии — подмножества одного множества пар живых людей реестра."""
    live = set(universe(y)); S = {k:set() for k in ("школа","вуз","отрасль","работодатель","деловое сообщество")}; add = lambda k,g: S[k].update(tuple(sorted(p)) for p in combinations(sorted(set(g)&live),2))
    for t,es in INST().items(): add("школа" if t=="РФМШ" else "вуз",[EDGES[i]["source"] for i in es])
    for s in set(SECTOR.values())-{"div"}: add("отрасль",[n for n in SECTOR if SECTOR[n]==s])
    for t in {e["target"] for e in E_ if e["layer"] in ("office","mgmt","career")}: add("работодатель",[e["source"] for e in E_ if e["layer"] in ("office","mgmt","career") and e["target"]==t and e["start"]<=y])
    G = nx.Graph(); G.add_edges_from(pairs([i for i in USABLE if EDGES[i]["layer"] in SCEN["econ"][1] and EDGES[i]["start"]<=y]))
    for n in live:
        if n in G: S["деловое сообщество"].update(tuple(sorted((n,m))) for m,k in nx.single_source_shortest_path_length(G,n,4).items() if m!=n and m in live)
    S["без условия"] = {tuple(sorted(p)) for p in combinations(sorted(live),2)}; return S
def missing_scenarios(y, mode, reps=100_000):
    pr = pairs(select(y,mode,SCEN["econ"][1])); have = {tuple(sorted(p)) for p in pr}; a = I([IX[p[0]] for p in pr]); b = I([IX[p[1]] for p in pr]); out=[]; kinds = {"все пары":lambda p:True,"оба в рейтинге 2026":lambda p:p[0] in W and p[1] in W,"через человека вне рейтинга":lambda p:(p[0] in W)!=(p[1] in W)}
    for s,(k,full) in enumerate(sorted(missing_pools(y).items())):
        for r,(kn,f) in enumerate(kinds.items()):
            pool = sorted(p for p in full-have if f(p))
            if not pool: continue
            u = I([IX[p[0]] for p in pool]); v = I([IX[p[1]] for p in pool]); al = round(top_share(pr+pool),4)
            for h in (5,10,20,40):
                if len(pool)<h: continue
                x = np.zeros(reps); C.seed(ctypes.c_uint64(61+s*100+r*10+h)); C.add_pairs(NN,P(WV),TT,len(a),P(a),P(b),h,len(pool),P(u),P(v),reps,P(x)); out.append(dict(year=y,mode=mode,scenario=k,endpoints=kn,possible_pairs=len(pool),added=h,base=round(top_share(pr),4),mean=round(float(x.mean()),4),lo=round(float(np.quantile(x,.025)),4),hi=round(float(np.quantile(x,.975)),4),above_half=round(float((x>.5).mean()),4),if_all_true=al))
    return out
def publisher_dropout(y=2026):
    """Замена оценки Чао: что будет, если исключить целого издателя."""
    pub = {}
    for i in USABLE:
        for s in EDGES[i]["sources"]: pub.setdefault(SRC[s][1],set()).add(i)
    out=[]
    for p,ids in pub.items():
        lost = {i for i in ids if {SRC[s][1] for s in EDGES[i]["sources"]}=={p}}
        if lost: out.append(dict(publisher=p,links_only_here=len(lost),**{m: round(top_share(pairs([i for i in select(y,m,SCEN["econ"][1]) if i not in lost])),4) for m in ("documented","possible","cumulative")}))
    return sorted(out,key=lambda x:-x["links_only_here"])
# --- 6. образование
def education():
    ever = {n for y in PANEL for n in PANEL[y]}|set(W); kn = {e["source"] for e in E_ if e["layer"] in STUDY_LAYERS}|{x[0] for x in EDU_OTHER}; rows=[]; off = {e["source"] for e in E_ if e["layer"]=="office"}
    pol = {"КазГУ":"свыше 100","Нархоз":"35","КазПТИ":"11","МГУ":"7"}
    for t,es in sorted(INST().items()):
        m = sorted({EDGES[i]["source"] for i in es}); rows.append(dict(institution=t,kind="школа" if t=="РФМШ" else "вуз",named_in_registry=len(m),ranking_2026=len([n for n in m if n in W]),ever_forbes=len([n for n in m if n in ever]),held_office=len([n for n in m if n in off]),officials_2017=pol.get(t,"не указано"),names=m))
    cls = {}
    for i in INST()["РФМШ"]:
        e = EDGES[i]; cls.setdefault(str(e["study_to"]) if e["study_to"] else "год неизвестен",[]).append(e["source"])
    return dict(rows=sorted(rows,key=lambda x:(x["kind"],-x["ever_forbes"])),rfmsh_by_year=[dict(year=k,names=sorted(v)) for k,v in sorted(cls.items())],graduates_claims=[dict(institution="РФМШ",count="более 6 000",as_of="2006, 34 года школе",source="FMU"),dict(institution="РФМШ",count="около 6 000 в базе",as_of="2011",source="AZT11"),dict(institution="РФМШ",count="свыше 7 000",as_of="2016, 44 года школе",source="EH16"),dict(institution="РФМШ",count="более 12 000",as_of="2026",source="BBK29")],ranking_nodes_with_known_education=len([n for n in W if n in kn]),ranking_nodes=len(W),rate=None,rate_note="Доля не вычисляется: неизвестны полный числитель (образование известно не у всех) и выпуск по годам, а общие числа источников расходятся по темпу роста.")
DATA_NEEDS = [
 ("Происхождение родителей","не найдено","Нет ни для одного списка. Биографии называют место рождения, но не профессию и доход родителей."),
 ("Образование участников рейтинга","частично","Известно у 20 из 93 узлов, и чаще у тех, о ком больше пишут."),
 ("Число выпускников по учреждению и году","почти нет","Для РФМШ есть четыре общих числа за разные годы, выпуска по годам нет."),
 ("Сравнимая группа людей вне элиты","нет","В реестре только элита и посредники. Без остальных людей вероятность попасть в элиту вычислить нельзя."),
 ("Связи людей вне элиты","нет","По той же причине эффект связей на шанс войти в элиту не оценивается."),
 ("Мобильность населения по образованию","существует, не загружено","Всемирный банк использует для Казахстана опрос LiTS 2016 года; есть раунды 2010 и 2022–2023 годов. Микроданные и значения по Казахстану получить не удалось."),
 ("Мобильность по доходам и богатству","не найдено","Опросы не охватывают самых богатых, а налоговые данные по родителям и детям не публикуются."),
 ("Списки Forbes","есть","Полные списки 2013, 2020, 2021 и 2026 годов позволяют измерить сохранение места внутри элиты, но не вход в неё из населения."),
]
def panel_generations():
    """Состав списков Forbes по году, когда участнику исполнилось 25 лет. Возраст есть не у всех."""
    out=[]
    for y,L in PANEL.items():
        q = list(L.items())[:50]; kn = [(n,v) for n,v in q if n in BIRTH]; T = sum(v[0] for _,v in kn)
        for g,a,b in ERAS:
            s = [(n,v) for n,v in kn if a<=BIRTH[n]+25<=b]; out.append(dict(year=y,generation=g,people=len(s),with_age=len(kn),share_people=round(len(s)/len(kn),3),share_capital=round(sum(v[0] for _,v in s)/T,3)))
    return out
