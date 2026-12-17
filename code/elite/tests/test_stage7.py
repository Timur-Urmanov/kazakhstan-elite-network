import csv, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import stage7 as S
from annual_panel import ANNUAL, FIRST, RAW, ROWS, short
from paths import DATA
L = lambda n: json.load(open(f"{DATA}/{n}.json"))
TOTALS = {2014:23310,2015:25519,2016:21652,2017:22355,2024:46630,2025:57500,2026:60840}   # суммы, опубликованные самим Forbes
def test_panel_is_complete_and_matches_published_totals():
    assert sorted(ANNUAL)==list(range(2013,2027))
    for y in ANNUAL:
        q = [r["usd_m"] for r in ROWS if r["year"]==y]; assert len(q)==(75 if y>=2024 else 50) and q==sorted(q,reverse=True), y
        if y in TOTALS: assert abs(sum(q)-TOTALS[y])<=.002*TOTALS[y], y
def test_names_do_not_collide_with_other_people():
    """Новое имя из панели не должно совпасть с узлом реестра, если тождество не проверено."""
    ok = {"Сатыбалды"}; nodes = {n["label"] for n in L("nodes")}; four = {n for y in (2013,2020,2021,2026) for n in ANNUAL[y]}
    assert not {short(p.rsplit(" ",1)[0]) for y in RAW for p in RAW[y].split(";")}-four-ok & nodes
# ---------- защита от временной утечки
def mk(**k): return dict(dict(id="X",source_label="A",target_label="B",layer="own",start=2010,start_basis="event",event_date="",undated=False,role="",end=None,last_confirmed=2026,published=[2020]),**k)
def test_timing_rules():
    t = S.timing
    assert t(mk(start=2012))=="до" and t(mk(start=2014))=="после" and t(mk(start=2013))=="неизвестно"
    assert t(mk(start=2013,event_date="2013-03"))=="до" and t(mk(start=2013,event_date="2013-11"))=="после"
    assert t(mk(start=2012,start_basis="first_evidence"))=="до" and t(mk(start=2020,start_basis="first_evidence"))=="неизвестно"
    assert t(mk(layer="kin",start=2025))=="до" and t(mk(start=2012,undated=True))=="неизвестно"
def test_predictors_use_nothing_after_the_ranking():
    """Удаление всех более поздних событий не меняет прогнозные признаки."""
    V = S.variants(); E0,T0 = S.EDG,S.TR
    try:
        S.EDG = [e for e in E0 if S.timing(e)!="после"]; S.TR = [t for t in T0 if S.transfer_timing(t["date"])!="после"]; W = S.variants()
        for v in V:
            if "утечка" not in v: assert W[v]==V[v], v
        assert any(W[v]!=V[v] for v in V if "утечка" in v)      # прежнее определение утечку содержит
    finally: S.EDG,S.TR = E0,T0
def test_future_edge_does_not_enter():
    e = mk(layer="office",source_label="Фельд",target_label="Минфин",start=2014); E0 = S.EDG
    try:
        S.EDG = E0+[e]; V = S.variants(); assert "Фельд" in V["как в v6: связи за все годы (утечка)"][S.DEFS[0]] and not any("Фельд" in V[v][S.DEFS[0]] for v in V if "утечка" not in v)
    finally: S.EDG = E0
def test_known_variant_uses_old_publications_only():
    K = {e["id"] for e in S.EDG if S.timing(e)=="до" and e["published"] and min(e["published"])<=2013}; assert K
    for x in L("tie_timing_2013"): assert x["found_later"]==(x["timing_2013"]=="до" and x["first_published"] is not None and x["first_published"]>2013)
def test_v6_row_reproduced():
    q = [x for x in L("political_timing") if "утечка" in x["variant"]]; o = L("political_sensitivity"); assert [(x["linked_2013"],x["linked_stayed"],x["p_two_sided"]) for x in q]==[(x["linked_2013"],x["linked_stayed"],x["p_two_sided"]) for x in o]
def test_corrected_result():
    q = [x for x in L("political_timing") if x["variant"]=="существовали до рейтинга 2013 года"]; assert [(x["linked_stayed"],x["linked_2013"]) for x in q]==[(2,4),(3,5),(5,7),(9,18),(10,19)] and min(x["p_two_sided"] for x in q)>.2
    assert all(x["p_holm_all_variants"]>=x["p_holm"]-1e-9>=x["p_two_sided"]-2e-4 for x in L("political_timing")) and all(b["p_min"]>.1 for b in L("political_bounds"))
def test_first_listing_is_earliest_found():
    for x in L("newcomer_features"): assert x["first_listed"]==FIRST[x["name"]]==min(y for y in ANNUAL if x["name"] in ANNUAL[y])
    n = {x["name"]:x for x in L("newcomer_features")}; assert (n["Абулгазины"]["first_listed"],n["Абулгазины"]["first_listed_in_four_lists"])==(2014,2020)
# ---------- панель и удержание
def test_presence_gaps():
    P = {x["name"]:x for x in L("presence") if x["unit"]=="строка"}; assert P["Д. Назарбаева"]["gaps"]==["2014–2021"] and P["Н. Алиев"]["re_entries"]==1
    for x in P.values():
        a = sum(int(s[-4:])-int(s[:4])+1 for s in x["spells"]); assert a==x["years_listed"]
def test_transition_rows_sum_to_one():
    from collections import defaultdict
    s = defaultdict(float)
    for x in L("transitions"):
        if x["share"] is not None: s[x["unit"],x["period"],x["from_state"]]+=x["share"]
    assert all(abs(v-1)<.001 for v in s.values())
    assert not any(x["to_state"]=="51–75" and x["count"] for x in L("transitions") if x["unit"]=="строка" and x["period"]!="2014–2026" and x["period"][:4] in ("2014",))
def test_kaplan_meier_against_hand_count():
    c = L("survival")["curves"][0]["curve"]; alive = [set(list(ANNUAL[2013]))]
    cur = {S.can(n) for n in ANNUAL[2013]}
    for y in range(2014,2027): cur = {n for n in cur if n in {S.can(m) for m in list(ANNUAL[y])[:50]}}; assert round(len(cur)/50,4)==c[y-2013]["survival"]
def test_leavers_reasons_have_sources():
    for x in L("former_participants"):
        assert x["name"] not in ANNUAL[2026] and (x["reason"].startswith(("неизвестно","ниже порога")) or x["reason_source"]) and (x["reason_status"].startswith("названа") or x["reason"].startswith(("неизвестно","ниже порога")))
def test_no_mobility_probability():
    q = {x["parameter"]:x["status"] for x in L("identifiability")}; assert q["Вероятность попасть в список для жителя, выпускника или предпринимателя"]=="не идентифицируется"
def test_education_kinds_kept_apart():
    k = {x["kind"] for x in L("education_registry")}; assert len(k)>=6 and all("доказан" in x["note"] for x in L("education_registry") if x["kind"].startswith("2."))
