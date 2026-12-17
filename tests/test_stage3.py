from test_stage2 import *
from stage3 import *
X = {e["id"]:e for e in L("edges")}
def test_e047_e058_e059():
    a,b,c = X["E047"],X["E058"],X["E059"]
    assert a["origin_date"] is None and a["termination_date"]=="2018-10-01" and a["origin_not_later"]=="2015"
    for x in (b,c): assert x["origin_date"]=="2007" and x["termination_date"]=="2010-05-14" and x["observed_years"]==[2007,2010]
def test_origin_never_after_observation():
    for e,x in zip(EDGES,L("edges")):
        assert not e["event_date"] or int(e["event_date"][:4])==e["start"], x["id"]
        assert not e["end_date"] or int(e["end_date"][:4])==e["end"], x["id"]
        if x["origin_date"] and x["termination_date"]: assert x["origin_date"][:4]<=x["termination_date"][:4]
def test_observation_not_after_publication():
    for e,x in zip(EDGES,L("edges")):
        P = [pubyear(s) for s in e["sources"]]
        if None not in P and e["layer"] not in PERMANENT and not e["derived"]: assert e["last_confirmed"]<=max(P), x["id"]
def test_attested_is_not_interpolated():
    for i in USABLE:
        e = EDGES[i]
        if e["layer"] not in PERMANENT:
            for y in YEARS: assert active(e,y,"attested") == (y in e["observed"] and e["role"]!="past")
def test_past_roles_have_no_year():
    q = [e for e in EDGES if e["role"]=="past"]; assert q and not any(active(e,y,m) for e in q for y in YEARS for m in ("attested","confirmed","window"))
def test_derived_are_marked_and_outside_control():
    assert all(x["status"]=="модель: совпадение" for x in X.values() if x["derived"]); assert not any(EDGES[i]["derived"] for i in USABLE if EDGES[i]["layer"] in SCEN["econ"][1])
def test_chao_removed(): assert "chao_hidden_lower_bound" not in L("evidence_dating")
def test_panel():
    assert [len(PANEL[y]) for y in (2013,2020,2021,2026)]==[50,50,50,75]
    v = {n:PANEL[2026][n][0] for n in PANEL[2026]}; assert all(v[n]==W[n] for n in v)
    t = next(x for x in L("elite_turnover") if (x["start"],x["end"])==(2013,2026)); assert (t["stayed_any"],t["left"],t["top10_stayed_top10"])==(26,24,6)
def test_birth_consistent_with_every_list():
    for n,b in BIRTH.items():
        for y in PANEL:
            a = PANEL[y].get(n,(0,None))[1]
            if a: assert 0<=y-a-b<=1 or abs(y-a-b)<=1, n
def test_generations_cover_everyone():
    for g in ("возраст 25 лет","первая датированная роль"):
        s = [x for x in L("generations_summary") if x["grouping"]==g]; assert sum(x["people"] for x in s)==93 and abs(sum(x["capital_share"] for x in s)-1)<.01
def test_unknown_wealth_stays_empty():
    for r in L("resources"): assert (r["econ_usd_m_2026"] is None)==(not r["in_2026"])
    assert L("resource_overlap")["all_four"]==[] and L("resource_overlap")["three"]==["Б. Утемуратов","Д. Кулибаева","Д. Назарбаева","Рахимбаев","Т. Кулибаев"]
def test_min_cuts_really_cut():
    G = graph(select(2026,"cumulative",SCEN["econ"][1])); c = [x for x in L("min_cuts") if x["mode"]=="cumulative"]; assert len(c)==66
    assert sum(x["size"]==1 for x in c)==10 and sum(x["size"]==2 for x in c)==35 and {n for x in c if x["size"]==1 for n in x["cut"]}=={"АТФ Банк"}
    for x in c:
        if x["size"]: H = G.copy(); H.remove_nodes_from(x["cut"]); assert not nx.has_path(H,x["a"],x["b"])
def test_single_person_removal_claim():
    q = next(x for x in L("person_removal") if x["year"]==2026 and x["mode"]=="cumulative"); assert q["single"][0]["loss_of_others"]<.01
def test_missing_scenarios():
    for x in L("missing_links"): assert x["base"]-1e-9<=x["lo"]<=x["mean"]+1e-9 and x["mean"]<=x["if_all_true"]+1e-9
    f = lambda s:next(round(100*x["mean"]) for x in L("missing_links") if x["year"]==2026 and x["mode"]=="attested" and x["scenario"]==s and x["added"]==20); assert (f("деловое сообщество"),f("отрасль"))==(42,25)
def test_same_degree_models_show_no_excess():
    q = [v["same_degrees"] for v in L("null_models")["links"].values()]; assert len(q)==16 and sum(v["informative"] for v in q)==15 and all(v["p_holm"]>.05 for v in q)
def test_versions_kept():
    for v in ("v1","v2"): assert os.path.exists(f"{R}/versions/{v}/edges.json")
    old = {e["id"]:e for e in json.load(open(f"{R}/versions/v2/edges.json"))}; assert all(X[i]["target_label"]==old[i]["target_label"] and X[i]["source_label"]==old[i]["source_label"] for i in old)
