"""Временная модель и сетевые метрики. Чистые функции без ввода-вывода."""
import random, networkx as nx
from registry import EDGES, EXTRA, SRC, OBS, CEASED, PERSON_DEATH, BORN, nature
import forbes2026 as F
W = dict(F.V)                      # $ млн, оценка 2026 года после устранения двойного счёта
TOTAL = sum(W.values())
RANK = list(W)
YEARS = list(range(1991, 2027))
WINDOW = 3                         # лет после разового события
EVENTS = {"deal", "priv", "aid", "procure"}
_E = {"kin","marriage","own","mgmt","deal","priv"}; _S = _E|{"klass","group","friend"}
SCEN = {
 "family":  ("Родство и браки", {"kin","marriage"}),
 "control": ("Родство и собственность", {"kin","marriage","own"}),
 "econ":    ("Родство, собственность, управление, сделки", _E),
 "social":  ("То же, дружба, класс и учебная группа", _S),
 "alumni":  ("То же, объединения и фонды", _S|{"alumni"}),
 "ties":    ("То же, совпадения: параллель, служба, прежнее место", _S|{"alumni","parallel","coserv","career"}),
 "school":  ("То же, школа и вуз как общие узлы", _S|{"alumni","parallel","coserv","career","school","univ","faculty"}),
 "state":   ("Все слои, включая государство", _S|{"alumni","parallel","coserv","career","school","univ","faculty","office","aid","procure"}),
}
STUDY_LAYERS = {"school","univ","faculty"}
# режимы от строгого к мягкому; факты и совпадения в первые три не входят
MODES = {"events":"Только прямо датированные свидетельства","documented":"Плюс сроки, начало и конец которых названы источником, и родство живых","interpolated":"Плюс интерполяция между свидетельствами","window":f"Интерполяция плюс сделки за {WINDOW} года","possible":"Верхняя граница: неизвестный конец считается продолжением","cumulative":"Накопленная история: факты всех лет"}
PROB = {"A":0.97,"B":0.85,"C":0.5}   # допущение для проверки чувствительности, не оценка
USABLE = [i for i,e in enumerate(EDGES) if e["role"]!="excluded"]

def observed(e):
    """Годы, на которые есть датированное свидетельство. У родства, исторических фактов и совпадений таких лет нет."""
    if nature(e)!="датированная связь": return []
    if e["role"]=="past": return []
    left = e["start_basis"]=="event" and e["start"]==1991 and not e["event_date"]
    end = [e["end"]] if e["end"] and e["end_date"] and e["last_confirmed"]==e["end"] else []
    o = {y for y in [None if left else e["start"], e["last_confirmed"]]+end if y} | {y for y in OBS.get((e["source"],e["target"],e["layer"]),[]) if e["start"]<=y<=(e["end"] or 9999)}
    return sorted(o)
def documented_term(e):
    """Срок, начало и конец которого названы источником: должность, руководство, брак. Для собственности непрерывность не считается доказанной."""
    if nature(e)!="датированная связь" or e["undated"] or e["start_basis"]!="event" or e["layer"] not in ("office","mgmt","marriage","coserv"): return False
    return (e["end"] is not None and not e.get("capped")) or (e["layer"]=="office" and e["last_confirmed"]==2026)
for _e in EDGES: _e["nature"] = nature(_e); _e["observed"] = observed(_e); _e["term"] = documented_term(_e)
def alive(e, y):
    """Оба конца существуют: люди родились и живы, организации не прекращены. Год смерти включается."""
    return all(y <= CEASED.get(n, 9999) and y >= BORN.get(n, -9999) for n in (e["source"], e["target"]))
def active(e, y, mode):
    N = e["nature"]
    if e["role"]=="past": return (mode=="cumulative" and y>=e["start"]) or (mode=="possible" and e["past_lo"]<=y<=e["start"] and alive(e,y))
    if mode=="cumulative": return e["start"] <= y
    if not alive(e, y): return False
    if N=="родство": return mode!="events"
    if N=="исторический факт": return mode=="possible" and e["layer"] not in STUDY_LAYERS and y>=e["start"]
    if N=="совпадение": return mode=="possible" and e["start"]<=y<=e["last_confirmed"]
    if e["start"] > y: return False
    if mode=="possible": return e["end"] is None or y <= e["end"]
    if y in e["observed"]: return True
    if mode=="events": return False
    if e["term"] and y <= (e["end"] or 2026): return True
    if mode=="documented": return False
    ok = y <= e["last_confirmed"]
    if mode=="window" and e["layer"] in EVENTS: ok = ok or y < e["start"] + WINDOW
    return ok
