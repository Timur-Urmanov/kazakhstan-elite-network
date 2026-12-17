"""Этап 2: три вида дат, непрерывность, пути во времени, владение, нулевые модели."""
import ctypes, os, subprocess, sys, tempfile, zlib
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from model import *
from registry import TRANSFERS, BORN, FOUNDED, CEASED
H = os.path.dirname(os.path.abspath(__file__)); SO = os.path.join(tempfile.gettempdir(), f"elite_fast_{zlib.crc32(open(H+'/fast.c','rb').read()):08x}.so")
if not os.path.exists(SO) or os.path.getmtime(SO) < os.path.getmtime(H+"/fast.c"): subprocess.run(["gcc","-O3","-march=native","-shared","-fPIC","-o",SO,H+"/fast.c"], check=True)
C = ctypes.CDLL(SO); C.share1.restype = ctypes.c_double
NAMES = RANK + list(EXTRA); IX = {n:i for i,n in enumerate(NAMES)}; NN = len(NAMES); assert NN <= 512
WV = np.array([W.get(n,0) for n in NAMES], float); TT = ctypes.c_double(TOTAL)
I = lambda v: np.ascontiguousarray(v, dtype=np.int32)
P = lambda v: v.ctypes.data_as(ctypes.c_void_p)
Y0, Y1 = 1991, 2026; NY = Y1-Y0+1
TYPE = {n: "rank" if n in W else EXTRA[n][0] for n in NAMES}
LO = I([max(BORN.get(n,-9999)+18, FOUNDED.get(n,-9999)) if n in BORN or n in FOUNDED else -9999 for n in NAMES]); HI = I([CEASED.get(n,9999) for n in NAMES])
KEEP = I([TYPE[n] in ("rank","person") for n in NAMES]); C.set_keep(NN,P(KEEP))
# --- даты и непрерывность
def pubyear(s): d = SRC[s][2][:4]; return int(d) if d.isdigit() else None
def dating(e):
    """Год события, год, на который есть сведения, и год публикации хранятся раздельно."""
    ev = e["start_basis"]=="event" and e["nature"]=="датированная связь"; left = ev and e["start"]==1991 and not e["event_date"]
    pubs = sorted({p for p in map(pubyear, e["sources"]) if p})
    obs = e["observed"]
    if e["nature"]!="датированная связь": cls = {"родство":"kinship","исторический факт":"fact","совпадение":"coincidence"}[e["nature"]]
    elif e["role"]=="past": cls = "past"
    elif e["term"]: cls = "term"
    elif e["end"] is not None and ev and not left: cls = "bounded" if e["end"]>e["start"] else "point"
    elif e["last_confirmed"]==e["start"]: cls = "point"
    else: cls = "bracketed"
    return dict(event_start=None if not ev or left else (e["event_date"] or str(e["start"])), start_earliest=e["start"] if ev and not left else None, start_latest=e["start"],
        observed_years=obs, end_event=e["end"], end_earliest=e["end"] or e["last_confirmed"], end_latest=e["end"] or Y1, origin_date=None if not ev or left else (e["event_date"] or str(e["start"])), origin_not_later=str(e["start"]) if e["nature"]=="датированная связь" else (str(e["grad_hi"]) if e.get("grad_hi") else None), origin_unknown=not ev or left, observation_date=e["event_date"] if not ev and e["event_date"] else None, termination_date=(e["end_date"] or str(e["end"])) if e["end"] else None, published=pubs, first_published=pubs[0] if pubs else None,
        continuity=cls, unobserved_years=max(0, (e["end"] or e["last_confirmed"])-e["start"]-1) if cls in ("bracketed","bounded") else 0)
DT = [dating(e) for e in EDGES]
def select2(y, mode, layers, gap=None):
    """gap: предел расстояния (лет) до ближайшего свидетельства."""
    ids = select(y, mode, layers)
    return ids if gap is None else [i for i in ids if EDGES[i]["nature"]=="родство" or EDGES[i]["term"] or min(abs(y-o) for o in DT[i]["observed_years"])<=gap]
