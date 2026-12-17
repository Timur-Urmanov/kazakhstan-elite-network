"""python3 src/build.py — пересобирает все таблицы в data/ из реестра."""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from model import *
from temporal import *
from registry import HYP, CUTOFF, CONTINUITY_TESTS
import stage5   # добавляет источники этапа 5 до сохранения таблицы источников
from paths import DATA as D
D = D; os.makedirs(D, exist_ok=True)
FAM = {"Ибрагимовы","Сарсеновы","Беловичи","Сейтжановы","Абулгазины","Мукашевы","Павлингер","Сейсембаевы","Жакулины","Каныбековы"}
def save(name, rows):
    json.dump(rows, open(f"{D}/{name}.json","w"), ensure_ascii=False, indent=1)
    if isinstance(rows, list):
        keys = []; [keys.append(k) for r in rows for k in r if k not in keys]
        with open(f"{D}/{name}.csv","w",newline="",encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, keys); w.writeheader()
            for r in rows: w.writerow({k: "; ".join(map(str,v)) if isinstance(v,(list,tuple)) else v for k,v in r.items()})
import re
def page_url(v):
    """Ссылка на первую указанную страницу PDF."""
    m = re.search(r"(?:стр\.|с\.|p\.)\s*(\d+)", v[5] or ""); return f"{v[4].split('#')[0]}#page={m.group(1)}" if m and ".pdf" in v[4].lower() else v[4]
ID = {}
nodes = []
for i,n in enumerate(RANK):
    ID[n] = f"N{i+1:03d}"
    nodes.append(dict(id=ID[n], label=n, type="family" if n in FAM else "pair" if n=="Козлова и Соколова" else "person", in_ranking=True, wealth_usd_m=W[n], wealth_year=2026, wealth_basis="оценка Forbes Kazakhstan 2026 после устранения двойного счёта", note=""))
for j,(n,(t,note)) in enumerate(EXTRA.items()):
    ID[n] = f"N{len(RANK)+j+1:03d}"
    nodes.append(dict(id=ID[n], label=n, type=t, in_ranking=False, wealth_usd_m=None, wealth_year=None, wealth_basis="состояние неизвестно или неприменимо, в суммы не входит", note=note))
edges = []
for i,e in enumerate(EDGES):
    S = [SRC[s] for s in e["sources"]]
    pubs = sorted({s[1] for s in S})
    cls = "primary" if any(s[3]=="primary" for s in S) else "testimony" if all(s[3]=="testimony" for s in S) else "secondary"
    edges.append(dict(id=e["id"], source=ID[e["source"]], target=ID[e["target"]], source_label=e["source"], target_label=e["target"], **{k:e[k] for k in ("layer","nature","fact","start","start_basis","precision","event_date","end","end_status","last_confirmed","undated","end_date","term","derived")}, **{k:e.get(k) for k in ("study_from","study_to","grad_lo","grad_hi","study_basis","past_lo")},
        **{k:v for k,v in DT[i].items() if k!="end_event"}, evidence_class="derived" if e["derived"] else cls, status="модель: совпадение" if e["derived"] else "подтверждённый факт" if e["reliability"] in "AB" else "слабое свидетельство", reliability=e["reliability"], source_ids=e["sources"], publishers=len(pubs), used_in_model=e["role"]!="excluded", role=e["role"], note=e["note"]))
save("nodes", nodes); save("edges", edges)
save("sources", [dict(id=k, title=v[0], publisher=v[1], date=v[2], type=v[3], url=v[4], page=v[5], page_url=page_url(v), locator="страница документа" if v[5] else "веб-страница целиком", edges=[x["id"] for x in edges if k in x["source_ids"]]) for k,v in SRC.items()])
save("dedupe", [
 dict(step="Мужской список",usd_m=60840,note="75 строк, рейтинг 2026"), dict(step="Женский список",usd_m=8107,note="25 строк"),
 dict(step="Прямые повторы",usd_m=-6157,note="Д. Кулибаева 5400, Д. Назарбаева 550, А. Есім 207"),
 dict(step="Участницы внутри семейных строк",usd_m=-734,note="Ибрагимова 650, Сейтжановы 84"),
 dict(step="Доля семьи уже учтена у мужа или партнёра",usd_m=-223,note="Сейсембаева 48, А. Сулейменова 175"),
 dict(step="Итог, базовый сценарий",usd_m=TOTAL,note="Знаменатель всех долей"),
 dict(step="Спорно: Анжела и Карина Сарсеновы",usd_m=291,note="249 + 42. Диапазон итога 61 542–62 056")])
