"""python3 src/build.py — пересобирает все таблицы в data/ из реестра."""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from model import *
from registry import HYP, CUTOFF
D = os.path.join(os.path.dirname(__file__), "..", "data"); os.makedirs(D, exist_ok=True)
FAM = {"Ибрагимовы","Сарсеновы","Беловичи","Сейтжановы","Абулгазины","Мукашевы","Павлингер","Сейсембаевы","Жакулины","Каныбековы"}
def save(name, rows):
    json.dump(rows, open(f"{D}/{name}.json","w"), ensure_ascii=False, indent=1)
    if isinstance(rows, list):
        keys = []; [keys.append(k) for r in rows for k in r if k not in keys]
        with open(f"{D}/{name}.csv","w",newline="",encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, keys); w.writeheader()
            for r in rows: w.writerow({k: "; ".join(map(str,v)) if isinstance(v,(list,tuple)) else v for k,v in r.items()})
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
    edges.append(dict(id=f"E{i+1:03d}", source=ID[e["source"]], target=ID[e["target"]], source_label=e["source"], target_label=e["target"], **{k:e[k] for k in ("layer","fact","start","start_basis","precision","event_date","end","end_status","last_confirmed","undated")},
        first_confirmed=e["start"], evidence_class=cls, reliability=e["reliability"], source_ids=e["sources"], publishers=len(pubs), used_in_model=e["role"]!="excluded", role=e["role"], note=e["note"]))
save("nodes", nodes); save("edges", edges)
save("sources", [dict(id=k, title=v[0], publisher=v[1], date=v[2], type=v[3], url=v[4], page=v[5], edges=[x["id"] for x in edges if k in x["source_ids"]]) for k,v in SRC.items()])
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
save("centrality_by_year", [r for y in YEARS for r in centrality(y,"confirmed")])
R = {}
ids = lambda y,m,s: select(y,m,SCEN[s][1])
R["impact"] = {f"{y}|{m}|{s}": impact(y,m,s) for y in (2007,2018,2026) for m in MODES for s in ("econ","school")}
R["percolation"] = {f"{y}|{m}|econ": percolation(y,m,"econ") for y in (2007,2018,2026) for m in ("confirmed","possible","cumulative")}
R["nulls"] = {f"{y}|{m}|{s}": nulls(y,m,s) for y in (2007,2013,2018,2022,2026) for m in ("confirmed","possible","cumulative") for s in ("econ",)}
R["coservice"] = [dict(a=a,b=b,org=o,start=lo,end=hi) for a,b,o,lo,hi in coservice()]
# проверки чувствительности за 2026 год
def sh(prs): return round(top_share(prs),4)
co = [(c[0],c[1]) for c in coservice()]
co_y = lambda y: [(c[0],c[1]) for c in coservice() if c[3]<=y<=c[4]]
coh = {}
for e in EDGES:
    if e["layer"]=="edu" and e["role"].startswith("cohort:1"): coh.setdefault(e["role"],[]).append(e["source"])
cp = [(a,b) for g in coh.values() for i,a in enumerate(g) for b in g[i+1:]]
T = {}
for y in (2007,2018,2025,2026):
  for m in ("confirmed","possible","cumulative"):
    I = ids(y,m,"econ"); p = pairs(I)
    T[f"{y}|{m}"] = dict(econ=sh(p), with_personal=sh(pairs(ids(y,m,"social"))), with_same_year_graduates=sh(p+cp), with_school_as_hub=sh(pairs(ids(y,m,"school"))),
      with_coservice=sh(p+(co if m=="cumulative" else co_y(y))), only_A_B=sh(pairs([i for i in I if EDGES[i]["reliability"]!="C"])), two_publishers=sh(pairs([i for i in I if edges[i]["publishers"]>1 or edges[i]["evidence_class"]=="primary"])),
      year_end=sh(pairs([i for i in I if EDGES[i]["end"] is None or EDGES[i]["end"]>y])) if m!="cumulative" else None,
      without_first_evidence_this_year=sh(pairs([i for i in I if not(EDGES[i]["start"]==y and EDGES[i]["start_basis"]=="first_evidence")])),
      without_president_node=sh([q for q in p if "Н. Назарбаев" not in q]))
R["sensitivity"] = T
R["coverage"] = [dict(year=y, events=sum(e["start"]==y and e["start_basis"]=="event" and y>1991 for e in EDGES), first_evidence=sum(e["start"]==y and e["start_basis"]!="event" for e in EDGES), unknown_end=sum(status(e,y)=="unknown" for e in EDGES), confirmed=sum(status(e,y)=="confirmed" for e in EDGES)) for y in YEARS]
G = graph(ids(2026,"cumulative","school")); alt = {}
for t in ("Турлов","Смагулов","Рахимбаев","Вл. Ким","Б. Утемуратов","Сарсеновы"):
    for m in ("confirmed","possible","cumulative"):
      for s in ("econ","school"):
        g = graph(ids(2026,m,s)); a="Т. Кулибаев"
        ok = nx.has_path(g,a,t)
        alt[f"{t}|{m}|{s}"] = dict(path=nx.shortest_path(g,a,t) if ok else None, independent=nx.node_connectivity(g,a,t) if ok and not g.has_edge(a,t) else 0)
R["paths_to_kulibaev"] = alt
save("robustness", R)
if __name__ == "__main__":
    print(json.dumps(R["sensitivity"],ensure_ascii=False,indent=0)); 
    for k,v in R["nulls"].items(): print(k,v)
    for k,v in alt.items(): print(k,v)
    for k in R["impact"]: v=R["impact"][k]; print(k,round(v["base"],3),[(x[0],x[1],x[2]) for x in v["edges"][:4]],[(x[0],x[1]) for x in v["nodes"][:5]],v["layers"])
    for k,v in R["percolation"].items(): print(k,v["by_reliability"],[(c["p"],round(c["mean"],2)) for c in v["curve"][::4]])
    print(R["coverage"])
