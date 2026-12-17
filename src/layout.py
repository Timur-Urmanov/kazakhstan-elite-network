"""Постоянные координаты узлов: сила притяжения по всем связям, затем раздвижка."""
import os, sys, json, math
sys.path.insert(0, os.path.dirname(__file__))
import networkx as nx, numpy as np
from model import *
G = nx.Graph(); G.add_edges_from(pairs(USABLE))
W0,H0 = 1000,1180
p = {}; 
big = max(nx.connected_components(G), key=len); B = G.subgraph(big)
q = nx.kamada_kawai_layout(B); q = nx.spring_layout(B, pos=q, k=0.16, iterations=60, seed=4)
ns = list(B); X = np.array([q[n] for n in ns]); X = (X-X.min(0))/(X.max(0)-X.min(0)); X = X*[W0-120, 930]+[60,30]
small = [c for c in nx.connected_components(G) if len(c)<len(big)]
def sep(X, d, box, it=500):
    for _ in range(it):
        D = X[:,None]-X[None]; r = np.hypot(D[...,0]*.62, D[...,1]); np.fill_diagonal(r, 1e9); m = r < d
        if not m.any(): break
        X = X + (np.where(m[...,None], D/np.maximum(r,1)[...,None]*((d-np.minimum(r,d))[...,None]*.25), 0)).sum(1)
        X[:,0] = X[:,0].clip(box[0],box[1]); X[:,1] = X[:,1].clip(box[2],box[3])
    return X
X = sep(X, 44, (55,945,25,985)); p.update({n: X[i].round().tolist() for i,n in enumerate(ns)})
x = 60; y = 1050; cols = max(1, len(small)); step = 880/max(1,cols-1)
for j,c in enumerate(sorted(small, key=len, reverse=True)):
    t = G.subgraph(c); cx = 60+j*step; o = sorted(c, key=lambda n: (n in W, n)); 
    for k,n in enumerate(o): p[n] = [round(cx+(k%2)*8), 1040+k*40]
json.dump(p, open(os.path.join(os.path.dirname(__file__),"..","data","layout.json"),"w"), ensure_ascii=False)
print(len(p), [len(c) for c in small], max(v[1] for v in p.values()))
