"""Локальный шаг. Читает исходный рейтинг из private/forbes/ГОД.csv (position,name,usd_m,sector) и пишет только производные показатели.
Сами строки рейтинга в репозиторий не попадают. Запуск: python3 code/tools/derive_local_list.py 2012"""
import csv,hashlib,json,math,pathlib,sys
R=pathlib.Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/"code/elite/src"))
from annual_panel import ANNUAL,short
from stage8 import concentration,logit,sector_test,TOP50,can,km_generic
y=int(sys.argv[1]);f=R/f"private/forbes/{y}.csv";Q=list(csv.DictReader(open(f,encoding="utf-8")));N=[can({"Семья Асаубаевых":"Асаубаевы"}.get(q["name"],short(q["name"]))) for q in Q];V=[float(q["usd_m"]) for q in Q];S=[q["sector"] for q in Q]
norm="\n".join(f'{q["position"]}|{q["name"]}|{q["usd_m"]}' for q in Q);known={n for L in ANNUAL.values() for n in map(can,L)}
out=dict(year=y,rows=len(Q),total_usd_m=sum(V),sha256_of_normalised_rows=hashlib.sha256(norm.encode()).hexdigest(),concentration=concentration(V),
 listed_and_present_later=sorted(set(N)&known),listed_and_never_again=len(set(N)-known),
 retention=[dict(year=t,present=sum(n in TOP50[t] for n in N),share=round(sum(n in TOP50[t] for n in N)/len(N),4)) for t in sorted(TOP50)],survival=km_generic([(next((t for t in sorted(TOP50) if n not in TOP50[t]),None)) for n in N],y),
 sector_2026=sector_test(S,[n in TOP50[2026] for n in N]),size_model_2026=logit([[1,math.log(v)] for v in V],[n in TOP50[2026] for n in N],["константа","log состояния"]),
 billionaires=dict(n=sum(v>=1000 for v in V),still_2024=sum(v>=1000 and ANNUAL[2024].get(n,0)>=1000 for n,v in zip(N,V)),still_2026=sum(v>=1000 and ANNUAL[2026].get(n,0)>=1000 for n,v in zip(N,V))))
json.dump(out,open(R/f"data/elite/derived_{y}.json","w"),ensure_ascii=False,indent=1);print(json.dumps({k:v for k,v in out.items() if k!="listed_and_present_later"},ensure_ascii=False)[:2500])
