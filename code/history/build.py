"""Собирает исторический реестр, банки и финансовые потоки. Запуск: python code/history/build.py"""
import json, pathlib, re, sys
from collections import Counter
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from data import *
import finance as FN
SRC.update(FN.NEW_SRC); DEP.extend(FN.NEW_DEP); UP.update(FN.NEW_UP); ASSETS.update(FN.NEW_ASSETS)
R = pathlib.Path(__file__).resolve().parents[2]; D = R/"data/history"
V = lambda n: json.loads((R/f"data/elite/{n}.json").read_text(encoding="utf-8"))
YR = lambda s: int(m.group()) if s and (m := re.search(r"(19|20)\d\d", s)) else None
def save(n, d): (D/f"{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1)+"\n", encoding="utf-8")
def roots(s):
    out, q = set(), [s]
    while q:
        x = q.pop()
        for a, b, _ in DEP:
            if a == x and b not in out: out.add(b); q.append(b)
    return out
def independent(a, b): return a != b and a not in roots(b) and b not in roots(a) and not (roots(a) & roots(b))
PREC = {0: "не датировано", 4: "год", 7: "месяц", 10: "день"}
def claims():
    out = []
    for i, t in enumerate(C+FN.NEW_C, 1):
        a, d, m, x, y, s, p, v, src, n = t[:10]; h = f"H{i:03d}"
        c = dict(id=h, asset=a, event_date=d or None, mechanism=m, seller=x or None, buyer=y, stake_pct=s, price_usd_m=p, pledged_usd_m=v, budget_usd_m=None, assumed_debt_usd_m=None, source=src, note=n or None, claim_type=t[10] if len(t) > 10 else FN.FACT)
        for k, val in FN.FIX.get(h, {}).items(): c[k] = val if val != "" else None
        c["date_precision"] = PREC[len(c["event_date"] or "")]; c["published"] = SRC[src][2]; c["doc_class"] = SRC[src][3]; c["read_as"] = SRC[src][4]
        st, via = FN.VER.get(h, ("прочитано в оригинале" if SRC[src][4] == ORIG else "не перепроверено", src)); c["check"] = st; c["check_source"] = via
        c["is_ownership"] = c["mechanism"] in (STK, CTL, FN.MERGE, BACK); out.append(c)
    return out
def conflicts(Q):
    out = []
    for a in ASSETS:
        q = [c for c in Q if c["asset"] == a and c["event_date"] and c["mechanism"] in (STK, CTL, AWD, BAL)]
        for i, x in enumerate(q):
            for y in q[i+1:]:
                if x["source"] == y["source"] or abs(int(x["event_date"][:4])-int(y["event_date"][:4])) > 1: continue
                same = x["buyer"].split(",")[0].split(":")[0].split(" ")[0] == y["buyer"].split(",")[0].split(":")[0].split(" ")[0]
                for f, n in (("stake_pct", "доля"), ("price_usd_m", "цена"), ("pledged_usd_m", "обещанные вложения")):
                    if x[f] and y[f] and x[f] != y[f] and (same or a in ("mmg", "aktobe", "kazchrome")): out.append(dict(asset=a, field=n, claims=[x["id"], y["id"]], values=[x[f], y[f]], sources=[x["source"], y["source"]]))
    for a, f, i, j in (("shnos", "покупатель", "OECD98", "PKZ04"), ("mmg", "владелец", "USGS97", "EURM98"), ("uzen", "состоялась ли продажа", "CCG99", "USGS97"), ("gold", "владелец", "PECK04", "WB02")):
        x, y = (next(c for c in Q if c["asset"] == a and c["source"] == s) for s in (i, j)); out.append(dict(asset=a, field=f, claims=[x["id"], y["id"]], values=[f"{x['buyer']} ({x['mechanism']})", f"{y['buyer']} ({y['mechanism']})"], sources=[i, j]))
    for x in out: x["status"], x["resolution"] = FN.RESOLVE.get((x["asset"], x["field"]), ("не разрешено", "Обе версии сохранены"))
    for a, f, v, s, st, n in FN.CONF: out.append(dict(asset=a, field=f, claims=[], values=v, sources=s, status=st, resolution=n or "Обе версии сохранены"))
    for i, x in enumerate(out, 1): x["id"] = f"X{i:02d}"
    return out
def _indep(src):
    for s in src:
        g = [s]; [g.append(t) for t in src if all(independent(t, u) for u in g)]; yield g
def snapshots():
    return [dict(id=f"S{i:02d}", asset=a, date=d, holders=[dict(holder=h, share=v[0], kind=v[1]) for h, v in hs.items()], total_known=round(sum(v[0] for v in hs.values()), 2), source=s, note=n or None) for i, (a, d, hs, s, n) in enumerate(FN.SNAP, 1)]
def registry(Q, SN):
    out = []
    for a, (n, s) in ASSETS.items():
        q = [c for c in Q if c["asset"] == a]; src = sorted({c["source"] for c in q} | {x["source"] for x in SN if x["asset"] == a}); ind = max((len(g) for g in _indep(src)), default=0)
        f = FIRST.get(a); out.append(dict(id=a, name=n, sector=s, original_owner=G, claims=[c["id"] for c in q], snapshots=[x["id"] for x in SN if x["asset"] == a], sources=src, independent_sources=ind, first_holder_kind=f[0] if f else None, first_holder_later_in_ranking=f[1] if f else None, first_holder_kept=f[2] if f else None, later_owner_in_ranking=LATER[a][0] if a in LATER else None, later_owner_sources=LATER[a][1] if a in LATER else None,
            periods=[dict(holder=h, kind=k, start=b, last_confirmed=e, mode=t) for x, h, k, b, e, t in P if x == a]))
    return out
def flows():
    return [dict(id=i, payer=a, payee=b, amount=m, currency=c, event_date=d or None, kind=k, purpose=p or None, terms=t or None, collateral=z or None, assets=s.split(), repayment=r or None, mechanism=mm, source=src, published=SRC[src][2], doc_class=SRC[src][3], read_as=SRC[src][4], claim_type=ct) for i, a, b, m, c, d, k, p, t, z, s, r, mm, src, ct in FN.FLOWS]
def flow_graph(F):
    nodes = sorted({f["payer"] for f in F} | {f["payee"] for f in F}); ix = {n: f"N{i:02d}" for i, n in enumerate(nodes, 1)}
    return dict(note="Отдельная модель: только задокументированные операции с деньгами и обязательствами. Связи владения и знакомства сюда не входят.", nodes=[dict(id=ix[n], label=n, state=n in (G, "бюджет") or n.startswith(("Нацбанк", "Центральный банк", "государственный"))) for n in nodes],
        edges=[dict(id=f["id"], source=ix[f["payer"]], target=ix[f["payee"]], kind=f["kind"], amount=f["amount"], currency=f["currency"], event_date=f["event_date"], mechanism=f["mechanism"], assets=f["assets"], doc=f["source"]) for f in F], mechanisms=[FN.M1, FN.M2, FN.M3, FN.M4, FN.M5, FN.M6, FN.M7, FN.M8],
        mechanism_found={m: [f["id"] for f in F if f["mechanism"] == m] for m in (FN.M1, FN.M2, FN.M3, FN.M4, FN.M5, FN.M6, FN.M7, FN.M8)})
def banks(Q, SN):
    return dict(banks=[{**b, "sources": b["sources"].split(), "claims": [c["id"] for c in Q if c["asset"] == b["id"]], "snapshots": [x["id"] for x in SN if x["asset"] == b["id"]], "flows": [f[0] for f in FN.FLOWS if b["id"] in f[10].split()]} for b in FN.BANKS],
        bank_count=[dict(year=y, banks=n, basis=w, source=s) for y, n, w, s in FN.COUNT], licences_cancelled=[dict(year=y, cancelled=n, source=s) for y, n, s in FN.CANCEL])
def hypotheses():
    H = {h: dict(id=h, text=t, supports=[], contradicts=[]) for h, t in FN.HYP}
    for i, (t, s, a, b) in enumerate(FN.OBS, 1):
        for h in a.split(): H[h]["supports"].append(f"O{i:02d}")
        for h in b.split(): H[h]["contradicts"].append(f"O{i:02d}")
    return dict(verdict="Победитель не выбран: наблюдений мало, и они отобраны по доступности документов.", hypotheses=list(H.values()), observations=[dict(id=f"O{i:02d}", text=t, sources=s.split(), supports=a.split(), contradicts=b.split()) for i, (t, s, a, b) in enumerate(FN.OBS, 1)])
def summary(Q, A, X, F):
    f = [r for r in A if r["first_holder_kind"]]; k = Counter(r["first_holder_kind"] for r in f); l = Counter(r["first_holder_later_in_ranking"] for r in f); e = [r for r in f if r["first_holder_kept"] in ("да", "нет", "частично")]
    v = V("privatisation_events"); obj = sorted({r["object"] for r in v}); own = {V7[o] for o in obj if o in V7}; old = Q[:len(C)]
    priced = sorted({c["asset"] for c in Q if c["price_usd_m"]}); pr7 = {V7[r["object"]] for r in v if r["object"] in V7 and r.get("price_usd_m")}
    mm = [r for r in A if any(c["mechanism"] in (MAN, CON) and c["seller"] == G for c in Q if c["asset"] == r["id"])]
    return dict(assets=len(A), claims=len(Q), first_pass_claims=len(old), sources=len(SRC), conflicts=len(X), conflicts_by_status=dict(Counter(x["status"] for x in X)), claims_undated=sum(c["event_date"] is None for c in Q), claims_by_reading=dict(Counter(c["read_as"] for c in Q)), first_pass_check=dict(Counter(c["check"] for c in old)), assets_two_independent=sum(r["independent_sources"] >= 2 for r in A),
        first_holder_assets=len(f), first_holder_kind=dict(k), first_holder_later_in_ranking=dict(l), kept=dict(Counter(r["first_holder_kept"] for r in e)), kept_known=len(e), later_in_ranking=sum(bool(r["later_owner_in_ranking"]) for r in A), later_not_first=sum(bool(r["later_owner_in_ranking"]) and r["first_holder_later_in_ranking"] != "да" for r in A),
        started_with_management=len(mm), manager_became_buyer=sorted(r["id"] for r in mm if any(c["mechanism"] in (STK, CTL) and c["buyer"].split(",")[0].split(":")[0] == m["buyer"].split(",")[0].split(":")[0] for m in Q if m["asset"] == r["id"] and m["mechanism"] in (MAN, CON) for c in Q if c["asset"] == r["id"] and c["check"] != FN.NOT)),
        flows=len(F), flows_with_amount=sum(f["amount"] is not None for f in F), flows_by_kind=dict(Counter(f["kind"] for f in F)), flows_by_mechanism=dict(Counter(f["mechanism"] for f in F)), banks=len(FN.BANKS),
        priced_assets=priced, v7_objects=len(obj), v7_overlap=len(own), new_assets=sorted(set(ASSETS)-own), v7_not_covered=[o for o in obj if o not in V7], priced_new_to_v7=sorted(set(priced)-pr7))
def main():
    Q = claims(); SN = snapshots(); A = registry(Q, SN); X = conflicts(Q); F = flows()
    for p in D.glob("*.json"): p.unlink()
    out = (("historical_asset_registry", A), ("historical_claims", Q), ("ownership_snapshots", SN), ("source_conflicts", X), ("financing_claims", F), ("financial_flows", flow_graph(F)), ("historical_bank_registry", banks(Q, SN)),
        ("legal_entities", dict(entities=[dict(id=i, name=n, registered=r, controlled_by=c, source=s) for i, (n, r, c, s) in FN.ENT.items()], not_merged=[dict(a=a, b=b, why="похожие названия, разные лица") for a, b in FN.SAME_NAME])),
        ("careers_historical", [dict(person=p, start=a, end=b, role=r, sector=k, source=s) for p, a, b, r, k, s in FN.CAREER]), ("trans_world_dossier", [dict(date=d, statement=t, type=k, source=s) for d, t, k, s in FN.TWG]),
        ("information_asymmetry", [dict(case=a, finding=b, category=c, source=d, not_shown=e or None) for a, b, c, d, e in FN.INFO]), ("accumulation_hypotheses", hypotheses()),
        ("source_dependency", dict(sources=[dict(id=i, title=t, publisher=p, published=d, doc_class=c, read_as=r, url=u, locator=l, depends_on=sorted(roots(i))) for i, (t, p, d, c, r, u, l) in SRC.items()], upstream=UP, links=[dict(source=a, depends_on=b, basis=w) for a, b, w in DEP])),
        ("capital_origins_historical", [dict(who=a, finding=b, event_date=c, source=d, strength=e, missing=f) for a, b, c, d, e, f in CAP]), ("archive_gaps", dict(not_accessible=[dict(document=a, url=b or None, reason=c, expected=d, next_step=e) for a, b, c, d, e in GAPS], missing_primary=[dict(document=a, where=b, would_show=c) for a, b, c in FN.GAPS2])), ("summary", summary(Q, A, X, F)))
    for n, d in out: save(n, d)
    return summary(Q, A, X, F)
if __name__ == "__main__": print(json.dumps(main(), ensure_ascii=False, indent=1))
