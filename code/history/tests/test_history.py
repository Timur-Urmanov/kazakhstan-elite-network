import json, pathlib, re, sys
import pytest
R = pathlib.Path(__file__).resolve().parents[3]
for k in ("build", "report", "data"): sys.modules.pop(k, None)
sys.path.insert(0, str(R/"code/history"))
import build, report
from data import *
for k in ("build", "report", "data"): sys.modules.pop(k, None)
L = lambda n: json.loads((R/f"data/history/{n}.json").read_text(encoding="utf-8"))
def test_tables_match_code(tmp_path, monkeypatch):
    monkeypatch.setattr(build, "D", tmp_path); build.main(); q = sorted((R/"data/history").glob("*.json")); assert [p.name for p in q] == sorted(p.name for p in tmp_path.glob("*.json"))
    for p in q: assert json.loads(p.read_text(encoding="utf-8")) == json.loads((tmp_path/p.name).read_text(encoding="utf-8")), p.name
def test_reports_match_code():
    for p, f in report.FILES.items(): assert p.read_text(encoding="utf-8") == f(), p.name
def test_every_claim_has_source_and_asset():
    for c in L("historical_claims"): assert c["asset"] in ASSETS and c["source"] in SRC and SRC[c["source"]][5].startswith("http")
def test_every_asset_and_source_used():
    Q = L("historical_claims"); assert {c["asset"] for c in Q} == set(ASSETS); assert set(SRC)-{c["source"] for c in Q} <= {"IMF96"}
def test_no_time_leak():
    """Событие не может быть позже публикации, а период — позже последнего документа об объекте."""
    yr = lambda s: int(re.search(r"\d{4}", s).group()) if re.search(r"\d{4}", s) else None
    for c in L("historical_claims"):
        if c["event_date"] and yr(c["published"]): assert int(c["event_date"][:4]) <= yr(c["published"]), c["id"]
    for r in L("historical_asset_registry"):
        last = max([yr(SRC[s][2]) or 0 for s in r["sources"]]+[2012 if r["later_owner_in_ranking"] else 0])
        for p in r["periods"]: assert p["start"] < p["last_confirmed"] <= last+1, r["id"]
def test_management_is_not_ownership():
    for c in L("historical_claims"):
        if c["mechanism"] in (MAN, CON): assert c["stake_pct"] is None and c["price_usd_m"] is None, c["id"]
def test_periods_do_not_overlap():
    for r in L("historical_asset_registry"):
        for a, b in zip(r["periods"], r["periods"][1:]): assert a["last_confirmed"] <= b["start"], r["id"]
def test_dependent_sources_not_counted_twice():
    assert not build.independent("LUND", "USGS97") and not build.independent("SHN01", "PKZ04") and build.independent("CCG99", "PKZ04")
def test_unknown_stays_unknown():
    s = L("summary"); assert sum(s["first_holder_kind"].values()) == s["first_holder_assets"] == sum(s["first_holder_later_in_ranking"].values()) and s["first_holder_later_in_ranking"]["не установлено"] > 0
def test_conflicts_kept():
    X = {(x["asset"], x["field"]) for x in L("conflicts")}; assert {("mmg", "доля"), ("kazchrome", "цена"), ("shnos", "покупатель"), ("uzen", "состоялась ли продажа")} <= X
def test_first_holder_kinds_complete(): assert set(FIRST) <= set(ASSETS) and set(LATER) <= set(ASSETS)
