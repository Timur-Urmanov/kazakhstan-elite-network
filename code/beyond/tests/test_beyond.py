import json, pathlib, sys
import pytest
R = pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R/"code/beyond"))
import build, report
from sources import *
L = lambda n: json.loads((R/f"data/beyond/{n}.json").read_text(encoding="utf-8"))
ALL = [p.stem for p in sorted((R/"data/beyond").glob("*.json"))]

def test_tables_match_code(tmp_path, monkeypatch):
    monkeypatch.setattr(build, "D", tmp_path); build.main()
    assert {p.stem for p in tmp_path.glob("*.json")} == set(ALL)
    for n in ALL: assert json.loads((tmp_path/f"{n}.json").read_text(encoding="utf-8")) == L(n), n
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
def test_procurement_unnamed_supplier_stays_unnamed():
    Q = L("procurement"); u = Q[0]; assert u["supplier"] == "Не указано" and u["owner"] is None and u["owner_kind"] == "не установлен" and not u["ownership_checked"]
    x = [r["sum_kzt_bn"] for r in Q]; assert x == sorted(x, reverse=True)
    assert round(sum(r["sum_kzt_bn"] for r in Q if r["owner"] == "Рахимбаев А."), 2) == 1185.53