H=[]
for n,u,ys,vs in (("Д. Кулибаева","FDK",range(2012,2027),[1258,1300,1800,2100,2100,2200,3100,3100,2900,2900,3900,4300,5000,5300,5400]),("Ибрагимовы","FIBR",range(2021,2027),[980,1290,1320,1500,2060,1677]),("Д. Назарбаева","FDN",[2012,2013,2022,2023,2024,2025,2026],[593,595,584,590,590,571,550])):
    H += [dict(node=ID[n], label=n, year=y, usd_m=v, source=u) for y,v in zip(ys,vs)]
save("wealth_history", H)
save("hypotheses_outside_graph", [dict(claim=a,why=b,source_ids=c.split(),decision=d) for a,b,c,d in HYP])
M = [metrics(y,m,s) for y in YEARS for m in MODES for s in SCEN]; save("metrics_by_year", M)
save("centrality_by_year", [r for y in YEARS for r in centrality(y,"interpolated")])
R = {}
ids = lambda y,m,s: select(y,m,SCEN[s][1])
R["impact"] = {f"{y}|{m}|{s}": impact(y,m,s) for y in (2007,2018,2026) for m in MODES for s in ("econ","social")}
R["percolation"] = {f"{y}|{m}|econ": percolation(y,m,"econ") for y in (2007,2018,2026) for m in ("documented","interpolated","possible","cumulative")}
R["coservice"] = [dict(a=a,b=b,org=o,start=lo,end=hi) for a,b,o,lo,hi in coservice()]
# проверки чувствительности за 2026 год
def sh(prs): return round(top_share(prs),4)
co = [(c[0],c[1]) for c in coservice()]
co_y = lambda y: [(c[0],c[1]) for c in coservice() if c[3]<=y<=c[4]]
cp = pairs([i for i in USABLE if EDGES[i]["layer"]=="parallel"])
T = {}
for y in (2007,2018,2025,2026):
  for m in ("documented","interpolated","possible","cumulative"):
    I = ids(y,m,"econ"); p = pairs(I)
    T[f"{y}|{m}"] = dict(econ=sh(p), with_personal=sh(pairs(ids(y,m,"social"))), with_same_year_graduates=sh(p+cp), 
      with_coservice=sh(p+(co if m=="cumulative" else co_y(y))), only_A_B=sh(pairs([i for i in I if EDGES[i]["reliability"]!="C"])), two_publishers=sh(pairs([i for i in I if edges[i]["publishers"]>1 or edges[i]["evidence_class"]=="primary"])),
      year_end=sh(pairs([i for i in I if EDGES[i]["end"] is None or EDGES[i]["end"]>y])) if m!="cumulative" else None,
      without_first_evidence_this_year=sh(pairs([i for i in I if not(EDGES[i]["start"]==y and EDGES[i]["start_basis"]=="first_evidence")])),
      without_president_node=sh([q for q in p if "Н. Назарбаев" not in q]))
R["sensitivity"] = T
R["coverage"] = [dict(year=y, events=sum(e["start"]==y and e["start_basis"]=="event" and y>1991 for e in EDGES), first_evidence=sum(e["start"]==y and e["start_basis"]!="event" for e in EDGES), unknown_end=sum(status(e,y)=="unknown" for e in EDGES), confirmed=sum(status(e,y)=="interpolated" for e in EDGES)) for y in YEARS]
G = graph(ids(2026,"cumulative","school")); alt = {}
for t in ("Турлов","Смагулов","Рахимбаев","Вл. Ким","Б. Утемуратов","Сарсеновы"):
    for m in ("interpolated","possible","cumulative"):
      for s in ("econ","school"):
        g = graph(ids(2026,m,s)); a="Т. Кулибаев"
        ok = nx.has_path(g,a,t)
        alt[f"{t}|{m}|{s}"] = dict(path=nx.shortest_path(g,a,t) if ok else None, independent=nx.node_connectivity(g,a,t) if ok and not g.has_edge(a,t) else 0)
