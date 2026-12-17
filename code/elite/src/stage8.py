"""Этап 8: концентрация и текучесть по годам, что связано с устойчивостью верха, судьба активов, происхождение капитала, акимы, сравнение со странами.
Запускается после stage7. Исходный список 2012 года не нужен: читаются только производные показатели derived_2012.json."""
import json,math,os,sys
from collections import Counter,defaultdict
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import stats
import stage7 as S7
from stage7 import ANNUAL,POS,YRS,GROUPS,grp,fam,can,save,L,FIRST,EDG,TR,fisher,adjust
from paths import DATA
from sources8 import *
TOP50={y:{can(n) for n in list(ANNUAL[y])[:50]} for y in YRS}
# ---------- 1. концентрация
def gini(v): v=sorted(v);n=len(v);return sum((2*i-n-1)*x for i,x in enumerate(v,1))/(n*sum(v))
def concentration(v):
    v=sorted(v,reverse=True);T=sum(v);return dict(units=len(v),total_usd_m=round(T),top1=round(v[0]/T,4),top5=round(sum(v[:5])/T,4),top10=round(sum(v[:10])/T,4),hhi=round(1e4*sum((x/T)**2 for x in v)),effective_number=round(1/sum((x/T)**2 for x in v),1),gini=round(gini(v),4),median_usd_m=round(float(np.median(v))),threshold_usd_m=round(v[-1],1))
def yearly():
    out=[]
    for u in ("строка","семья","группа"):
        for y in YRS:
            P=POS[u][y];base={n:d for n,d in POS["строка"][y].items() if d["pos"]<=50};f=S7.UNIT[u];m=defaultdict(float)
            for n,d in base.items(): m[f(n)]+=d["usd"]
            out.append(dict(unit=u,year=y,**concentration(list(m.values()))))
    return out
def turnover():
    """Входы, выходы и возвраты в первых 50; для групп — устойчивость долей."""
    out=[];U={}
    for u in ("строка","семья","группа"):
        f=S7.UNIT[u]
        for y in YRS:
            m=defaultdict(float)
            for n,d in POS["строка"][y].items():
                if d["pos"]<=50: m[f(n)]+=d["usd"]
            U[u,y]=dict(m)
        seen=set(U[u,YRS[0]])
        for a,b in zip(YRS,YRS[1:]):
            A,B=U[u,a],U[u,b];K=set(A)&set(B);Ta,Tb=sum(A.values()),sum(B.values());new=set(B)-set(A);ret=new&seen
            out.append(dict(unit=u,start=a,end=b,exits=len(set(A)-set(B)),entries=len(new),returns=len(ret),first_entries=len(new-ret),turnover=round((len(set(A)-set(B))/len(A)+len(new)/len(B))/2,4),rank_correlation=round(float(stats.spearmanr([A[n] for n in K],[B[n] for n in K])[0]),3),share_moved=round(.5*sum(abs(A.get(n,0)/Ta-B.get(n,0)/Tb) for n in set(A)|set(B)),4)));seen|=set(B)
    return out
def group_stability():
    """Доля каждой группы 2013 года в первых 50 по годам."""
    m={}
    for y in YRS:
        T=0;q=defaultdict(float)
        for n,d in POS["строка"][y].items():
            if d["pos"]<=50: q[grp(n)]+=d["usd"];T+=d["usd"]
        m[y]={g:v/T for g,v in q.items()}
    return [dict(group=g,**{str(y):round(m[y].get(g,0),4) for y in YRS},years=sum(g in m[y] for y in YRS),change=round(m[2026].get(g,0)-m[2013][g],4)) for g in sorted(m[2013],key=lambda g:-m[2013][g])]
