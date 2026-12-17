import json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from paths import DATA, DOCS, HISTORY, PAGE
from model import *; from registry import HYP
def test_totals(): assert len(W)==93 and TOTAL==61833
def test_dedupe():
    d = json.load(open(DATA+"/dedupe.json")); assert sum(x["usd_m"] for x in d[:5])==TOTAL
def test_sources_exist():
    for e in EDGES: assert e["sources"] and all(s in SRC for s in e["sources"]) and all(SRC[s][4].startswith("http") for s in e["sources"])
def test_nodes_known(): assert {e[k] for e in EDGES for k in ("source","target")} <= set(W)|set(EXTRA)
def test_no_invented_wealth(): assert not set(W)&set(EXTRA) and all(n["wealth_usd_m"] is None for n in json.load(open(DATA+"/nodes.json")) if not n["in_ranking"])
def test_dates():
    for e in EDGES:
        assert 1991<=e["start"]<=2026 and e["start"]<=e["last_confirmed"]<=2026, e
        assert e["end"] is None or e["last_confirmed"]<=e["end"], e
def test_no_anachronism():
    for m in MODES:
        for y in YEARS: assert all((EDGES[i]["past_lo"] if EDGES[i]["role"]=="past" and m=="possible" else EDGES[i]["start"])<=y for i in select(y,m,SCEN["state"][1]))
def test_unknown_end_is_not_ended():
    u = [e for e in EDGES if e["end"] is None and e["last_confirmed"]<2026 and e["nature"]=="датированная связь" and e["role"]!="past" and alive(e,2026)]; assert u and all(status(e,2026)=="unknown" and active(e,2026,"possible") and not active(e,2026,"interpolated") for e in u)
def test_bounds_and_monotone():
    last = 0
    for y in YEARS:
        a,b,c = (metrics(y,m,"econ")["share1"] for m in ("interpolated","possible","cumulative")); assert a<=b<=c and c>=last; last = c
def test_layers_only_add():
    for y in (1996,2007,2018,2026):
        v = [metrics(y,"possible",s)["share1"] for s in SCEN]; assert v==sorted(v)
def test_unverified_stay_out():
    assert all(SRC[s][3]!="unverified" for e in EDGES for s in e["sources"]); assert not any("частного лица" in str(e) for e in EDGES)
def test_2026_headline():
    f = lambda m: metrics(2026,m,"econ"); assert [round(100*f(m)["share1"]) for m in ("interpolated","possible","cumulative")]==[20,35,83] and f("cumulative")["richest_n"]==45
def test_old_links_survive():
    G = graph(USABLE)
    for a,b in [(x[0],x[1]) for x in F.SIB+F.O+F.W]: assert nx.shortest_path_length(G,a,b)<=2, (a,b)
def test_browser_model_matches_python():
    js = open(PAGE+"/model.js").read()+"""
    const D=require(process.argv[1]),S=JSON.parse(process.argv[2]),o={};for(const s in S)for(const m of ['events','documented','interpolated','possible','window','cumulative'])for(let y=1991;y<2027;y++){const E=D.edges.filter(e=>S[s].includes(e.l)&&act(e,y,m)),c=comps(D.nodes,E);o[[y,m,s]]=[c[0].w,c[0].n,c.length,bridges(D.nodes,E).size]}console.log(JSON.stringify(o))"""
    out = json.loads(subprocess.run(["node","-e",js,DATA+"/page_data.json",json.dumps({k:sorted(v[1]) for k,v in SCEN.items()})],capture_output=True,text=True,check=True).stdout)
    for x in json.load(open(DATA+"/metrics_by_year.json")): assert out[f"{x['year']},{x['mode']},{x['scenario']}"]==[x["richest_usd_m"],x["richest_n"],x["components"],x["bridges"]], x