# --- пути во времени
RUN = {m: [runs(e,m) for e in EDGES] for m in MODES if m!="cumulative"}
def LID(layers, mode): return [i for i in USABLE if EDGES[i]["layer"] in layers and RUN[mode][i]]
def spans(i, mode): return RUN[mode][i]
def arrays(ids, mode):
    R = [(IX[EDGES[i]["source"]],IX[EDGES[i]["target"]],s,t) for i in ids for s,t in spans(i,mode)]; return tuple(I(x) for x in zip(*R))
def reach(ids, mode, hop=0):
    a,b,S,E = arrays(ids, mode); out = np.zeros((NN,NN), np.uint8)
    C.reach_matrix(NN,len(a),P(a),P(b),P(S),P(E),Y0,NY,hop,P(out)); return out.astype(bool)
def ever_together(ids, mode):
    M = np.zeros((NN,NN), bool)
    for y in range(Y0,Y1+1):
        G = nx.Graph(); G.add_edges_from((EDGES[i]["source"],EDGES[i]["target"]) for i in ids if any(s<=y<=q for s,q in spans(i,mode)))
        for c in nx.connected_components(G): k = [IX[n] for n in c]; M[np.ix_(k,k)] = True
    return M
def static(ids):
    M = np.zeros((NN,NN), bool); G = nx.Graph(); G.add_edges_from(pairs(ids))
    for c in nx.connected_components(G): k = [IX[n] for n in c]; M[np.ix_(k,k)] = True
    return M
def decompose(mode, scen="econ"):
    """Пары участников рейтинга: одновременно, только последовательно, только в накопленном графе."""
    ids = LID(SCEN[scen][1], mode); r = len(RANK); off = ~np.eye(r, dtype=bool)
    A,Q,S,O,K = (m[:r,:r]&off for m in (ever_together(ids,mode), reach(ids,mode), static([i for i in USABLE if EDGES[i]["layer"] in SCEN[scen][1]]), reach(ids,mode,1), reach(ids,mode,2)))
    n = int(S.sum()); w = WV[:r]; best = (Q|np.eye(r,dtype=bool)) @ w / TOTAL; k = int(best.argmax())
    return dict(mode=mode, scenario=scen, accumulated_ordered=n, simultaneous=int(A.sum()), successive_only=int((Q&~A).sum()), impossible=int((S&~Q).sum()), one_way_only=int((Q&~Q.T).sum()), one_link_per_year=int(O.sum()), carried_by_people=int(K.sum()), carried_successive=int((K&~A).sum()),
        causal_fidelity=round(Q.sum()/n,4), widest_source=RANK[k], widest_source_share=round(float(best[k]),4), widest_simultaneous_share=round(max(metrics(y,mode,scen)["share1"] for y in YEARS),4), accumulated_share=round(metrics(Y1,"cumulative",scen)["share1"],4))
def earliest(src, dst, mode, layers, t0=Y0):
    """Самый ранний путь: список (узел, год, связь). Годы не убывают."""
    ids = LID(layers, mode); arr = {src:(t0,None,None)}
    for y in range(t0, Y1+1):
        ch = True
        while ch:
            ch = False
            for i in ids:
                if any(s<=y<=t for s,t in spans(i,mode)):
                    for u,v in ((EDGES[i]["source"],EDGES[i]["target"]),(EDGES[i]["target"],EDGES[i]["source"])):
                        if u in arr and v not in arr: arr[v]=(y,u,i); ch=True
        if dst in arr: break
    if dst not in arr: return None
    out=[]; v=dst
    while v is not None: y,u,i = arr[v]; out.append((v,y,EDGES[i]["layer"] if i is not None else None)); v=u
    return out[::-1]
# --- направленные передачи активов
def transfer_chains():
    T = sorted([t for t in TRANSFERS if t[1]], key=lambda t:t[3]); same, gen = [], []
    for i,x in enumerate(T):
        for j,y in enumerate(T):
            if i!=j and x[2]==y[1] and x[3][:4]<=y[3][:4] and (len(x[3])<7 or len(y[3])<7 or x[3]<=y[3]):
                (same if x[0]==y[0] else gen).append(dict(path=[x[1],x[2],y[2]], assets=[x[0],y[0]], dates=[x[3],y[3]], order_certain=x[3][:4]<y[3][:4] or (len(x[3])>=7 and len(y[3])>=7 and x[3][:7]<y[3][:7])))
    return same, gen