# ---------- 2. модели
def logit(X,y,names,cluster=None,ridge=1e-6):
    """Логистическая регрессия; при cluster ошибки сгруппированы по имени."""
    X=np.array(X,float);y=np.array(y,float);b=np.zeros(X.shape[1])
    for _ in range(100):
        p=1/(1+np.exp(-np.clip(X@b,-30,30)));H=X.T@(X*(p*(1-p))[:,None])+ridge*np.eye(len(b));d=np.linalg.solve(H,X.T@(y-p)-ridge*b);b+=d
        if abs(d).max()<1e-10: break
    p=1/(1+np.exp(-np.clip(X@b,-30,30)));Hi=np.linalg.inv(H);V=Hi
    if cluster is not None:
        G=defaultdict(lambda:np.zeros(len(b)))
        for x,e,c in zip(X,y-p,cluster): G[c]+=x*e
        M=sum(np.outer(g,g) for g in G.values());k=len(G);V=Hi@M@Hi*k/(k-1)
    se=np.sqrt(np.diag(V));pbar=y.mean();ll=float((y*np.log(np.clip(p,1e-12,1))+(1-y)*np.log(np.clip(1-p,1e-12,1))).sum());l0=float(len(y)*(pbar*math.log(pbar)+(1-pbar)*math.log(1-pbar)));r=stats.rankdata(p);n1=y.sum();auc=(r[y==1].sum()-n1*(n1+1)/2)/(n1*(len(y)-n1))
    return dict(n=len(y),events=int(y.sum()),clusters=len(set(cluster)) if cluster is not None else None,log_likelihood=round(ll,3),mcfadden_r2=round(1-ll/l0,4),auc=round(float(auc),3),terms=[dict(term=t,coef=round(float(c),3),se=round(float(s),3),odds_ratio=round(math.exp(min(20,c)),3),p=round(float(2*stats.norm.sf(abs(c/s))),4)) for t,c,s in zip(names,b,se)])
def sector_test(S,stay,reps=20000,seed=5):
    """Различаются ли отрасли по удержанию. Перестановочный тест хи-квадрат."""
    S=np.array(S);z=np.array(stay,float);K=sorted(set(S));e=z.mean();st=lambda z:sum((z[S==k].sum()-e*(S==k).sum())**2/((S==k).sum()*e*(1-e)) for k in K);o=st(z);rng=np.random.default_rng(seed);p=(sum(st(rng.permutation(z))>=o-1e-9 for _ in range(reps))+1)/(reps+1)
    return dict(sectors=[dict(sector=k,lines=int((S==k).sum()),stayed=int(z[S==k].sum())) for k in K],p_permutation=round(float(p),4),note="Отрасль 2012 года проставлена вручную по главному активу, названному в списке")
def km_generic(exits,start,last=2026):
    S=1.;out=[]
    for t in range(start+1,last+1):
        r=sum(x is None or x>=t for x in exits);d=sum(x==t for x in exits);S*=1-d/r if r else 1;out.append(dict(year=t,at_risk=r,exits=d,survival=round(S,4)))
    return out
def person_years():
    out=[]
    for a,b in zip(YRS,YRS[1:]):
        V=S7.linked_sets([e for e in EDG if S7.timing(e,f"{a}-04")=="до"],[t for t in TR if S7.transfer_timing(t["date"],f"{a}-04")=="до"],a);A=POS["строка"][a];thr=min(d["usd"] for d in POS["строка"][b].values() if d["pos"]<=50);now=min(d["usd"] for d in A.values() if d["pos"]<=50)
        kin=defaultdict(set)
        for e in EDG:
            if e["layer"] in ("kin","marriage") and S7.timing(e,f"{a}-04")=="до": kin[can(e["source_label"])].add(can(e["target_label"]));kin[can(e["target_label"])].add(can(e["source_label"]))
        for n,d in A.items():
            if d["pos"]>50: continue
            raw={n}|({"Н. Каппаров"} if n=="Каппарова" and a<2016 else set())
            out.append(dict(name=n,year=a,log_ratio=math.log(d["usd"]/now),exit=n not in TOP50[b],tenure=a-FIRST[n],veteran=FIRST[n]==2013,link_broad=bool(raw&V[S7.DEFS[4]]),link_kin=bool(raw&V[S7.DEFS[2]]),kin_in_list=any(k in A and k!=n for k in kin[n]),usd=d["usd"],next_usd=POS["строка"][b].get(n,{}).get("usd"),threshold_next=thr,pos=d["pos"]))
    return out
