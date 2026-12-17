import json, pathlib, sys
import pytest
R = pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R/"code/beyond"))
import build, report
from sources import *
L = lambda n: json.loads((R/f"data/beyond/{n}.json").read_text(encoding="utf-8"))
OUT_ = {"companies75_summary", "control_group", "control_summary"}
ALL = [p.stem for p in sorted((R/"data/beyond").glob("*.json"))]

def test_tables_match_code(tmp_path, monkeypatch):
    monkeypatch.setattr(build, "D", tmp_path); build.main()
    assert {p.stem for p in tmp_path.glob("*.json")} == set(ALL)-OUT_
    for n in sorted(set(ALL)-OUT_): assert json.loads((tmp_path/f"{n}.json").read_text(encoding="utf-8")) == L(n), n
def test_report_matches_code(): assert (R/"reports/v8/BEYOND_FORBES.md").read_text(encoding="utf-8") == report.text()
def test_sources_defined_and_present():
    ids = {s["id"] for s in L("sources")}
    for n in ("owners", "missed_by_ranking", "top_taxpayers", "queue"):
        for r in L(n): assert r["source_ids"] and set(r["source_ids"]) <= ids
def test_matches_point_to_real_rows():
    for n, (row, why) in MATCH.items(): assert row is None or row in build.Y, n
def test_unproven_matches_are_not_counted():
    for r in L("owners"):
        if r["unsure"]: assert not r["ever_in_list"] and not r["in_list_that_year"]
def test_year_membership_implies_ever():
    assert all(r["ever_in_list"] for r in L("owners") if r["in_list_that_year"])
def test_person_counted_once_per_frame():
    k = [(r["frame"], r["person"]) for r in L("owners")]; assert len(k) == len(set(k))
def test_capture_totals():
    c = {r["frame"]: r for r in L("capture")}
    assert c["регулятор, всего"]["people"] == c["крупные участники банков"]["people"]+c["только страховые компании"]["people"]
    for r in c.values(): assert r["ci_ever"][0] <= r["share_ever"] <= r["ci_ever"][1] and r["share_ever"] <= r["share_ever_max"]
def test_top50_complete():
    T = L("top_taxpayers"); assert [r["rank"] for r in T] == list(range(1, 51)); x = [r["tax_kzt_bn"] for r in T]; assert x == sorted(x, reverse=True)
    assert abs(sum(v["share"] for v in L("top_taxpayers_summary")["by_owner"].values())-1) < .001
def test_private_owners_named_and_unknown_kept():
    for r in L("top_taxpayers"): assert bool(r["owners"]) == (r["owner_kind"] == P_)
    assert next(r for r in L("top_taxpayers") if r["company"] == "Сенимди Курылыс")["owner_kind"] == "не установлен"
def test_queue_owner_not_invented(): assert all(r["owner"] == "не установлен" for r in L("queue"))
def test_no_wealth_assigned():
    for n in ("owners", "missed_by_ranking"): assert not any("usd" in k or "kzt" in k for r in L(n) for k in r)
def test_suppliers_complete_and_sorted():
    S = L("suppliers_top100"); assert [r["rank"] for r in S] == list(range(1, 101)); x = [r["sum_kzt_bn"] for r in S]; assert x == sorted(x, reverse=True)
    assert [r["rank"] for r in S if not r["bin"]] == [1, 82]
    ids = {s["id"] for s in L("sources")}; assert all(set(r["source_ids"]) <= ids for r in S)
def test_unnamed_supplier_stays_unnamed():
    u = L("suppliers_top100")[0]; assert u["supplier"] is None and u["bin"] is None and not u["owners"] and not u["group"] and u["owner_kind"] == "не установлен"