def transfer_reach():
    T = [t for t in TRANSFERS if t[1]]; out = {}
    for s in {t[1] for t in T}:
        arr = {s:"0000-00-00"}
        for t in sorted(T, key=lambda t:t[3]):
            if t[1] in arr and arr[t[1]][:min(len(arr[t[1]]),len(t[3]))]<t[3][:min(len(arr[t[1]]),len(t[3]))] and t[2] not in arr: arr[t[2]] = t[3]
        out[s] = sorted(set(arr)-{s})
    return out
def ownership_pairs():
    """Совладельцы одного актива: одновременно, последовательно, смена в один год, не определено."""
    by = {}; rows = []
    for i in USABLE:
        e = EDGES[i]
        if e["layer"]=="own" and TYPE[e["source"]] in ("rank","person"): by.setdefault(e["target"],{}).setdefault(e["source"],[]).append(i)
    sold = {(t[0],t[1],t[2]):t[3] for t in TRANSFERS}
    for asset,o in by.items():
        L = sorted(o)
        for k,x in enumerate(L):
            for y in L[k+1:]:
                A,B = [EDGES[i] for i in o[x]],[EDGES[j] for j in o[y]]; d = sold.get((asset,x,y)) or sold.get((asset,y,x))
                direct = sorted({v for p in A for q in B for v in set(p["observed"])&set(q["observed"])}-({int(d[:4])} if d else set()))
                S = lambda m: [v for v in YEARS if any(active(p,v,m) for p in A) and any(active(q,v,m) for q in B)]
                it,ps = S("interpolated"),S("possible"); it = [v for v in it if not d or v!=int(d[:4])]
                if direct: best,yrs = "simultaneous_direct",(direct[0],direct[-1])
                elif it: best,yrs = "simultaneous_interpolated",(it[0],it[-1])
                elif d: best,yrs = "transfer",(int(d[:4]),int(d[:4]))
                elif not ps: best,yrs = "successive",tuple(sorted((min(max(p["last_confirmed"] for p in A),max(q["last_confirmed"] for q in B)),max(min(p["start"] for p in A),min(q["start"] for q in B)))))
                else: best,yrs = "undetermined",(ps[0],ps[-1])
                rows.append(dict(asset=asset,a=x,b=y,relation=best,from_year=yrs[0],to_year=yrs[1],transfer_date=d))
    return rows
# --- нулевые модели
COV = {}
def coverage(n):
    import forbes_lists as L
    return 0 if n in L.OLD13 else 1 if n in L.ADD20+L.ADD21 else 2
def block_arrays(ids, per_layer=True):
    """Пары без повторов внутри блока (слой, типы концов), отсортированы по блоку."""
    seen = {}
    for i in ids:
        e = EDGES[i]; a,b = IX[e["source"]],IX[e["target"]]; k = (e["layer"],TYPE[e["source"]],TYPE[e["target"]])
        seen.setdefault((k,min(a,b),max(a,b)),(a,b,e["start"]))
    ks = sorted({k[0] for k in seen}); rows = sorted((ks.index(k[0]),)+v for k,v in seen.items())
    return I([r[1] for r in rows]),I([r[2] for r in rows]),I([r[0] for r in rows]),I([r[3] for r in rows]),I([k[1]==k[2] for k in ks]),ks
def stat(v, obs):
    n = len(v); ge, le = int((v>=obs-1e-12).sum()), int((v<=obs+1e-12).sum())
    return dict(mean=round(float(v.mean()),4), lo=round(float(np.quantile(v,.025)),4), hi=round(float(np.quantile(v,.975)),4), p_upper=round((ge+1)/(n+1),6), p_lower=round((le+1)/(n+1),6), reps=n)