def models(Y):
    c=[r["name"] for r in Y];y=[r["exit"] for r in Y];col={"размер: log(состояние / порог)":lambda r:r["log_ratio"],"в списке с 2013 года или раньше":lambda r:r["veteran"],"связь с властью, широкое определение":lambda r:r["link_broad"],"своя или семейная должность":lambda r:r["link_kin"],"родня в списке":lambda r:r["kin_in_list"]};K=list(col);out=[]
    def fit(nm,T): m=logit([[1]+[col[t](r) for t in T] for r in Y],y,["константа"]+T,c);out.append(dict(model=nm,**m));return m
    fit("только размер",K[:1]);fit("только связь с властью",[K[2]]);fit("только родня в списке",[K[4]]);fit("размер и стаж",K[:2]);fit("размер, стаж и связь с властью",K[:3]);fit("размер, стаж, должность и родня",[K[0],K[1],K[3],K[4]])
    return out
def mechanical(Y,reps=400,seed=12):
    """Какие выходы дал бы один размер. Рост за год берётся случайно у участников с мест 1–25 того же года, без учёта имени. Если предсказание близко к факту, верх устойчив просто потому, что далёк от порога."""
    rng=np.random.default_rng(seed);obs=defaultdict(lambda:[0,0]);pred=defaultdict(float)
    for a in YRS[:-1]:
        q=[r for r in Y if r["year"]==a];g=np.array([r["next_usd"]/r["usd"] for r in q if r["pos"]<=25 and r["next_usd"]])
        for r in q: b=S7.band(r["pos"]);obs[b][0]+=1;obs[b][1]+=r["exit"];pred[b]+=float((r["usd"]*g<r["threshold_next"]).mean())
    return [dict(band=b,person_years=obs[b][0],observed=obs[b][1],expected_by_size=round(pred[b],1),observed_rate=round(obs[b][1]/obs[b][0],4),expected_rate=round(pred[b]/obs[b][0],4)) for b in ("топ-5","6–10","11–25","26–50")]
def cohort_2013():
    """Один прогноз: признаки 2013 года → место в первых 50 в 2026 году."""
    V=S7.variants()["существовали до рейтинга 2013 года"];Y=[r for r in person_years() if r["year"]==2013];raw=lambda n:"Н. Каппаров" if n=="Каппарова" else n;stay=[r["name"] in TOP50[2026] for r in Y];K=["размер: log(состояние / порог)","связь с властью, широкое определение","родня в списке"];X=[[1,r["log_ratio"],raw(r["name"]) in V[S7.DEFS[4]],r["kin_in_list"]] for r in Y]
    return [dict(model="только размер",**logit([x[:2] for x in X],stay,["константа"]+K[:1])),dict(model="размер, связь, родня",**logit(X,stay,["константа"]+K))]
# ---------- 3. сравнение со странами
def comparison():
    D=json.load(open(f"{DATA}/derived_2012.json"))["billionaires"];out=[dict(place="Казахстан",list="Forbes Kazakhstan",group="от $1 млрд в 2012 году",size=D["n"],years=12,remained=D["still_2024"],share=round(D["still_2024"]/D["n"],3),source_ids=["F12W"]),dict(place="Россия",list="мировой Forbes",group="от $1 млрд в 2003 году",size=17,years=12,remained=11,share=round(11/17,3),source_ids=["TREI"])]
    a=D["still_2024"];p=fisher(a,D["n"]-a,11,6);return dict(rows=out,fisher_p=round(p,4),treisman_table3=TREIS,ukraine=[dict(fact="Список 100 богатейших 2021 года обновился за год на 21%",source_ids=["UAFB"]),dict(fact="В том же списке 14 новичков",source_ids=["UAKP"]),dict(fact="Доля первых 100 в национальном богатстве: около 18% в 2010 году и 9% в 2017-м",source_ids=["UADA"])],kazakhstan_year_2021=dict(depth=50,left_share=round(1-len(TOP50[2020]&TOP50[2021])/50,3)),privatisation=dict(russia_2015="34 из 88 миллиардеров получили состояние в крупных приватизационных сделках 1990-х",source_ids=["TREI"],kazakhstan="сопоставимой классификации нет"))
