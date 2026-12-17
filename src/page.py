"""Собирает site/index.html из data/ и шаблона."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from registry import CEASED
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); J = lambda n: json.load(open(f"{R}/data/{n}.json"))
P, nodes, edges, rob, M = J("layout"), J("nodes"), J("edges"), J("robustness"), J("metrics_by_year")
ix = {n["label"]: i for i, n in enumerate(nodes)}; SRC = {s["id"]: [s[k] for k in ("title","publisher","date","type","url","page")] for s in J("sources") if s["edges"]}
RES = ["Т. Кулибаев","Д. Кулибаева","Д. Назарбаева","Б. Утемуратов","Вяч. Ким","Вл. Ким","Турлов","Рахимбаев","Смагулов","Ибрагимовы","Абулгазины","Ракишев","Есенов","Сарсеновы","Ю. Цхай","Н. Каппаров","Е. Досаев","Масимов","Аблязов","Павлов","Сатыбалды"]
def clean(**k): return {a: b for a, b in k.items() if b not in (None, "", False)}
N = [clean(n=n["label"], t=n["type"], w=n["wealth_usd_m"], o=n["note"], x=P.get(n["label"], [0,0])[0] or 1, y=P.get(n["label"], [0,0])[1] or 1) for n in nodes]
E = [dict(a=ix[e["source_label"]], b=ix[e["target_label"]], l=e["layer"], st=e["status"], s=e["start"], c=e["last_confirmed"], f=e["fact"], r=e["reliability"], ob=e["observed_years"], ct=e["continuity"], pu=e["published"], q=e["source_ids"], p=e["publishers"], i=i,
     **clean(h=min((CEASED[n] for n in (e["source_label"],e["target_label"]) if n in CEASED), default=None), e=e["end"], k=e["start_basis"]=="event", d=e["event_date"], ed=e["end_date"], pa=e["role"]=="past", u=e["undated"], o=e["note"].rstrip("."), x=not e["used_in_model"])) for i, e in enumerate(edges)]
H = {"years": list(range(1991, 2027))}
for m in ("attested","possible","cumulative"): H[m] = [x["share1"] for x in M if x["mode"]==m and x["scenario"]=="econ"]
pc = {m: [c["mean"] for c in rob["percolation"][f"2026|{m}|econ"]["curve"]] for m in ("attested","possible","cumulative")}; pc["p"] = [k/20 for k in range(21)]
D = dict(total=61833, nodes=N, edges=E, src=SRC, hist=H, perc=pc, sens=rob["sensitivity"], dedupe=J("dedupe"), dec=J("temporal_decomposition"), tr=J("transfers"), inst=[r for r in J("institution_effects") if r["year"] in (2007,2018,2026)], hub=[r for r in J("hub_removal") if r["year"]==2026], nul=J("null_models")["links"], med=J("intermediaries")[:9], cont=J("continuity_by_gap"), ctest=J("continuity_tests"), dun=J("date_uncertainty"), turn=J("elite_turnover"), pgen=J("panel_generations"), gen=J("generations_summary"), left=J("former_members")[:12], res=[r for r in J("resources") if r["node"] in RES], cen=[x for x in J("temporal_centrality") if x["mode"]=="attested"][:10], cuts=J("min_cuts"), miss=[x for x in J("missing_links") if x["year"]==2026 and x["mode"]=="attested"], pubs=J("publisher_dropout")[:5], edu=J("education"), need=J("mobility_data_needs"), hyp=J("hypotheses_outside_graph"))
t = open(f"{R}/site/template.html").read().replace("__MODEL__", open(f"{R}/site/model.js").read()).replace("__DATA__", json.dumps(D, ensure_ascii=False, separators=(",",":")).replace("</","<\\/"))
open(f"{R}/site/index.html","w").write(t); json.dump(D, open(f"{R}/site/page_data.json","w"), ensure_ascii=False); print(len(t)//1024, "КБ")