def ess(v):
    x = v-v.mean(); s = (x*x).mean()
    if s==0: return len(v)
    f = np.fft.rfft(x, 2*len(x)); r = np.fft.irfft(f*np.conj(f))[:len(x)]/len(x)/s; k = np.argmax(r<.02); return int(len(v)/(1+2*r[1:max(k,1)].sum()))
def nulls2(y, mode, scen="econ", reps=100_000, seed=11):
    ids = select2(y, mode, SCEN[scen][1]); a,b,g,yr,sym,ks = block_arrays(ids); m = len(a); rep = reps; out = {}
    obs = C.share1(NN,P(WV),TT,m,P(a),P(b)); when = yr if mode=="cumulative" else I([y]*m)
    def pools(strat):
        key,off,pool,pa,pb = {},[0],[],[],[]
        def pid(n,t):
            k = (TYPE[n], int(t) if mode=="cumulative" else y, coverage(n) if strat and TYPE[n]=="rank" else -1)
            if k not in key:
                c = [IX[q] for q in NAMES if TYPE[q]==k[0] and LO[IX[q]]<=k[1]<=HI[IX[q]] and (k[2]<0 or coverage(q)==k[2])]; c = c or [IX[n]]
                key[k] = len(off)-1; pool.extend(c); off.append(len(pool))
            return key[k]
        for x,z,t in zip(a,b,when): pa.append(pid(NAMES[x],t)); pb.append(pid(NAMES[z],t))
        return I(pa),I(pb),I(off),I(pool)
    for nm,s in (("random_links",0),("random_links_by_visibility",1)):
        pa,pb,of,po = pools(s); v = np.zeros(reps); rj = np.zeros(2,np.uint64); C.seed(ctypes.c_uint64(seed+s)); C.null_rand(NN,P(WV),TT,m,P(g),P(pa),P(pb),P(of),P(po),reps,P(v),P(rj))
        out[nm] = dict(stat(v,obs), rejected_loops=int(rj[0]), rejected_duplicates=int(rj[1]))
    v = np.zeros(reps); st = np.zeros(5,np.uint64); C.seed(ctypes.c_uint64(seed+2)); C.null_swap(NN,P(WV),TT,m,P(a),P(b),P(g),P(sym),P(when),P(LO),P(HI),200*m,3*m,reps,P(v),P(st))
    out["same_degrees"] = dict(stat(v,obs), effective_reps=ess(v), proposals=int(st[0]), rejected_loops=int(st[1]), rejected_duplicates=int(st[2]), rejected_time=int(st[3]), accepted=int(st[4]))
    for nm,s in (("shuffled_wealth",0),("shuffled_wealth_by_visibility",1)):
        S = [[i for i,n in enumerate(RANK) if not s or coverage(n)==c] for c in (range(3) if s else [0])]; of = I(np.cumsum([0]+[len(x) for x in S])); me = I(sum(S,[]))
        v = np.zeros(reps); C.seed(ctypes.c_uint64(seed+3+s)); C.null_wealth(NN,P(WV),TT,m,P(a),P(b),len(S),P(of),P(me),reps,P(v)); out[nm] = stat(v,obs)
    return dict(observed=round(obs,4), links=m, **out)
def null_times(mode, scen="econ", reps=100_000, seed=21):
    ids = LID(SCEN[scen][1], mode); ls = sorted({EDGES[i]["layer"] for i in ids}); ids.sort(key=lambda i:ls.index(EDGES[i]["layer"])); a,b,S,E = arrays(ids,mode)
    g = I([ls.index(EDGES[i]["layer"]) for i in ids for _ in spans(i,mode)]); v = np.zeros(reps); C.seed(ctypes.c_uint64(seed)); C.null_times(NN,P(WV),len(a),P(a),P(b),P(S),P(E),P(g),P(LO),Y0,NY,reps,P(v))
    r = len(RANK); Q = reach(ids,mode)[:r,:r]; obs = (Q.sum()-r)/(r*(r-1)); return dict(observed=round(float(obs),4), **stat(v,obs))