# ---------- 4. акимы
def akims():
    F={"Сагат Тугельбаев":("возможно","Сагат Тугельбаев был в рейтинге 2024 года в возрасте 76 лет; имя и фамилия совпадают, тождество источником не подтверждено")};R=[dict(region=r,person=p,start=a,end=b or None,days=None,source_ids=[s]) for r,s,p,a,b in AKIMS8];P=defaultdict(list);[P[r["person"]].append(r) for r in R]
    hi={"Имангали Тасмагамбетов":"премьер-министр, 2002–2003","Даниал Ахметов":"премьер-министр, 2003–2007","Бакытжан Сагинтаев":"премьер-министр, 2016–2019","Аслан Мусин":None,"Канат Бозумбаев":"министр энергетики с 2016 года","Ералы Тугжанов":"вице-премьер в 2021 году"}
    from datetime import date
    for r in R:
        d=[int(x) for x in (r["start"]+"-01")[:10].split("-")]
        if r["end"]: r["days"]=(date(*map(int,r["end"].split("-")))-date(*d)).days
    dur=sorted(r["days"] for r in R if r["days"]);U=[dict(person=p,terms=len(q),regions=sorted({x["region"] for x in q}),later_post=hi.get(p),forbes=F.get(p,("не найден",""))[0],forbes_note=F.get(p,("",""))[1]) for p,q in P.items()]
    return R,dict(terms=len(R),people=len(U),median_days=dur[len(dur)//2],several_terms=sum(u["terms"]>1 for u in U),two_regions=sum(len(u["regions"])>1 for u in U),later_high_post=sum(bool(u["later_post"]) for u in U),forbes_possible=sum(u["forbes"]=="возможно" for u in U),people_list=U,note="Карьера после должности проверялась только по реестру, поэтому числа — нижняя граница")
# ---------- 5. происхождение капитала
def origins():
    old={x["name"]:x for x in L("initial_capital") if x["initial_capital"]!="не установлено"};R=[]
    KIND={"Вяч. Ким":"торговля","Вл. Ким":"управление госкомбинатом, затем выкуп","Б. Утемуратов":"торговля","Турлов":"брокерский бизнес","Ибрагимовы":"торговля","Томский":"продажа прежнего бизнеса","Сарсеновы":"торговля","Рахимбаев":"торговля","Исабаев":"торговля","Смагулов":"торговля"}
    for n,x in old.items(): R.append(dict(name=n,before_business=None,first_business=None,first_year=None,first_money=x["initial_capital"],kind=KIND[n],loan=None,level=x["level"],source_ids=x["source_ids"],added="раньше"))
    for n,a,b,c,d,k,l,v,s in ORIGIN8: R.append(dict(name=n,before_business=a,first_business=b,first_year=c or None,first_money=None if d=="не описаны" else d,kind=k,loan=l,level=v,source_ids=s.split(),added="в этой итерации"))
    ever={n for y in YRS for n in ANNUAL[y]}|{"Н. Каппаров"};assert all(x["name"] in ever for x in R);desc=[x for x in R if x["kind"] not in ("не описано","наёмная работа","продажа крупного актива")];return R,dict(panel_names=len(ever),any_information=len(R),first_money_described=len(desc),first_money_before_iteration=len(old),kinds=dict(Counter("торговля" if x["kind"].startswith("торговля") else x["kind"] for x in desc)),own_words=sum("слова" in x["level"] or "слов" in x["level"] for x in desc),primary_documents=0,loans_mentioned=sum(bool(x["loan"]) for x in R),note="Описания в основном даны самими участниками. Частота торговли говорит о том, что они рассказывают, а не о том, откуда взялось всё состояние.")
def former_assets():
    R=[dict(name=a,asset=b,event=c,date=d or None,to=e,buyer_in_lists=f,source_ids=s.split(),explains_exit=x) for a,b,c,d,e,f,s,x in ASSETS8];k=[r for r in R if r["to"]];return R,dict(people=len({r["name"] for r in R}),assets=len(R),with_known_recipient=len(k),to_list_members=sum(bool(r["buyer_in_lists"]) for r in k),explained=[dict(name=n,likely_reason=a,basis=b) for n,(a,b) in EXIT8.items()],note="Это объяснение по судьбе активов. Сам рейтинг этих причин не называл, поэтому поле reason в former_participants не изменено.")
def listed_2012():
    D=json.load(open(f"{DATA}/derived_2012.json"));S=set(D["listed_and_present_later"]);b={can(n) for n in ANNUAL[2013]};return dict(of_2013_in_2012=len(b&S),entered_2013=sorted(b-S),earlier_than_panel=sorted(n for n in S if FIRST[n]>2013),in_2012_not_2013=len(S-b)+D["listed_and_never_again"],note="Имена тех, кто больше не появлялся, и оценки 2012 года не публикуются")
def manifest():
    """Ссылка, число строк, сумма и контрольная сумма каждого рейтинга: так проверяют локальную копию."""
    import hashlib
    from annual_panel import ROWS,LIST_SOURCES
    D=json.load(open(f"{DATA}/derived_2012.json"));out=[dict(year=2012,url=LIST_SOURCES[2012][2],rows=D["rows"],total_usd_m=D["total_usd_m"],sha256=D["sha256_of_normalised_rows"],rows_published=False)]
    for y in YRS:
        q=[r for r in ROWS if r["year"]==y];out.append(dict(year=y,url=LIST_SOURCES[y][2] or None,rows=len(q),total_usd_m=round(sum(r["usd_m"] for r in q),1),sha256=hashlib.sha256("\n".join(f'{r["position"]}|{r["printed_name"] or r["name"]}|{r["usd_m"]:g}' for r in q).encode()).hexdigest(),rows_published=True))
    save("forbes_manifest",out)
from stage7_tables import TABLES
def main():
    save("concentration_by_year",yearly());save("turnover_by_year",turnover());save("group_stability",group_stability());Y=person_years();save("exit_models",models(Y)+[dict(x,model="2013 → 2026: "+x["model"]) for x in cohort_2013()]);save("exit_by_size",mechanical(Y));save("comparison",comparison())
    a,s=akims();save("akims",a);save("akims_summary",s);o,s=origins();save("capital_first_money",o);save("capital_first_money_summary",s);f,s=former_assets();save("former_assets",f);save("former_assets_summary",s);save("listed_2012",listed_2012())
    save("education_additions",[dict(name=n,institution=i,year=y,source_ids=[q]) for n,i,y,q in EDU8]);save("global_forbes_fragments",[dict(year=y,name=n,usd_m=v,source_ids=[q]) for y,n,v,q in GLOBAL8]);save("sources_v7",[dict(id=k,**v) for k,v in SRC8.items()]);manifest()
    save("data_dictionary_v7",[dict(table=t,meaning=m,rows=len(L(t)),fields=sorted({k for r in L(t) for k in r}) if isinstance(L(t),list) else sorted(L(t))) for t,m in TABLES.items() if t!="data_dictionary_v7"])
if __name__=="__main__": main();print("этап 8 готов")
