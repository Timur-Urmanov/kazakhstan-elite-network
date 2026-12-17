import json, os, subprocess
from test_registry import *
from temporal import *
import temporal as TP
from registry import CONTINUITY_TESTS
L = lambda n: json.load(open(f"{R}/data/{n}.json"))
def test_e225():
    e = next(x for x in L("edges") if x["id"]=="E225"); assert e["source_label"]=="Абулгазины" and e["role"]=="cohort:1986" and "INF13" in e["source_ids"] and 2013 in e["published"]
def test_three_dates_are_separate():
    for e,x in zip(EDGES, L("edges")):
        if e["start_basis"]!="event": assert x["event_start"] is None and x["start_earliest"] is None
        assert all(e["start"]<=y<=(e["end"] or 2026) for y in x["observed_years"]), x["id"]
def test_paths_respect_time():
    for m in ("attested","confirmed","possible"):
        for b in ("Турлов","Вл. Ким","Смагулов","Сарсеновы"):
            for s,d in (("Т. Кулибаев",b),(b,"Т. Кулибаев")):
                p = earliest(s,d,m,SCEN["school"][1])
                if p: assert [x[1] for x in p]==sorted(x[1] for x in p)
def test_toy_direction():
    # a-b в 2000, b-c в 1995: от c к a путь есть, от a к c нет
    a,b,st,en = I([0,1]),I([1,2]),I([2000,1995]),I([2000,1995]); o = np.zeros((3,3),np.uint8); C.reach_matrix(3,2,P(a),P(b),P(st),P(en),1991,36,0,P(o)); assert o[2,0] and not o[0,2] and o[0,1] and o[1,0]
def test_reach_equals_search():
    ids = LID(SCEN["econ"][1],"confirmed"); Q = reach(ids,"confirmed")
    for a in RANK[:12]:
        for b in RANK[:12]:
            if a!=b: assert Q[IX[a],IX[b]]==(earliest(a,b,"confirmed",SCEN["econ"][1]) is not None)
def test_decomposition_nested():
    for x in L("temporal_decomposition"): assert x["simultaneous"]+x["successive_only"]+x["impossible"]==x["accumulated_ordered"] and x["simultaneous"]<=x["carried_by_people"]<=x["simultaneous"]+x["successive_only"]
def test_no_path_through_dead():
    for i in USABLE:
        for k in ("source","target"):
            n = EDGES[i][k]
            if n in CEASED: assert iv(i,"possible")[1] <= max(CEASED[n], EDGES[i]["start"])
def test_transfers_match_registry():
    for x in L("ownership_relations"):
        if x["relation"]=="transfer": assert x["transfer_date"]
        if x["relation"]=="successive": assert x["from_year"]<x["to_year"]
    for c in L("transfer_chains"): assert c["dates"][0][:4]<=c["dates"][1][:4]
def test_nulls():
    n = L("null_models"); assert n["reps"]==100_000 and n["tests_total"]==80
    for v in n["links"].values():
        for k,x in v.items():
            if isinstance(x,dict): assert x["reps"]==100_000 and 0<x["p_holm"]<=1 and x["p_two_sided"]<=x["p_holm"]+1e-4
        assert v["same_degrees"]["accepted"]>0 and (v["same_degrees"]["effective_reps"]>50_000 or not v["same_degrees"]["informative"])
def test_swap_keeps_degrees_and_simple():
    """Независимая проверка обмена на Python: степени по слоям целы, петель и повторов нет."""
    ids = select2(2026,"cumulative",SCEN["econ"][1]); a,b,g,yr,sym,ks = block_arrays(ids); A = [list(x) for x in zip(g,a,b,yr)]; r = random.Random(1); S = {(q[0],min(q[1],q[2]),max(q[1],q[2])) for q in A}; assert len(S)==len(A) and all(q[1]!=q[2] for q in A)
    from collections import Counter
    deg = lambda: Counter((q[0],x) for q in A for x in q[1:3]); d0 = deg()
    for _ in range(20000):
        i,j = r.randrange(len(A)), r.randrange(len(A))
        if i==j or A[i][0]!=A[j][0]: continue
        G,x,y,t = A[i]; _,u,v,w = A[j]; k1,k2 = (G,min(x,v),max(x,v)),(G,min(u,y),max(u,y))
        if x==v or u==y or k1 in S or k2 in S or k1==k2: continue
        S -= {(G,min(x,y),max(x,y)),(G,min(u,v),max(u,v))}; S |= {k1,k2}; A[i][2],A[j][2] = v,y
    assert deg()==d0 and len(S)==len(A)
def test_c_share_equals_python():
    for y in (2007,2026):
        ids = select2(y,"possible",SCEN["econ"][1]); a = I([IX[EDGES[i]["source"]] for i in ids]); b = I([IX[EDGES[i]["target"]] for i in ids]); assert abs(C.share1(NN,P(WV),TT,len(a),P(a),P(b))-top_share(pairs(ids)))<1e-12
def test_attested_is_lower_bound():
    for x in L("continuity_by_gap"): assert x["attested"]<=x["gap_1"]+1e-9 and x["gap_1"]<=x["gap_2"]<=x["gap_5"]<=x["interpolated"]
def test_schools_and_associations_split():
    for x in L("institution_effects"): assert x["base"]<=x["same_year_graduates"] and x["base"]<=min(x["schools"],x["associations"]) and max(x["schools"],x["associations"])<=x["both"] and max(x["РФМШ"],x["Прочие учебные заведения"])<=x["schools"]
def test_page_numbers():
    d = {x["mode"]:x for x in L("temporal_decomposition") if x["scenario"]=="econ"}; f = lambda m:[round(100*d[m][k]/d[m]["accumulated_ordered"]) for k in ("simultaneous","successive_only","impossible")]
    assert f("attested")==[13,31,56] and f("confirmed")==[21,28,51] and f("possible")==[52,19,29] and round(100*d["attested"]["carried_successive"]/1992)==16
    assert round(100*max(metrics(y,"attested","econ")["share1"] for y in YEARS))==33
    from collections import Counter
    assert Counter(x["relation"] for x in L("ownership_relations"))=={"simultaneous":98,"transfer":17,"successive":14,"undetermined":7}
    e = L("evidence_dating"); assert (e["start_event"],e["end_unknown"],e["continuity"]["bracketed"],e["publishers_1"])==(211,89,102,251)
def test_browser_paths_match_python():
    js = open(R+"/site/model.js").read()+"""const D=require(process.argv[1]),ls=JSON.parse(process.argv[2]),A=D.edges.filter(e=>!e.x&&ls.includes(e.l)),o={};for(const m of ['attested','confirmed','possible'])for(let i=0;i<93;i++)o[m+i]=Object.keys(earliest(D.nodes,A,i,null,m)).map(Number).filter(v=>v<93).sort((a,b)=>a-b);console.log(JSON.stringify(o))"""
    o = json.loads(subprocess.run(["node","-e",js,R+"/site/page_data.json",json.dumps(sorted(SCEN["econ"][1]))],capture_output=True,text=True,check=True).stdout); 
    for m in ("attested","confirmed","possible"):
        Q = reach(LID(SCEN["econ"][1],m),m)
        for i in range(93): assert o[f"{m}{i}"]==[v for v in range(93) if Q[i,v]], (m,RANK[i])