def facts(y, layers):
    """Исторические факты учёбы к году y у живых людей. Это модельный общий узел, а не действующая связь."""
    return [i for i in USABLE if EDGES[i]["layer"] in layers and EDGES[i]["start"]<=y and y<=CEASED.get(EDGES[i]["source"],9999)]
def INST():
    """Каждое учреждение отдельно; факультет входит в свой университет."""
    d = {}
    for i in USABLE:
        e = EDGES[i]
        if e["layer"] in STUDY_LAYERS: d.setdefault("КазГУ" if e["target"]=="Биофак КазГУ" else e["target"],[]).append(i)
    return d
def null_institutions(y, mode, reps=100_000, seed=31):
    """Каждое учреждение сравнивается со случайной группой участников рейтинга такого же размера."""
    ids = select2(y, mode, SCEN["social"][1]); a = [IX[EDGES[i]["source"]] for i in ids]; b = [IX[EDGES[i]["target"]] for i in ids]; out = []; po = I([i for i in range(len(RANK)) if LO[i]<=y]); ok = set(facts(y,STUDY_LAYERS)); base = C.share1(NN,P(WV),TT,len(a),P(I(a)),P(I(b)))
    for s,(t,es) in enumerate(sorted(INST().items())):
        rk = sorted({IX[EDGES[i]["source"]] for i in es if i in ok and EDGES[i]["source"] in W})
        if len(rk)<2: out.append(dict(year=y,mode=mode,institution=t,type=EXTRA[t][0] if t in EXTRA else "school",members_in_ranking=len(rk),testable=False)); continue
        x = I(a+rk); z = I(b+[IX[t]]*len(rk)); obs = C.share1(NN,P(WV),TT,len(x),P(x),P(z)); v = np.zeros(reps); C.seed(ctypes.c_uint64(seed+s))
        C.null_group(NN,P(WV),TT,len(a),P(I(a)),P(I(b)),IX[t],len(rk),len(po),P(po),reps,P(v)); out.append(dict(year=y,mode=mode,institution=t,members_in_ranking=len(rk),testable=True,base=round(base,4),observed=round(obs,4),**stat(v,obs)))
    return out
def hidden_links(y, mode, reps=100_000):
    ids = select2(y, mode, SCEN["econ"][1]); a,b,*_ = block_arrays(ids); po = I(range(len(RANK))); R = []
    for h in (0,5,10,15,20,30,40): v = np.zeros(reps); C.seed(ctypes.c_uint64(41+h)); C.add_random(NN,P(WV),TT,len(a),P(a),P(b),h,len(po),P(po),reps,P(v)); R.append(dict(added=h, mean=round(float(v.mean()),4), lo=round(float(np.quantile(v,.025)),4), hi=round(float(np.quantile(v,.975)),4), above_half=round(float((v>.5).mean()),4)))
    return R
def dates_mc(reps=100_000, scen="econ"):
    ids = LID(SCEN[scen][1], "interpolated"); a = I([IX[EDGES[i]["source"]] for i in ids]); b = I([IX[EDGES[i]["target"]] for i in ids]); sl,sh,el,eh = [],[],[],[]
    for i in ids:
        e,d = EDGES[i],DT[i]; lo = max([1991]+[int(LO[IX[e[k]]]) for k in ("source","target")]); one = e["layer"] in EVENTS
        s = e["start"]; sl.append(s if e["start_basis"]=="event" or one else min(lo,s)); sh.append(s); el.append(e["last_confirmed"]); eh.append(e["last_confirmed"] if one else d["end_latest"])
    v = np.zeros((reps,NY), np.float32); C.seed(ctypes.c_uint64(51)); C.dates_mc(NN,P(WV),TT,len(ids),P(a),P(b),P(I(sl)),P(I(sh)),P(I(el)),P(I(eh)),Y0,NY,reps,P(v))
    return [dict(year=Y0+t, mean=round(float(v[:,t].mean()),4), lo=round(float(np.quantile(v[:,t],.05)),4), hi=round(float(np.quantile(v[:,t],.95)),4)) for t in range(NY)]