def runs(e, mode):
    """Отрезки лет, в которые связь действует. Единый источник для статических срезов, путей и страницы."""
    out = []
    for y in YEARS:
        if active(e, y, mode):
            if out and out[-1][1]==y-1: out[-1][1] = y
            else: out.append([y, y])
    return out
def status(e, y):
    if e["nature"]!="датированная связь": return e["nature"]
    if e["start"] > y: return "future"
    if e["end"] is not None and y > e["end"]: return "ended"
    return "interpolated" if y <= e["last_confirmed"] else "unknown"
def select(y, mode, layers, drop=()):
    return [i for i in USABLE if EDGES[i]["layer"] in layers and i not in drop and active(EDGES[i], y, mode)]
def pairs(ids): return [(EDGES[i]["source"], EDGES[i]["target"]) for i in ids]
def comps(prs, w=W):
    """Компоненты союзом множеств; все участники рейтинга всегда присутствуют."""
    p = {n: n for n in RANK}
    def f(x):
        p.setdefault(x, x)
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in prs:
        a, b = f(a), f(b)
        if a != b: p[a] = b
    s, c = {}, {}
    for n in RANK: r = f(n); s[r] = s.get(r, 0) + w[n]; c[r] = c.get(r, 0) + 1
    return s, c
def top_share(prs, w=W): return max(comps(prs, w)[0].values()) / TOTAL
def graph(ids):
    G = nx.Graph(); G.add_nodes_from(RANK)
    for i in ids:
        e = EDGES[i]
        if G.has_edge(e["source"], e["target"]): G[e["source"]][e["target"]]["ids"].append(i)
        else: G.add_edge(e["source"], e["target"], ids=[i])
    return G
def metrics(y, mode, scen):
    ids = select(y, mode, SCEN[scen][1]); G = graph(ids)
    C = [c for c in nx.connected_components(G)]
    rk = [(sum(W.get(n, 0) for n in c), sum(n in W for n in c), c) for c in C if any(n in W for n in c)]
    byw = sorted(rk, key=lambda t: -t[0]); byn = sorted(rk, key=lambda t: -t[1])
    sh = [t[0]/TOTAL for t in byw]; H = G.subgraph(byw[0][2]); core = nx.core_number(G)
    return dict(year=y, mode=mode, scenario=scen, edges=len(ids), links=G.number_of_edges(), nodes=G.number_of_nodes(),
        components=len(rk), isolated=sum(G.degree(n)==0 for n in RANK), largest_n=byn[0][1], richest_n=byw[0][1], richest_usd_m=round(byw[0][0],1),
        share1=round(sh[0],4), share5=round(sum(sh[:5]),4), share10=round(sum(sh[:10]),4), weighted_fragmentation=round(1-sum(s*s for s in sh),4),
        max_core=max(core.values()), bridges=sum(1 for _ in nx.bridges(G)), articulation=sum(1 for _ in nx.articulation_points(G)),
        cycles=G.number_of_edges()-G.number_of_nodes()+len(C), richest_links=H.number_of_edges(), richest_cycles=H.number_of_edges()-H.number_of_nodes()+1)
def impact(y, mode, scen):
    """Удаление человека из рейтинга здесь не считается: для него знаменатель другой, см. person_removal. Потеря доли крупнейшей компоненты при удалении пары, узла или слоя."""
    L = SCEN[scen][1]; ids = select(y, mode, L); base = top_share(pairs(ids)); out = {"base": base}
    G = graph(ids); out["edges"] = sorted(((round(base-top_share(pairs([i for i in ids if i not in d["ids"]])),4), a, b, d["ids"]) for a,b,d in G.edges(data=True)), key=lambda t:(-t[0],t[1],t[2]))[:15]
    out["nodes"] = sorted(((round(base-top_share([p for p in pairs(ids) if n not in p]),4), n, False) for n in G if G.degree(n) and n not in W), key=lambda t:(-t[0],t[1]))[:15]
    out["layers"] = {l: round(top_share(pairs([i for i in ids if EDGES[i]["layer"]!=l])),4) for l in sorted(L)}
    return out
