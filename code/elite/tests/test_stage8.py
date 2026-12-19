import hashlib,json,math,os,subprocess,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","src"))
import stage8 as S
from paths import DATA,HISTORY,ROOT
from sources8 import SRC8
L=lambda n:json.load(open(f"{DATA}/{n}.json"))
def test_indices_on_known_cases():
    assert S.concentration([1]*10)["hhi"]==1000 and S.concentration([1]*10)["gini"]==0 and S.concentration([1]*10)["effective_number"]==10
    assert abs(S.gini([0,0,0,1])-.75)<1e-12 and S.concentration([3,1])["hhi"]==6250
def test_merging_units_cannot_lower_hhi():
    q={(x["unit"],x["year"]):x["hhi"] for x in L("concentration_by_year")}
    for y in S.YRS: assert q["строка",y]<=q["семья",y]<=q["группа",y]
def test_turnover_balances():
    for x in L("turnover_by_year"): assert x["first_entries"]+x["returns"]==x["entries"] and 0<=x["share_moved"]<=1
    assert sum(x["exits"] for x in L("turnover_by_year") if x["unit"]=="строка")==67==L("exit_models")[0]["events"]
def test_logit_matches_closed_form():
    """Один двоичный признак: отношение шансов равно отношению из таблицы 2×2."""
    X=[[1,1]]*30+[[1,0]]*40;y=[1]*10+[0]*20+[1]*5+[0]*35;m=S.logit(X,y,["к","x"]);assert abs(m["terms"][1]["odds_ratio"]-(10*35)/(20*5))<.01
def test_models_use_only_past_links():
    """Связи каждого года не меняются, если удалить всё более позднее."""
    import stage7 as S7
    E0,T0=S.EDG,S.TR;A={(r["name"],r["year"]):(r["link_broad"],r["link_kin"],r["kin_in_list"]) for r in S.person_years()}
    try:
        for y in (2013,2016,2020):
            S.EDG=[e for e in E0 if S7.timing(e,f"{y}-04")!="после"];S.TR=[t for t in T0 if S7.transfer_timing(t["date"],f"{y}-04")!="после"]
            B={(r["name"],r["year"]):(r["link_broad"],r["link_kin"],r["kin_in_list"]) for r in S.person_years()};assert all(B[k]==A[k] for k in A if k[1]==y)
    finally: S.EDG,S.TR=E0,T0
def test_size_absorbs_link_association():
    m={x["model"]:{t["term"]:t for t in x["terms"]} for x in L("exit_models")};k="связь с властью, широкое определение";assert m["только связь с властью"][k]["p"]<.05<m["размер, стаж и связь с властью"][k]["p"]
def test_first_error_is_preserved():
    """Первоначальные ошибочные показатели и код не изменяются."""
    H={"political_sensitivity_v6.json":"398960455dee58a3f5fe18aa2516d2de9b3bc3b9036f4e96d3e39164b692eb88","renewal_v6.json":"7612db9d8ad379e1c3af49964c1fcf40647927c513adc4f50cb07fd05f1de21e","political_definitions_v6.py.txt":"867f19858858151deef063dc93cf1aafc37104661f6d9439f26661db2584873c"}
    for f,h in H.items(): assert hashlib.sha256(open(f"{HISTORY}/v6_look_ahead_error/{f}","rb").read()).hexdigest()==h,f
def test_2012_rows_are_not_published():
    assert not subprocess.run(["git","ls-files","private"],cwd=ROOT,capture_output=True,text=True).stdout
    d=L("derived_2012");assert d["total_usd_m"]==23928 and d["rows"]==50 and all(isinstance(n,str) for n in d["listed_and_present_later"]);m=L("forbes_manifest")[0];assert m["rows_published"] is False and m["sha256"]==d["sha256_of_normalised_rows"]
def test_local_copy_matches_manifest_if_present():
    p=os.path.join(ROOT,"private","forbes","2012.csv")
    if os.path.exists(p):
        import csv;q=list(csv.DictReader(open(p,encoding="utf-8")));assert hashlib.sha256("\n".join(f'{r["position"]}|{r["name"]}|{r["usd_m"]}' for r in q).encode()).hexdigest()==L("derived_2012")["sha256_of_normalised_rows"]
def test_akim_terms_are_consistent():
    from collections import defaultdict
    R=defaultdict(list);[R[x["region"]].append(x) for x in L("akims")]
    for r in R.values():
        for a,b in zip(r,r[1:]): assert a["end"] and a["start"]<a["end"] and a["end"][:len(b["start"])]<=b["start"]
        assert r[-1]["end"] is None
def test_claims_have_sources_and_likely_reason_is_separate():
    for x in L("former_assets"): assert all(s=="реестр" or s in SRC8 for s in x["source_ids"])
    f={x["name"]:x for x in L("former_participants")};assert all(f[x["name"]]["reason"]=="неизвестно" for x in L("former_assets_summary")["explained"])
    assert all(v["url"].startswith("http") for v in SRC8.values()) and L("capital_first_money_summary")["primary_documents"]==0