# --- школы, объединения, крупные институты
def institutions(y, mode):
    """Модель: что будет, если считать учреждение общим узлом. Школа и каждый вуз считаются отдельно и не суммируются."""
    base = pairs(select2(y, mode, SCEN["social"][1])); ok = set(facts(y,STUDY_LAYERS)); f = lambda x: round(top_share(base+x),4); out = dict(year=y, mode=mode, base=f([]))
    out["школа"] = {t: f(pairs([i for i in es if i in ok])) for t,es in INST().items() if t=="РФМШ"}
    out["вуз"] = {t: f(pairs([i for i in es if i in ok])) for t,es in sorted(INST().items()) if t!="РФМШ"}
    out["параллель"] = f(pairs([i for i in USABLE if EDGES[i]["layer"]=="parallel" and alive(EDGES[i],y)]))
    al = [i for i in USABLE if EDGES[i]["layer"]=="alumni" and active(EDGES[i],y,"possible")]; out["объединения"] = {t: f(pairs([i for i in al if EDGES[i]["target"]==t])) for t in sorted({EDGES[i]["target"] for i in al})}
    return out
def hub_attack(y, mode, scen="state", k=10, reps=2000):
    """Последовательное удаление институтов с наибольшим числом связей и случайных институтов."""
    ids = select2(y, mode, SCEN[scen][1]); pr = pairs(ids); G = graph(ids); r = random.Random(5); inst = [n for n in G if n in EXTRA and EXTRA[n][0]!="person" and G.degree(n)>0]; rows = []; cur = list(pr); g = G.copy()
    rows.append(dict(removed=0,node=None,type=None,degree=None,share=round(top_share(pr),4),random_mean=round(top_share(pr),4)))
    for j in range(1, min(k,len(inst))+1):
        c = [n for n in inst if n in g]; h = max(c, key=lambda n:(g.degree(n),n)); d = g.degree(h); g.remove_node(h); cur = [p for p in cur if h not in p]; v = []
        for _ in range(reps): s = set(r.sample(inst,j)); v.append(top_share([p for p in pr if p[0] not in s and p[1] not in s]))
        rows.append(dict(removed=j,node=h,type=EXTRA[h][0],degree=d,share=round(top_share(cur),4),random_mean=round(sum(v)/len(v),4)))
    return rows
def intermediaries():
    """Люди вне рейтинга 2026: сколько направленных пар участников рейтинга теряют путь без них."""
    r = len(RANK); out = []; res = {}; MS = ("documented","interpolated","possible")
    for scen in ("econ","school"):
        base = {m: int(reach(LID(SCEN[scen][1],m),m)[:r,:r].sum()) for m in MS}; al = [i for i in USABLE if EDGES[i]["layer"] in SCEN[scen][1]]; bs = int(static(al)[:r,:r].sum())
        for n in EXTRA:
            if EXTRA[n][0]!="person": continue
            f = lambda ids: [i for i in ids if n not in (EDGES[i]["source"],EDGES[i]["target"])]
            res.setdefault(n,{})[scen] = [base[m]-int(reach(f(LID(SCEN[scen][1],m)),m)[:r,:r].sum()) for m in MS]+[bs-int(static(f(al))[:r,:r].sum())]
    for n,v in res.items():
        E = [e for e in EDGES if n in (e["source"],e["target"]) and e["role"]!="excluded" and not e["derived"]]; D = [e for e in E if e["nature"]=="датированная связь"]
        out.append(dict(node=n, note=EXTRA[n][1], links=len(E), layers=sorted({e["layer"] for e in E}), first_year=min((e["start"] for e in D), default=None), last_documented=max((e["last_confirmed"] for e in D), default=None), office_orgs=len({e["target"] for e in E if e["layer"]=="office"}), primary_links=sum(any(SRC[s][3]=="primary" for s in e["sources"]) for e in E),
            pairs_lost_documented=v["econ"][0], pairs_lost_interpolated=v["econ"][1], pairs_lost_possible=v["econ"][2], pairs_lost_accumulated=v["econ"][3], pairs_lost_documented_with_school=v["school"][0]))
    return sorted(out, key=lambda x:(-x["pairs_lost_documented"],-x["pairs_lost_interpolated"],-x["pairs_lost_possible"]))
