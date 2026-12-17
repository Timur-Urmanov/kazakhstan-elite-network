import json,math,os,sys,subprocess
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","src"))
from paths import DATA,DOCS,HERE,MAIN,REPORTS,ROOT
import facts as X, build as B
from sources import SRC
L=lambda n:json.load(open(f"{DATA}/{n}.json"))
def test_sources_resolve_and_quotes_short():
    used=" ".join([x[4] for x in X.TIMELINE]+[x[5] for x in X.OWNERSHIP]+[x[12] for x in X.ACQ]+[x[7] for x in X.EDGES]+[x[7] for x in X.FIN.values()]+[x[3] for x in X.RELATED]+[x[3] for x in X.STATE]+[x[2] for x in X.CONFLICTS]).split();assert set(used)<=set(SRC)
    for k,s in SRC.items(): assert s["url"].startswith("http") and len(s["quote"].split())<15 and s["accessed"],k
def test_party_claims_are_not_facts():
    """Подтверждённый факт требует документа; слова стороны фактом не становятся."""
    for x in L("timeline")+L("network_edges")["edges"]+L("acquisitions"):
        k={e["kind"] for e in x["evidence"]};assert k,x
        if x["claim_class"]==X.F: assert "primary" in k or k=={"press"}and len(k)==1 and "регулятор" in str(x) or "primary" in k,x
        if k<={"party"}: assert x["claim_class"]!=X.F,x
def test_sec_claims_marked_as_allegations():
    for x in L("timeline"):
        if x["date"]=="2026-12-04": assert x["claim_class"]==X.C
    assert any(e["target"]=="SEC" and e["claim_class"]==X.C for e in L("network_edges")["edges"])
def test_no_backdated_links():
    """Связи с участниками списка 2013 года не раньше декабря 2020 года."""
    old={"Б. Утемуратов","А. Байтасов","Г. Есенов"}
    for e in L("network_edges")["edges"]:
        assert 2008<=e["start"]<=e["end"]<=2026 and e["phase"]==X.PH(e["start"])
        if e["target"] in old: assert e["start"]>=2020
        ys=[int(q["date"][:4]) for q in e["evidence"] if q["date"]]; 
        if ys: assert e["start"]<=max(ys),e
def test_balance_sheet():
    for q in L("financials")["by_year"]: assert abs(q["total_assets"]-q["total_liabilities"]-q["equity"])<=max(9,.02*q["total_assets"]),q["fiscal_year"]
def test_share_arithmetic():
    assert round(100*224551913/280339467,1)==80.1 and 224551913+55787554==280339467
    assert round(100*(224551913+209660533)/490000000,1)==88.6 and round(100*6251960/55787554,1)==11.2
    assert round(100*X.SHARES/61.3e6,1)==69.2 and abs(490e6/25-19.6e6)<1
def test_decomposition_is_exact():
    for d in L("financials")["decomposition"]:
        assert abs(d["from_ownership"]+d["from_equity"]+d["from_multiple"]-d["growth"])<=2 and abs(d["of_which_reported_profit"]+d["of_which_other_equity"]-d["from_equity"])<=2
def test_stake_prices():
    s={x["date"]:x["stake_usd_m"] for x in L("financials")["stake"]["by_price"]};assert s["2026-12-03"]==7447 and L("financials")["stake"]["one_day_loss_2026_12_04"]==s["2026-12-03"]-s["2026-12-04"]
def test_unknown_stays_empty():
    f=L("financials");assert all(q["financing_cash_flow"] is None and q["client_assets_off_balance"] is None for q in f["by_year"]) and f["stake"]["cash"] is None
def test_scenarios():
    S=L("sensitivity_analysis");q={x["scenario"]:x for x in S["scenarios"]};assert len(q)==5
    assert S["share_of_total"]==.0841 and S["share_of_new_entrepreneurs"]==.8255
    for n,x in q.items(): assert abs(sum(c["usd_m"] for c in x["categories"])-x["newcomers_usd_m"])<=3
    a,e=q["Независимый предприниматель"],q["Без Турлова"];assert a["newcomers_usd_m"]-e["newcomers_usd_m"]==5200 and a["concentration"]["total_usd_m"]-e["concentration"]["total_usd_m"]==5200
    assert a["group_stability"]["groups_kept"]==.7584 and q["Интегрирован в старые сети"]["group_stability"]["groups_kept"]==.8493
def test_hypotheses_have_both_sides_and_no_probabilities():
    for h in L("hypotheses"): assert h["support"] and h["against"] and h["gaps"] and h["alternative"] and not any("вероятност" in k for k in h)
def test_rebuild_is_identical():
    b={n:open(f"{DATA}/{n}").read() for n in os.listdir(DATA)};B.build();assert all(open(f"{DATA}/{n}").read()==v for n,v in b.items())
def test_required_files():
    for f in ("reports/turlov/TURLOV_REPORT.md","reports/turlov/SEC_LAWSUIT.md","reports/turlov/SEC_LAWSUIT.en.md","reports/turlov/SOURCES.md","docs/turlov/index.html","reports/turlov/infographic.png","data/turlov/timeline.json","data/turlov/ownership.json","data/turlov/acquisitions.json","data/turlov/financials.json","data/turlov/network_edges.json","data/turlov/hypotheses.json","data/turlov/sensitivity_analysis.json"): assert os.path.exists(f"{ROOT}/{f}"),f

def test_decomposition_is_not_presented_as_cause():
    """Замечание аудита: арифметика прироста не подаётся как причина."""
    for f in (REPORTS+"/TURLOV_REPORT.md",DOCS+"/index.html",DOCS+"/infographic.html"):
        s=open(f).read();assert "арифметика, не причины" in s and not any(b in s for b in ("рост объясняется","Откуда взялся рост","Из чего вырос","не для роста")),f
def test_old_category_is_labelled():
    s=open(REPORTS+"/TURLOV_REPORT.md").read();assert "Новые независимые, $ млн" not in s and "вывод снят" in s
    assert L("sensitivity_analysis")["independence_bounds"][1]["usd_m"]==json.load(open(MAIN+"/independence_bounds.json"))[1]["usd_m"]==8294
def test_lawsuit_page_is_balanced():
    for f,w in (("SEC_LAWSUIT.md",("SEC утверждает","Freedom","не установлен","comp-pr2026-121.pdf","globenewswire")),("SEC_LAWSUIT.en.md",("alleges","Freedom","not been proven","comp-pr2026-121.pdf","globenewswire"))):
        s=open(f"{REPORTS}/{f}").read();assert all(x in s for x in w),f