R["paths_to_kulibaev"] = alt
save("robustness", R)

# ================= ЭТАП 2 =================
REPS = 100_000
f4 = lambda x: round(float(x),4)
save("temporal_decomposition", [decompose(m,s) for m in ("events","documented","interpolated","possible") for s in ("econ","social","school")])
save("ownership_relations", ownership_pairs())
from registry import TRANSFERS
save("transfers", [dict(asset=a,seller=b,buyer=c,date=d,stake=x,source_ids=q.split()) for a,b,c,d,x,q in TRANSFERS])
same, gen = transfer_chains(); save("transfer_chains", [dict(kind="один актив",**x) for x in same]+[dict(kind="разные активы",**x) for x in gen])
save("transfer_reach", [dict(source=k,reaches=v) for k,v in sorted(transfer_reach().items())])
P0 = []
for a in ("Т. Кулибаев","Н. Назарбаев","Вяч. Ким","Б. Утемуратов"):
    for b in ("Турлов","Смагулов","Рахимбаев","Вл. Ким","Вяч. Ким","Сарсеновы","Артыкбаев","Т. Кулибаев"):
        if a!=b:
            for m in ("documented","interpolated","possible"):
                for s in ("econ","school"):
                    x, y = earliest(a,b,m,SCEN[s][1]), earliest(b,a,m,SCEN[s][1])
                    P0.append(dict(source=a,target=b,mode=m,scenario=s,forward=" → ".join(f"{n} ({t})" for n,t,_ in x) if x else None, backward=" → ".join(f"{n} ({t})" for n,t,_ in y) if y else None))
save("earliest_paths", P0)
save("institution_effects", [institutions(y,m) for y in YEARS for m in ("documented","interpolated","possible","cumulative")])
save("hub_removal", [dict(year=y,mode=m,**r) for y in (2007,2018,2026) for m in ("documented","interpolated","possible","cumulative") for r in hub_attack(y,m)])
save("intermediaries", intermediaries())
save("continuity_tests", [dict(link=a,verdict=b,evidence=c,source_ids=d.split()) for a,b,c,d in CONTINUITY_TESTS])
CG = []
for y in YEARS:
    r = dict(year=y, documented=f4(top_share(pairs(select2(y,"documented",SCEN["econ"][1])))))
    for g in (1,2,3,5,10): r[f"gap_{g}"] = f4(top_share(pairs(select2(y,"interpolated",SCEN["econ"][1],g))))
    r["interpolated"] = f4(top_share(pairs(select2(y,"interpolated",SCEN["econ"][1])))); r["without_boards_no_stake"] = f4(top_share(pairs([i for i in select2(y,"interpolated",SCEN["econ"][1]) if EDGES[i]["role"]!="independent"]))); r["possible_without_boards_no_stake"] = f4(top_share(pairs([i for i in select2(y,"possible",SCEN["econ"][1]) if EDGES[i]["role"]!="independent"]))); CG.append(r)