def test_private_groups_add_up():
    S, G, z = L("suppliers_top100"), L("suppliers_groups"), L("suppliers_summary")
    assert abs(sum(g["sum_kzt_bn"] for g in G)-sum(r["sum_kzt_bn"] for r in S if r["owner_kind"] == P_)) < 1
    assert sum(z[k][0] for k in ("groups_listed", "groups_not_listed", "groups_unknown")) == len(G)
    assert G[0]["group"] == "BI Group" and len(G[0]["suppliers"]) == 3
def test_namesake_pak_not_matched():
    assert next(r for r in L("suppliers_top100") if r["rank"] == 10)["forbes_row"] is None
def test_periods_consistent_and_no_personal_ids():
    P = L("suppliers_periods"); assert len(P) == 6
    assert all(r["contracts_rest"] >= 0 and r["sum_rest_bn"] >= 0 for r in P)
    # в БИН пятая цифра 4, 5 или 6; в ИИН это день рождения, то есть 0-3
    assert all(r["bin"][4] in "456" for n in ("suppliers_periods", "suppliers_top100") for r in L(n) if r["bin"])
def test_unnamed_row_fully_decomposed_by_year():
    U = [r for r in L("suppliers_unnamed_by_year") if r["unnamed_contracts"]]; u = L("suppliers_top100")[0]
    assert [r["year"] for r in U] == [2022, 2023, 2024, 2025, 2026]
    assert sum(r["unnamed_contracts"] for r in U) == u["contracts"] and abs(sum(r["unnamed_kzt_bn"] for r in U)-u["sum_kzt_bn"]) < .005
def test_yearly_input_complete_without_personal_ids():
    import csv
    Q = list(csv.DictReader(open(R/"code/beyond/input/top_suppliers_by_year.csv", encoding="utf-8")))
    assert len(Q) == 1100 and all(r["bin"][4] in "456" for r in Q if r["bin"]) and sum("ИИН скрыты" in r["supplier"] for r in Q) == 2
def test_missing_year_is_not_zero(): assert all(r["sum_kzt_bn"] is None or r["sum_kzt_bn"] > 0 for r in L("suppliers_groups_by_year"))
def test_companies75_is_aggregate_only():
    F = L("companies75_summary"); assert F["companies"] == 75 and sum(r["companies"] for r in F["companies_by_rank"]) == 75-F["owner_unknown"]
    assert sum(r["companies"] for r in F["groups_by_revenue"]) == F["owner_groups"] == sum(map(sum, F["over_under_100bn"]))
    assert not (R/"data/beyond/companies75.json").exists() and "private/" in (R/".gitignore").read_text()
    if (R/"private/companies75_2026.csv").exists():
        import companies75; assert json.loads(json.dumps(companies75.main())) == F

def test_control_matches_code():
    import control; Q = control.rows(); S = control.summary(Q)
    assert L("control_group") == Q and L("control_summary") == json.loads(json.dumps(S)); assert (R/"reports/v8/CONTROL_GROUP.md").read_text(encoding="utf-8") == control.text(Q, S)
def test_control_pairs_and_sources():
    Q = L("control_group"); assert len(Q) == 20 and all({r["side"] for r in Q if r["pair"] == p} == {"рейтинг", "контроль"} for p in range(1, 11))
    for r in Q:
        yes = [k for k in ("state_asset", "office", "kin", "state_orders", "bio") if r[k] == "да"]; assert len(r["facts"]) == len(yes) and bool(r["sources"]) == bool(yes)
        assert all(r[k] in ("да", "нет сведений") for k in ("state_asset", "office", "kin", "state_orders", "bio")) and not any("rank" in k or "revenue" in k for k in r)
def test_control_pairs_follow_rule():
    if not (R/"private/companies75_2026.csv").exists(): pytest.skip("закрытый список")
    import control, control_design
    assert {(x[2], y[2]) for x, y, _ in control_design.pairs()} == {tuple(next(r["key"] for r in control.rows() if r["pair"] == p and r["side"] == s) for s in ("рейтинг", "контроль")) for p in range(1, 11)}
