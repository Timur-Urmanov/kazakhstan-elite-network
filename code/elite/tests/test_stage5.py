from test_stage4 import *
def test_v5_graph_kept_except_listed_deals():
    """Версия 6 отличается от версии 5 только связями из журнала изменений; метрики до 2020 года те же."""
    c = {x["id"]:x["change"] for x in L("changes_v5_v6")}; assert c=={"E099":"изменена","E476":"добавлена","E477":"добавлена","E478":"добавлена"}
    old = {e["id"]:e for e in json.load(open(f"{HISTORY}/v5/edges.json"))}; new = {e["id"]:e for e in L("edges")}; assert set(new)-set(old)=={"E476","E477","E478"} and not set(old)-set(new)
    for i in old:
        if i!="E099": assert new[i]==old[i], i
    f = lambda q:[x for x in q if x["year"]<2020 and x["mode"] in ("events","documented","interpolated")]; assert f(L("metrics_by_year"))==f(json.load(open(f"{HISTORY}/v5/metrics_by_year.json")))
def test_confirmed_deals():
    t = {(x["asset"],x["buyer"]):x["date"] for x in L("transfers")}; assert t[("Bank Kassa Nova","Турлов")]=="2020-12-28" and t[("Unit Telecom","Турлов")]=="2026-08-03"
    assert not any("Транстелеком" in x["claim"] for x in L("hypotheses_outside_graph"))
    q = next(x for x in L("renewal") if x["depth"]==50 and x["names"]==["Турлов"]); assert "при крупном капитале" in q["status"] and q["capital_share"]==.0908
def test_group_definitions():
    d = {x["definition"]:x["capital_kept"] for x in L("group_definitions") if (x["start"],x["end"])==(2013,2026)}
    assert d["вручную, как в v4"]==.7584 and d["каждый участник сам по себе"]==.7339==min(d.values()) and max(d.values())==d["накопленное совладение"]==.9119
    o = ["родство","родство и совладение: документ","родство и совладение: интерполяция","родство и совладение: верхняя граница","накопленное совладение"]; assert [d[k] for k in o]==sorted(d[k] for k in o)
def test_contested_range_contains_base():
    c = L("group_contested"); assert c["lowest"]<=c["base"]<=c["highest"] and c["combinations"]==2**len(c["options"])
def test_renewal_sums_to_one():
    for k in (50,75):
        q = [x for x in L("renewal") if x["depth"]==k]; assert abs(sum(x["capital_share"] for x in q)-1)<.001 and sum(x["people"] for x in q)==k
def test_independence_bounds():
    b = L("independence_bounds"); v = [x["usd_m"] for x in b]; assert v==sorted(v) and (b[0]["people"],b[0]["usd_m"])==(1,865) and (b[1]["people"],b[1]["usd_m"])==(32,8294) and b[2]["usd_m"]==13494
def test_features_are_independent_columns():
    F = L("newcomer_features"); assert len(F)==49 and not any("category" in x for x in F)
    t = next(x for x in F if x["name"]=="Турлов"); assert t["tie_before"]=="да" and t["capital_before_tie"] and t["business_origin"]=="другая страна" and t["tie_at_capital_formation"]=="не найдена"
def test_later_deals_do_not_explain_capital():
    """Сделки этапа «интеграция» не раньше последнего события этапа «капитал до входа»."""
    for p,y in (("Турлов","2020"),("Томский","2024")):
        for x in L("cases"):
            if x["person"]==p and x["phase"]=="интеграция" and x["date"][0]=="2": assert x["date"][:4]>=y
def test_school_joint_needs_overlap():
    for x in L("school_pairs"):
        for a in x["joint_ownership"]+x["joint_ownership_interpolated"]:
            r = next(q for q in L("ownership_relations") if q["asset"]==a and {q["a"],q["b"]}=={x["a"],x["b"]}); assert r["relation"].startswith("simultaneous")
    q = next(x for x in L("school_summary") if x["institution"]=="РФМШ" and x["cohort"]=="одна параллель"); assert (q["any_joint"],q["independent_communities"],q["any_joint_without_largest_community"])==(4,2,1)
    assert next(x for x in L("school_pairs") if x["institution"]=="КазГУ" and {x["a"],x["b"]}=={"Д. Назарбаева","Сарсеновы"})["successive_ownership"]==["Нурбанк"]
def test_careers_are_sequences():
    for k in L("careers"):
        ys = [e["start"] for e in k["episodes"]]; assert ys==sorted(ys)
        assert len(k["steps"])<len(k["episodes"])            # не декартово произведение
        for s in k["steps"]: assert s["from_sector"]!=s["to_sector"]
def test_claims():
    C_ = L("claims"); assert len(C_)==23 and len({x["source_id"] for x in C_})==23
    for x in C_: assert x["quote"] and len(x["quote"].split())<15 and x["url"].startswith("http") and x["accessed"] and x["refuted_by"] and x["level"]
def test_capital_levels():
    assert sum(x["level"]!="нет сведений" for x in L("initial_capital"))==10 and not any(x["level"]=="документ" for x in L("initial_capital"))
def test_political_fisher():
    assert abs(fisher(3,1,1,3)-0.4857142857)<1e-9 and fisher(5,5,5,5)==1
def test_admin_snapshots():
    s = {x["snapshot"]:(x["posts"],x["seen_earlier"]) for x in L("admin_renewal")["snapshots"]}; assert list(s.values())==[(17,1),(23,9),(20,7)]
