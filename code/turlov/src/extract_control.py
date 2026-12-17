"""Снимает показатели с контрольной версии. Саму контрольную версию не меняет. Запуск: python3 src/extract_control.py ПУТЬ"""
import sys,json,os
sys.dont_write_bytecode=True
P_=sys.argv[1]; sys.path.insert(0,os.path.join(P_,"src"))
from stage5 import *
n="Турлов"; out=dict(control="elite_network_kz v5, метрики графа совпадают с v4",total_usd_m=TOTAL,list_2013=[dict(name=k,usd_m=v[0],group=grp(SUCCESSOR.get(k,k))) for k,v in PANEL[2013].items()],list_2026=[dict(name=k,usd_m=v[0],group=grp(k)) for k,v in PANEL[2026].items()],all_2026=W,newcomers=[dict(name=x["name"],usd_m=x["usd_m"],category=x["category"],in_top50=x["in_top50_2026"]) for x in newcomers()],components={})
for m in ("documented","possible","cumulative"):
    pr=pairs(select(2026,m,SCEN["econ"][1])); G=graph(select(2026,m,SCEN["econ"][1])); c=max(nx.connected_components(G),key=lambda c:sum(W.get(x,0) for x in c)); w={k:v for k,v in W.items() if k!=n}; H=G.copy(); H.remove_node(n)
    out["components"][m]=dict(largest_usd_m=sum(W.get(x,0) for x in c),turlov_inside=n in c,largest_without_turlov_usd_m=max(sum(w.get(x,0) for x in k) for k in nx.connected_components(H)))
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","control","control_inputs.json"),"w"),ensure_ascii=False,indent=1)