def q(v, p): v = sorted(v); return v[min(len(v)-1, int(p*len(v)))]
def summ(v): return dict(mean=round(sum(v)/len(v),4), lo=round(q(v,.025),4), hi=round(q(v,.975),4))
def percolation(y, mode, scen, reps=400, seed=1):
    r = random.Random(seed); ids = select(y, mode, SCEN[scen][1]); out = []
    for k in range(0, 21):
        p = k/20; out.append(dict(p=p, **summ([top_share(pairs([i for i in ids if r.random() < p])) for _ in range(reps)])))
    ev = [top_share(pairs([i for i in ids if r.random() < PROB[EDGES[i]["reliability"]]])) for _ in range(reps*3)]
    return dict(curve=out, by_reliability=summ(ev))
def nulls(y, mode, scen, reps=500, seed=2):
    r = random.Random(seed); ids = select(y, mode, SCEN[scen][1]); prs = pairs(ids); obs = top_share(prs)
    typ = lambda n: "rank" if n in W else EXTRA[n][0]
    pool = {}
    for n in RANK+list(EXTRA): pool.setdefault(typ(n), []).append(n)
    def rand(): return [(r.choice(pool[typ(a)]), r.choice(pool[typ(b)])) for a, b in prs]
    grp = {}
    for i,(a,b) in zip(ids, prs): grp.setdefault((EDGES[i]["layer"], typ(a), typ(b)), []).append((a,b))
    def rew():
        out = []
        for g in grp.values():
            t = [b for _, b in g]; r.shuffle(t); out += [(a, b) for (a, _), b in zip(g, t)]
        return out
    vals = list(W.values())
    def perm(): v = vals[:]; r.shuffle(v); return dict(zip(W, v))
    res = {"random_links": [top_share(rand()) for _ in range(reps)], "same_degrees": [top_share(rew()) for _ in range(reps)], "shuffled_wealth": [top_share(prs, perm()) for _ in range(reps)]}
    return dict(observed=round(obs,4), **{k: dict(summ(v), p_ge=round((1+sum(x >= obs for x in v))/(reps+1),4)) for k, v in res.items()})
def centrality(y, mode):
    """Раздельно: экономический контроль и доступ к государству."""
    Ge = graph(select(y, mode, SCEN["econ"][1])); Gs = graph(select(y, mode, SCEN["social"][1]))
    be = nx.betweenness_centrality(Ge); bs = nx.betweenness_centrality(Gs); rows = []
    own = select(y, mode, {"own"}); off = select(y, mode, {"office"})
    everoff = [EDGES[i] for i in USABLE if EDGES[i]["layer"]=="office" and EDGES[i]["start"]<=y]
    for n in Ge:
        if n not in W and EXTRA[n][0] != "person": continue
        mine = [e for e in everoff if e["source"]==n]
        yrs = set(); [yrs.update(range(e["start"], min(y, e["end"] or e["last_confirmed"])+1)) for e in mine]
        rows.append(dict(year=y, node=n, usd_m=W.get(n), companies=len({EDGES[i]["target"] for i in own if EDGES[i]["source"]==n}), degree_econ=Ge.degree(n), betw_econ=round(be[n],4),
            degree_social=Gs.degree(n), betw_social=round(bs.get(n,0),4), office_now=sum(EDGES[i]["source"]==n for i in off), office_years=len(yrs)))
    return rows
def coservice():
    """Пары, одновременно работавшие в одной организации (пересечение лет подтверждено)."""
    L = [e for e in EDGES if e["layer"] in ("office","mgmt") and e["role"]!="excluded"]; out = []
    for i, a in enumerate(L):
        for b in L[i+1:]:
            if a["target"]==b["target"] and a["source"]!=b["source"]:
                lo, hi = max(a["start"],b["start"]), min(a["last_confirmed"],b["last_confirmed"])
                if lo <= hi: out.append((a["source"], b["source"], a["target"], lo, hi))
    return sorted(set(out))
