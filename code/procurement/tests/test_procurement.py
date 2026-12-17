import csv, hashlib, json, pathlib, re, sys
from decimal import Decimal
R = pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R/"code/procurement"))
import api_probe, build as pb, report as pr
D = R/"data/procurement"; L = lambda n: json.loads((D/f"{n}.json").read_text(encoding="utf-8")); A, Y = pb.load()
EXPECT = {2022: (2, "43512472818.21"), 2023: (4, "141006405000.00"), 2024: (5, "58226725340.12"), 2025: (51, "743506987043.78"), 2026: (75, "346755431389.00")}
def test_unnamed_matches_to_the_tiyn():
    U = L("unidentified_contracts"); assert {r["year"]: (r["contracts"], r["sum_kzt"]) for r in U["by_year"]} == EXPECT
    assert U["total"] == dict(contracts=137, sum_kzt="1333008021591.11") and U["difference"] == dict(contracts=0, sum_kzt="0.00")
    assert sum(Decimal(v[1]) for v in EXPECT.values()) == Decimal("1333008021591.11")
def test_nothing_is_presented_as_identified():
    U = L("unidentified_contracts"); assert all(r["identified"] == 0 for r in U["by_year"])
    assert all(c["supplier"] is None and c["sum_kzt"] is None and "не подтверждена" in c["status"] for c in U["candidates"])
def test_every_file_has_100_ranked_rows():
    for q in [A, *Y.values()]: assert [r["rank"] for r in q] == list(range(1, 101)); s = [r["sum_kzt"] for r in q]; assert s == sorted(s, reverse=True)
def test_identifiers():
    I = L("identifier_checks"); assert I["id_with_several_bins"] == [] and I["zero_id_rows"] == 6 and [x["data_id"] for x in I["id_without_bin"]] == [968481]
def test_hashes_of_published_files():
    M = L("raw_manifest"); assert len(M) == 13
    for r in M:
        assert re.fullmatch("[0-9a-f]{64}", r["original_sha256"])
        if r["published"]:
            assert hashlib.sha256((D/"raw"/r["published"]).read_bytes()).hexdigest() == r["published_sha256"]; assert (r["original_sha256"] == r["published_sha256"]) == (r["rows_masked"] == 0)
def test_no_personal_ids():
    for p in D.rglob("*"):
        if p.is_file(): assert not re.findall(r"(?<![\d.])\d{4}[0-3]\d{7}(?![\d.])", re.sub(r"[0-9a-f]{64}", "", p.read_text(encoding="utf-8"))), p.name
def test_panel():
    P = list(csv.DictReader(open(D/"procurement_annual_panel.csv", encoding="utf-8-sig"))); assert len(P) == 1100
    for y in range(2016, 2027): assert sum(Decimal(r["sum_kzt"]) for r in P if r["year"] == str(y)) == Decimal(next(t for t in L("year_totals") if t["year"] == y)["sum_kzt"])
def test_tables_and_texts_match_code(tmp_path, monkeypatch):
    old = {n: L(n) for n in ("unidentified_contracts", "consistency_checks", "year_totals", "identifier_checks", "customers_without_supplier_card")}
    monkeypatch.setattr(pb, "D", tmp_path); T = pb.main(); assert json.loads(json.dumps(T)) == old
    assert (pr.O/"PROCUREMENT_DATA_AUDIT.md").read_text(encoding="utf-8") == pr.audit() and (pr.O/"EOTINISH_REQUEST.md").read_text(encoding="utf-8") == pr.request()
def test_supplier_state_distinguishes_cases():
    f = api_probe.supplier_state; assert len({f({}), f({"supplier_id": None}), f({"supplier_id": 0}), f({"supplier_id": 5}), f({"supplier_id": 5, "supplier_biin": "1"})}) == 5
    assert api_probe.safe({"supplier_id": 1, "supplier_biin": "0"*12})["supplier_biin"] == "ИИН скрыт"
