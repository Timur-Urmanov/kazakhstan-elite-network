from test_stage3 import *
from stage5 import *
def test_ids_survive_v3():
    old = {e["id"]:e for e in json.load(open(f"{HISTORY}/v3/edges.json")) if not e["derived"]}; assert all((X[i]["source_label"],X[i]["target_label"])==(old[i]["source_label"],old[i]["target_label"]) for i in old) and len(X)==len(EDGES)
def test_changelog_replays():
    """Журнал изменений v3 → v4 полон."""
    c = json.load(open(f"{HISTORY}/v4/changes_v3_v4.json")); old = {e["id"] for e in json.load(open(f"{HISTORY}/v3/edges.json"))}; s = lambda k:{x["id"] for x in c if x["change"]==k}
    assert old-s("снята")<=set(X) and {i for i in X if int(i[1:])<476}-old==s("добавлена") and s("изменена")<=old
def test_no_study_in_1991_by_default():
    for x in X.values():
        if x["nature"]=="исторический факт" and x["layer"] in STUDY_LAYERS:
            assert x["observed_years"]==[] and x["origin_date"] is None
            n = x["source_label"]
            if n in BIRTH and x["grad_hi"]: assert x["grad_hi"]-BIRTH[n]>=15, x["id"]
    assert X["E356"]["source_label"]=="Ракишев" and not (X["E356"]["grad_lo"] and X["E356"]["grad_lo"]<1995)
def test_facts_and_coincidences_never_look_documented():
    for e in EDGES:
        if e["nature"] in ("исторический факт","совпадение"): assert not any(active(e,y,m) for y in YEARS for m in ("events","documented","interpolated","window")), e["id"]
def test_modes_nested():
    order = ["events","documented","interpolated","possible"]   # window намеренно продлевает разовые сделки
    for i in USABLE:
        for y in YEARS:
            v = [active(EDGES[i],y,m) for m in order]; assert v==sorted(v), (EDGES[i]["id"],y,v)
def test_marriage_e001():
    assert X["E001"]["observed_years"][0]==2011 and X["E001"]["origin_date"] is None and not active(EDGES[0],2005,"documented") and not active(EDGES[0],2005,"possible")
def test_static_and_temporal_agree_on_death():
    """После смерти человека его связи нет ни в срезе, ни в пути; в накопленном графе факт остаётся."""
    for n,d in PERSON_DEATH.items():
        k = [e for e in E_ if n in (e["source"],e["target"])]
        for e in k:
            for m in ("events","documented","interpolated","window","possible"): assert not any(active(e,y,m) for y in range(d+1,2027))
            assert active(e,2026,"cumulative")
def test_slices_equal_runs():
    for m in ("documented","possible"):
        for y in (1999,2013,2026): assert set(select(y,m,SCEN["econ"][1]))=={i for i in LID(SCEN["econ"][1],m) if any(a<=y<=b for a,b in spans(i,m))}
def test_newcomers():
    N = newcomers(); old = {SUCCESSOR.get(n,n) for n in PANEL[2013]}; assert len(N)==49 and len(N)+len(old&set(PANEL[2026]))==75 and {x["category"] for x in N}<=set(CAT)
    assert sum(x["in_top50_2026"] for x in N)==27 and all(s in SRC for x in N for s in x["source_ids"])
def test_groups():
    g = next(x for x in L("group_turnover") if (x["start"],x["end"])==(2013,2026)); assert (g["groups_start"],g["stayed"])==(36,18)
def test_origins_do_not_invent():
    for x in L("capital_origins"):
        assert x["channel"]!="не установлено" or (x["first_major_asset"]=="не найдено" and x["source_ids"]==[])
        if x["first_major_asset_year"]: assert str(x["first_major_asset_year"]) in x["first_major_asset"]
        if x["first_state_post"]: assert any(e["source"]==x["name"] and e["layer"]=="office" for e in E_)
        assert all(s in SRC for s in x["source_ids"])
def test_ownership_evidence_levels():
    for x in L("ownership_relations"):
        if x["relation"]=="simultaneous_direct":
            f = lambda n:{y for e in E_ if e["source"]==n and e["target"]==x["asset"] and e["layer"]=="own" for y in e["observed"]}; assert f(x["a"])&f(x["b"])
def test_officials():
    O = L("officials"); assert all(x["source_ids"] and all(s in SRC for s in x["source_ids"]) and (not x["end"] or not x["start"] or x["start"][:4]<=x["end"][:4]) for x in O)
    pm = sorted((x["start"],x["end"] or "9999") for x in O if x["office"].startswith("Премьер-министр")); assert pm
def test_family_corrections():
    n = L("null_models"); v = [x for k in n["links"].values() for x in k.values() if isinstance(x,dict)]+list(n["interval_order"].values())+[x for x in n["institutions"] if x["testable"]]+n["strata"]; assert len(v)==n["tests_total"]
    for x in v: assert x["p_two_sided"]<=x["q_bh"]+2e-5<=x["p_holm"]+4e-5
    assert not any(x["p_holm"]<.05 for x in n["institutions"] if x["testable"])
def test_no_mobility_rate(): assert L("education")["rate"] is None and "rfmsh_rate" not in str(L("education"))
def test_dictionary_covers_data():
    d = {(x["table"],x["field"]) for x in L("data_dictionary")}; assert all(("edges",k) in d for k in L("edges")[0]) and all(x["meaning"] for x in L("data_dictionary"))
def test_pdf_links_have_pages():
    for s in L("sources"):
        if s["page"] and "стр" in s["page"] and s["url"].lower().endswith(".pdf"): assert "#page=" in s["page_url"], s["id"]