save("continuity_by_gap", CG); save("date_uncertainty", dates_mc(REPS))
NM = {f"{y}|{m}": nulls2(y,m,reps=REPS) for y in (1999,2007,2018,2026) for m in ("documented","interpolated","possible","cumulative")}
TM = {m: null_times(m,reps=REPS) for m in ("documented","interpolated","possible")}; SM = [x for y in (2007,2018,2026) for m in ("documented","interpolated","possible") for x in null_institutions(y,m,REPS)]
from stage4 import *
SN = [x for m in ("documented","possible","cumulative") for x in strata_nulls(2026,m,REPS)]
# одна семья проверок: поправки Холма и Бенджамини — Хохберга считаются по всем моделям сразу
FAM_ = [v for x in NM.values() for v in x.values() if isinstance(v,dict)]+list(TM.values())+[x for x in SM if x["testable"]]+SN
for v in FAM_: v["p_two_sided"] = round(min(1,2*min(v["p_upper"],v["p_lower"])),6); v["informative"] = v["hi"]>v["lo"]
O_ = sorted(FAM_, key=lambda v:v["p_two_sided"]); run = 0; n_ = len(O_)
for r,v in enumerate(O_): run = max(run,min(1,v["p_two_sided"]*(n_-r))); v["p_holm"] = round(run,5)
run = 1
for r in range(n_-1,-1,-1): run = min(run,O_[r]["p_two_sided"]*n_/(r+1)); O_[r]["q_bh"] = round(run,5)
HL = {f"{y}|interpolated": hidden_links(y,"interpolated",REPS) for y in (2007,2018,2026)}
f1, f2 = (sum(x["publishers"]==k and x["used_in_model"] for x in edges) for k in (1,2))
lag = sorted(d["first_published"]-d["start_latest"] for d,e in zip(DT,EDGES) if e["nature"]=="датированная связь" and d["first_published"] and not(e["start_basis"]=="event" and e["start"]==1991)); from collections import Counter
save("null_models", dict(reps=REPS, links=NM, interval_order=TM, institutions=SM, strata=SN, hidden_links=HL, tests_total=n_, significant_raw=sum(v["p_two_sided"]<.05 for v in FAM_), significant_bh=sum(v["q_bh"]<.05 for v in FAM_), significant_holm=sum(v["p_holm"]<.05 for v in FAM_)))
save("evidence_dating", dict(continuity=dict(Counter(d["continuity"] for d in DT)), start_event=sum(d["event_start"] is not None for d in DT), dated_links=sum(e["nature"]=="датированная связь" for e in EDGES), by_nature=dict(Counter(e["nature"] for e in EDGES)), start_unknown=sum(d["event_start"] is None and e["nature"]=="датированная связь" for d,e in zip(DT,EDGES)), end_event=sum(e["end"] is not None for e in EDGES), end_unknown=sum(e["end"] is None and e["last_confirmed"]<2026 and e["nature"]=="датированная связь" for e in EDGES),
    lag_median=lag[len(lag)//2], lag_over_5=sum(x>5 for x in lag), lag_known=len(lag), publishers_1=f1, publishers_2=f2, unobserved_link_years=sum(d["unobserved_years"] for d in DT)))
# ================= ЭТАП 3 =================
from stage3 import *
save("forbes_panel", [dict(year=y,rank=i+1,name=n,usd_m=v[0],age=v[1]) for y,L in PANEL.items() for i,(n,v) in enumerate(L.items())])
save("elite_turnover", turnover()); save("extended_list", extended_presence()); save("exit_tests", exit_tests()); save("former_members", leavers()); save("panel_generations", panel_generations())
GP, GS = generations(); save("generations_people", GP); save("generations_summary", GS)
RS = resources(); save("resources", RS); save("resource_overlap", resource_overlap(RS))
save("temporal_centrality", [x for m in ("documented","interpolated","possible") for x in temporal_centrality(m)])
save("min_cuts", [x for m in ("documented","possible","cumulative") for x in min_cuts(m)]); save("incompleteness",[x for m in ("documented","possible","cumulative") for x in incompleteness(2026,m)])
save("person_removal", [person_removal(m,y) for y in (2007,2018,2026) for m in ("documented","possible","cumulative")])
save("missing_links", [x for y,m in ((2007,"documented"),(2018,"documented"),(2026,"documented"),(2026,"possible")) for x in missing_scenarios(y,m,REPS)])
save("publisher_dropout", publisher_dropout()); save("education", education())
save("mobility_data_needs", [dict(needed=a,status=b,comment=c) for a,b,c in DATA_NEEDS])
TY_ = {"klass":"один класс, назван источником","group":"учебная группа или курс, названы источником","parallel":"один год выпуска, совпадение","friend":"дружба, названа источником","coserv":"одна организация в одни годы, совпадение","career":"прежнее место работы","school":"школа, факт учёбы","univ":"вуз, факт учёбы","faculty":"факультет, факт учёбы","alumni":"объединение или фонд"}
save("social_ties", [dict(id=x["id"],a=x["source_label"],b=x["target_label"],type=TY_[x["layer"]],status=x["status"],nature=x["nature"],**{k:x[k] for k in ("fact","study_from","study_to","grad_lo","grad_hi","study_basis","origin_date","observed_years","termination_date","published","source_ids")}) for x in edges if x["layer"] in TY_])
# ================= ЭТАП 4 =================
save("economic_groups", [dict(name=n,group=g) for n,g in sorted(GROUP.items(),key=lambda t:t[1])]); save("group_turnover", group_turnover())
OG = origins(); save("capital_origins", OG); save("capital_origins_summary", origin_summary(OG))

CL = changelog(); save("changes_v5_v6", CL)
# ================= ЭТАП 5 =================
from stage5 import *
save("group_definitions", group_definitions()); save("group_contested", contested_range()); save("group_years", group_years()); save("group_events", group_events()); save("managers_to_owners", managers_to_owners())
FT = newcomer_features(); save("newcomer_features", FT); save("independence_bounds", independence_bounds(FT)); save("newcomer_matrix", newcomer_matrix(FT)); save("renewal", renewal(FT,50)+renewal(FT,75))
SP = school_pairs(); save("school_pairs", SP); save("school_summary", school_summary(SP)); KR = careers(); save("careers", KR); save("career_summary", career_summary(KR))
OF = officials5(); save("officials", OF); save("officials_coverage", [dict(offices=a,period=b,status=c,source_ids=d.split()) for a,b,c,d in COVERAGE5]); save("admin_renewal", admin_renewal(OF))
CR,CS = capital_coverage(); save("initial_capital", CR); save("initial_capital_summary", CS); save("asset_history", [dict(asset=a,date=b,seller=c,buyer=d,price=e,level=f,note=g,source_ids=h.split()) for a,b,c,d,e,f,g,h in ASSETS]+[dict(asset=a,date=d,seller=b or "не назван",buyer=c,price="",level="документ" if any(SRC[s][3]=="primary" for s in q.split()) else "деловая пресса",note=x,source_ids=q.split()) for a,b,c,d,x,q in TRANSFERS])
save("cases", [dict(person=k,phase=a,date=b,event=c,source_ids=q.split()) for k,v in CASES.items() for a,b,c,q in v])
save("claims", [dict(id=f"C{i+1:02d}",type=a,claim=b,quote=c,source_id=d,title=SRC[d][0],publisher=SRC[d][1],published=SRC[d][2],url=page_url(SRC[d]),place=SRC[d][5] or "не указано",accessed=ACCESSED,level=e,quote_basis=f,refuted_by=g) for i,(a,b,c,d,e,f,g) in enumerate(CLAIMS)])
save("broker_sensitivity", broker_definitions()); save("political_sensitivity", political_definitions())
from stage7_tables import TABLES as T7
DD = [dict(table=a,field=b.strip(),meaning=c) for a,bs,c in DICT for b in bs.split(", ")]; have = {(x["table"],x["field"]) for x in DD}; auto = []
for f in sorted(os.listdir(D)):
    if f.endswith(".json") and f not in ("data_dictionary.json","layout.json","page_data.json",*(f"{t}.json" for t in T7)):
        v = json.load(open(f"{D}/{f}")); n = f[:-5]
        rows_ = v if isinstance(v,list) else [v]
        for k in dict.fromkeys(k for r in rows_ if isinstance(r,dict) for k in r):
            ty = sorted({type(r[k]).__name__ for r in rows_ if isinstance(r,dict) and r.get(k) is not None}); m_ = next((x["meaning"] for x in DD if (x["table"],x["field"])==(n,k)), next((x["meaning"] for x in DD if x["field"]==k),"Служебный или расчётный показатель, см. код и отчёт")); auto.append(dict(table=n,field=k,types=ty,filled=sum(isinstance(r,dict) and r.get(k) not in (None,"",[]) for r in rows_),rows=len(rows_),meaning=m_))
save("data_dictionary", auto)
if __name__ == "__main__":
    print("готово:", len(edges), "связей,", len(nodes), "узлов,", n_, "проверок")
