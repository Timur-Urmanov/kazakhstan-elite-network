"""Собирает страницу и инфографику в docs/turlov из data/turlov."""
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from paths import DATA,DOCS,HERE
J=lambda n:json.load(open(f"{DATA}/{n}.json"))
F=J("financials");S=J("sensitivity_analysis")
D=dict(tl=J("timeline"),ow=J("ownership"),ac=J("acquisitions"),fin=F,net=J("network_edges"),hy=J("hypotheses"),sc=S,st=J("state_relations"),cf=J("conflicts"),gp=J("open_questions"),src={s["id"]:[s["title"],s["publisher"],s["url"],s["date"],s["kind"]] for s in J("sources")})
t=open(f"{HERE}/page/template.html").read().replace("__DATA__",json.dumps(D,ensure_ascii=False,separators=(",",":")).replace("</","<\\/"));open(f"{DOCS}/index.html","w").write(t)
i=open(f"{HERE}/page/infographic_template.html").read().replace("__DATA__",json.dumps(dict(fin=F,sc=S),ensure_ascii=False).replace("</","<\\/"));open(f"{DOCS}/infographic.html","w").write(i);print(len(t)//1024,"КБ")
