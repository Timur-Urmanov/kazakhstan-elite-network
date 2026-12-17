"""Собирает исторический реестр и сравнивает его с версией 7. Запуск: python code/history/build.py"""
import json, pathlib, sys
from collections import Counter
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from data import *
R = pathlib.Path(__file__).resolve().parents[2]; D = R/"data/history"
V = lambda n: json.loads((R/f"data/elite/{n}.json").read_text(encoding="utf-8"))
def save(n, d): (D/f"{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1)+"\n", encoding="utf-8")
def roots(s):
    """Все, на кого прямо или через посредника опирается источник."""
    out, q = set(), [s]
    while q:
        x = q.pop()
        for a, b, _ in DEP:
            if a == x and b not in out: out.add(b); q.append(b)
    return out
def independent(a, b): return a != b and a not in roots(b) and b not in roots(a) and not (roots(a) & roots(b))
def claims():
    return [dict(id=f"H{i:03d}", asset=a, event_date=d or None, date_precision={0: "не датировано", 4: "год", 7: "месяц", 10: "день"}[len(d)], mechanism=m, seller=x or None, buyer=y, stake_pct=s, price_usd_m=p, pledged_usd_m=v, source=src, published=SRC[src][2], doc_class=SRC[src][3], read_as=SRC[src][4], note=n or None) for i, (a, d, m, x, y, s, p, v, src, n) in enumerate(C, 1)]
def conflicts(Q):
    """Один актив, одна сделка, разные числа или покупатели. Пары заданы правилом: тот же актив и тот же год."""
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
    return out
def registry(Q):
    out = []
    for a, (n, s) in ASSETS.items():
        q = [c for c in Q if c["asset"] == a]; src = sorted({c["source"] for c in q}); ind = max((sum(1 for t in g) for g in _indep(src)), default=0)
        f = FIRST.get(a); out.append(dict(id=a, name=n, sector=s, original_owner=G, claims=[c["id"] for c in q], sources=src, independent_sources=ind, first_holder_kind=f[0] if f else None, first_holder_later_in_ranking=f[1] if f else None, first_holder_kept=f[2] if f else None, later_owner_in_ranking=LATER[a][0] if a in LATER else None, later_owner_sources=LATER[a][1] if a in LATER else None,
            periods=[dict(holder=h, kind=k, start=b, last_confirmed=e, mode=t) for x, h, k, b, e, t in P if x == a]))
    return out
def _indep(src):
    """Наборы попарно независимых источников, жадно от каждого."""
    for s in src:
        g = [s]; [g.append(t) for t in src if all(independent(t, u) for u in g)]; yield g
def summary(Q, A, X):
    f = [r for r in A if r["first_holder_kind"]]; k = Counter(r["first_holder_kind"] for r in f); l = Counter(r["first_holder_later_in_ranking"] for r in f); e = [r for r in f if r["first_holder_kept"] in ("да", "нет", "частично")]
    v = V("privatisation_events"); obj = sorted({r["object"] if "object" in r else r["asset"] for r in v}); own = {V7[o] for o in obj if o in V7}
    priced = sorted({c["asset"] for c in Q if c["price_usd_m"]}); pr7 = {V7[o] for r in v for o in [r["object"] if "object" in r else r["asset"]] if o in V7 and any(r.get(x) for x in ("price_usd_m", "usd_m", "value_usd_m"))}
    return dict(assets=len(A), claims=len(Q), sources=len(SRC), conflicts=len(X), claims_undated=sum(c["event_date"] is None for c in Q), claims_by_reading=dict(Counter(c["read_as"] for c in Q)), assets_two_independent=sum(r["independent_sources"] >= 2 for r in A),
        first_holder_assets=len(f), first_holder_kind=dict(k), first_holder_later_in_ranking=dict(l), kept=dict(Counter(r["first_holder_kept"] for r in e)), kept_known=len(e), later_in_ranking=sum(bool(r["later_owner_in_ranking"]) for r in A), later_not_first=sum(bool(r["later_owner_in_ranking"]) and r["first_holder_later_in_ranking"] != "да" for r in A),
        started_with_management=sum(any(c["mechanism"] in (MAN, CON) and c["seller"] == G for c in Q if c["asset"] == r["id"]) for r in A), priced_assets=priced, v7_objects=len(obj), v7_overlap=len(own), new_assets=sorted(set(ASSETS)-own), v7_not_covered=[o for o in obj if o not in V7], priced_new_to_v7=sorted(set(priced)-pr7))
def main():
    Q = claims(); A = registry(Q); X = conflicts(Q)
    for n, d in (("historical_asset_registry", A), ("historical_claims", Q), ("source_dependency", dict(sources=[dict(id=i, title=t, publisher=p, published=d, doc_class=c, read_as=r, url=u, locator=l, depends_on=sorted(roots(i))) for i, (t, p, d, c, r, u, l) in SRC.items()], upstream=UP, links=[dict(source=a, depends_on=b, basis=w) for a, b, w in DEP])), ("conflicts", X), ("capital_origins_historical", [dict(who=a, finding=b, event_date=c, source=d, strength=e, missing=f) for a, b, c, d, e, f in CAP]), ("archive_gaps", [dict(document=a, url=b or None, reason=c, expected=d, next_step=e) for a, b, c, d, e in GAPS]), ("summary", summary(Q, A, X))): save(n, d)
    return summary(Q, A, X)
if __name__ == "__main__": print(json.dumps(main(), ensure_ascii=False, indent=1))
