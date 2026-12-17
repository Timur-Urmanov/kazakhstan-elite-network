from test_stage4 import *
def test_v4_metrics_unchanged():
    for n in ("edges","nodes","metrics_by_year","temporal_decomposition","null_models","person_removal","missing_links"):
        assert L(n)==json.load(open(f"{R}/versions/v4/{n}.json")), n
def test_group_definitions():
    d = {x["definition"]:x["capital_kept"] for x in L("group_definitions") if (x["start"],x["end"])==(2013,2026)}
    assert d["вручную, как в v4"]==.7584 and d["каждый участник сам по себе"]==.7339==min(d.values()) and max(d.values())==d["накопленное совладение"]==.9119
    o = ["родство","родство и совладение: документ","родство и совладение: интерполяция","родство и совладение: верхняя граница","накопленное совладение"]; assert [d[k] for k in o]==sorted(d[k] for k in o)
def test_contested_range_contains_base():
    c = L("group_contested"); assert c["lowest"]<=c["base"]<=c["highest"] and c["combinations"]==2**len(c["options"])
def test_renewal_sums_to_one():
    for k in (50,75):
        q = [x for x in L("renewal") if x["depth"]==k]; assert abs(sum(x["capital_share"] for x in q)-1)<.001 and sum(x["people"] for x in q)==k
def test_features_are_independent_columns():
    F = L("newcomer_features"); assert len(F)==49 and not any("category" in x for x in F)
    t = next(x for x in F if x["name"]=="Турлов"); assert t["tie_before"]=="время неизвестно" and t["business_origin"]=="другая страна" and t["tie_at_capital_formation"]=="не найдена"
def test_later_deals_do_not_explain_capital():
    """Сделки этапа «интеграция» не раньше последнего события этапа «капитал до входа»."""
    for p,y in (("Турлов","2021"),("Томский","2024")):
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
    C_ = L("claims"); assert len(C_)==22 and len({x["source_id"] for x in C_})==22
    for x in C_: assert x["quote"] and len(x["quote"].split())<15 and x["url"].startswith("http") and x["accessed"] and x["refuted_by"] and x["level"]
def test_capital_levels():
    assert sum(x["level"]!="нет сведений" for x in L("initial_capital"))==10 and not any(x["level"]=="документ" for x in L("initial_capital"))
def test_political_fisher():
    assert abs(fisher(3,1,1,3)-0.4857142857)<1e-9 and fisher(5,5,5,5)==1
def test_admin_snapshots():
    s = {x["snapshot"]:(x["posts"],x["seen_earlier"]) for x in L("admin_renewal")["snapshots"]}; assert list(s.values())==[(17,1),(23,9),(20,7)]
