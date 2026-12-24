import json,os,re,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","src"))
import stage7 as S7,stage10 as T
from paths import DATA,DOCS,ROOT
L=lambda n:json.load(open(f"{DATA}/{n}.json"));D=L("deal_details")
IDS={s["id"] for f in ("sources","sources_v7","sources_v7_3","sources_v7_4") for s in L(f)}
def test_unknown_price_is_never_zero():
    for x in D:
        if x["price_usd_m"] is not None: assert x["price_usd_m"]>0 and x["price_kind"] in (T.EX,T.LB,T.ES) and x["fx_basis"]
        else: assert x["price_kind"] in ("не раскрыта",T.NM,T.FR)
def test_every_deal_once_with_sources():
    assert len(D)==96==len({x["id"] for x in D})
    for t in ("deal_details","privatisation_events","foreign_to_kazakh","programme_links","case_openai_timeline"):
        for x in L(t): assert x["source_ids"] and set(x["source_ids"])<=IDS,(t,x)
def test_overrides_hit_existing_deals():
    k={(x["asset"],x["date"]) for x in D}
    for M in (T.PRICE,T.VALUE,T.STAKE,T.CONTROL,T.FORM,T.FINANCE): assert set(M)<=k|{("Иволга-Холдинг","2018")},set(M)-k
def test_value_flows_add_up():
    for p in {x["prices"] for x in L("value_flows")}:
        q=[x for x in L("value_flows") if x["prices"]==p and x["share_by_value"] is not None];assert abs(sum(x["share_by_value"] for x in q)-1)<1e-3 and abs(sum(x["share_by_count"] for x in q)-1)<1e-3
def test_listed_status_uses_the_list_known_at_the_deal():
    f=T.listed_status
    assert f("Муталип","2026-03")=="вошёл в рейтинг после сделки" and f("Вяч. Ким","2025-07")=="в последнем рейтинге до сделки" and f("Вл. Ким","2007")=="рейтинга ещё не было" and f("Сатыбалды","2022-06")=="был раньше, к сделке выбыл"
def test_management_is_not_ownership():
    for x in L("privatisation_events"): assert x["is_ownership"]==(not x["stage"].endswith("управление"))
    s=next(x for x in L("privatisation_events") if x["who"]=="Samsung" and x["date"]=="1995-06");assert not s["is_ownership"] and s["source_ids"]==["KZMPR11"]
def test_active_link_rules():
    e=dict(layer="office",start=2000,end=2010,end_date="",end_status="confirmed",last_confirmed=2010,start_basis="event",undated=False,role="",event_date="2000-01")
    assert T.alive(e,2009,False) and not T.alive(e,2011,True);u=dict(e,end=None,last_confirmed=2012);assert not T.alive(u,2015,False) and T.alive(u,2015,True)
    a=dict(e,layer="aid",end=2010,start=2017);assert T.alive(a,2018,False) and not T.alive(a,2021,False)
def test_active_is_subset_of_ever():
    for up in (False,True):
        for r in T.panel(up):
            for d in S7.DEFS[:3]: assert not r["active"][d] or r["ever"][d]
def test_programme_layer_is_not_in_power_feature():
    assert not any(x["used_in_power_feature"] for x in L("programme_links")) and not {e["layer"] for e in L("edges")}&{"финансирование государственных программ"}
def page_data():
    s=open(f"{DOCS}/v7/index.html",encoding="utf-8").read();i=s.index("const D=")+8;return s,json.JSONDecoder().raw_decode(s[i:])[0]
def test_page_matches_json():
    s,P=page_data();G=L("groups_by_date_retention");assert [x["groups"] for x in P["keep"]]==[x["present"] for x in G]
    assert f'осталось {G[-1]["present"]} групп из {G[-1]["groups_2013"]}' in s and "21 группа" not in s and "групп из 36" not in s
    for k,t in (("vf","value_flows"),("cv","coverage"),("rc","recipient_shares"),("of","case_openai_facts"),("ct","causal_testability"),("ms","exit_by_size")): assert P[k]==L(t),k
    assert len(P["dl"])==sum(bool(x["sellers_listed"]) for x in D)
def test_reports_match_json():
    r=lambda n:open(f"{ROOT}/reports/v7/{n}",encoding="utf-8").read();G=L("groups_by_date_retention")[-1];t=f'{G["present"]} из {G["groups_2013"]}'
    assert t in r("SUMMARY.md") and t in r("ITERATION_4.md") and t in r("TECHNICAL_REPORT.md") and "21 из 36 групп" not in r("TECHNICAL_REPORT.md");a=L("recipient_shares")[0];assert f'{a["to_listed"]} из {a["known"]}' in r("ITERATION_3.md")
def test_namesakes_are_resolved():
    """У каждой фамилии, общей для участника рейтинга и другого человека, есть решение."""
    P={r["printed_name"].split()[-1] for r in L("annual_panel") if r["printed_name"] and not r["printed_name"].startswith("Семья")};O={x["person"].split()[-1] for x in L("akims")}|{w[-1] if "." in w[0] or len(w)==1 else w[0] for w in (x["person"].split() for x in L("officials"))};st=lambda w:re.sub("(ова|ева|ов|ев)$","",w);I=" ".join(x["stem"] for x in L("identity_register"))
    for w in {st(x) for x in P}&{st(x) for x in O}:
        if len(w)>3: assert w in I,w
def test_every_price_says_what_it_buys():
    for x in D:
        if x["price_usd_m"] is not None: assert x["price_check"] and x["price_scope"]
        if x["price_check"]=="цена и доля соответствуют" and x["stake_pct"] and x["price_covers_pct"]: assert abs(x["stake_pct"]-x["price_covers_pct"])<.5
def test_atf_bank_price_matches_unicredit():
    x=next(x for x in D if x["asset"]=="АТФ Банк" and x["year"]==2007);assert (x["price_usd_m"],x["stake_pct"],x["price_covers_pct"])==(2117,91.8,91.8) and "UNI0154" in x["source_ids"]
def test_fx_note_is_not_borrowed_from_another_deal():
    for x in D:
        if x["fx_basis"] and "млрд ₸ =" in x["fx_basis"]: assert str(x["price_original"]).replace(".",",") in x["fx_basis"],x["asset"]
def test_memorandum_and_contract_are_separate():
    f={x["question"]:x for x in L("case_openai_facts")};assert "Казахтелеком" in f["Меморандум"]["finding"] and "Bilim" in f["Основной договор"]["finding"] and f["Срок программы"]["finding"]!=f["Срок лицензий"]["finding"]
def test_prices_before_audit_are_preserved():
    import hashlib
    H={'deal_details.json': 'e1dd9e597651d2d0ff503f7e26f3748a2d82e04712f3983c000a1b68c42fd499', 'value_flows.json': 'de1dd7ac58d928d6864a592ecebf95a5eb5106fc17d01445d257ae5c3b28204c', 'value_sensitivity.json': '2190b13d96349f30c1ebfbe26463e4995f7a05a9bc718350c8d95a98498ad632'}
    for f,h in H.items(): assert hashlib.sha256(open(f"{ROOT}/history/v7_iteration4_prices/{f}","rb").read()).hexdigest()==h
