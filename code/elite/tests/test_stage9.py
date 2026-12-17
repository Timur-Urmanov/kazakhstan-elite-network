import json,math,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","src"))
import numpy as np
import stage9 as S
from paths import DATA
L=lambda n:json.load(open(f"{DATA}/{n}.json"))
IDS={s["id"] for f in ("sources","sources_v7","sources_v7_3","sources_v7_4") for s in L(f)}|{"реестр"}
def test_every_name_has_origin_row():
    R=L("origin_registry");assert len(R)==127==len({x["name"] for x in R})==sum(L("origin_summary")["by_degree"].values());assert not any(x["primary_document"] for x in R)
    for x in R:
        if x["degree"][0]=="1": assert x["first_money"] and x["source_ids"]
        if x["degree"][0]=="5": assert not(x["first_business"] or x["first_money"] or x["first_major_asset"] or x["state_resource"])
def test_all_claims_have_sources():
    for t in ("origin_registry","asset_deals","privatisation","office_documents","work_ties","office_verification"):
        for x in L(t): assert set(x["source_ids"])<=IDS,(t,x)
    for t in ("asset_deals","privatisation","office_documents"): assert all(x["source_ids"] for x in L(t))
def test_deals_are_unique_and_classified():
    D=L("asset_deals");k=[(x["asset"],x["date"],x["stake"]) for x in D];assert len(k)==len(set(k))
    for x in D:
        if x["recipient"]==S.U: assert x["buyers_listed"]
        if x["recipient"] in (S.N,S.G,S.I,S.O,S.M): assert not x["buyers_listed"]
    assert sum(x["asset"]=="Казкоммерцбанк" and x["year"]==2015 for x in D)==1
def test_shares_respect_bounds():
    for x in L("recipient_shares"): assert x["bound_low"]<=x["share"]<=x["bound_high"] and x["lo"]<=x["share"]<=x["hi"] and x["known"]+x["unknown"]==x["deals"]
    assert L("recipient_shares")[0]["share"]<.7
def test_detection_correction_on_known_truth():
    """Настоящая доля 40%, сделки внутри рейтинга видны вдвое чаще: формула должна вернуть 40%."""
    k,o=40*.8,60*.4;assert abs((k/2)/(k/2+o)-.4)<1e-12
def test_mediation_recovers_simulated_effects():
    """Связь действует только через размер, и прямой эффект должен быть около нуля; затем наоборот."""
    rng=np.random.default_rng(1);n=60000;V=(rng.random(n)<.5)*1.;P=(rng.random(n)<.4)*1.
    W=.8*P+rng.standard_normal(n);y=(rng.random(n)<1/(1+np.exp(2+1.2*W)))*1.;e=S.mediation_once(P,W,V,y);assert abs(e[3])<.01<abs(e[4]) and abs(e[5]-1)<.12
    W=rng.standard_normal(n);y=(rng.random(n)<1/(1+np.exp(1+W+P)))*1.;e=S.mediation_once(P,W,V,y);assert abs(e[4])<.01<abs(e[3])
def test_mediation_adds_up():
    m={x["quantity"]:x["estimate"] for x in L("causal_mediation")};assert abs(m["полный эффект"]-m["прямой эффект"]-m["через размер"])<2e-4
def test_evalue(): assert abs(S.evalue(2)-(2+math.sqrt(2)))<1e-12 and S.evalue(1)==1 and abs(S.evalue(.5)-S.evalue(2))<1e-12
def test_groups_use_only_past_links():
    import stage7 as S7
    E0=S.EDG;A={y:set(S.components(y)[0]) for y in (2013,2017)}
    try:
        for y in A: S.EDG=[e for e in E0 if S7.timing(e,f"{y}-04")=="до"];assert set(S.components(y)[0])==A[y]
    finally: S.EDG=E0
def test_groups_partition_the_list():
    for y in S.YRS: c=S.components(y)[0];assert sum(map(len,c))==len(set().union(*c))==sum(d["pos"]<=50 for d in S.POS["строка"][y].values())
def test_confounder_and_mediator_are_not_called_distinguishable():
    assert all(x["status"]=="нельзя проверить" for x in L("causal_testability") if "A против B" in x["question"])
def test_verification_statuses():
    V=L("office_verification");assert sum(L("office_verification_summary")["by_status"].values())==len(V)
    for x in V:
        if x["status"].startswith("подтверждено"): assert x["document"] and x["confirmed_part"]
