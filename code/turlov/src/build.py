"""Пересчитывает все таблицы data/turlov из facts.py, sources.py и control/control_inputs.json."""
import json,math,os,csv,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sources import SRC
import facts as X
from paths import DATA,HERE,MAIN
C=json.load(open(HERE+"/control/control_inputs.json"));N="Турлов"
def save(n,v):
    json.dump(v,open(f"{DATA}/{n}.json","w"),ensure_ascii=False,indent=1)
def ev(q): return [dict(source_id=k,**{f:SRC[k][f] for f in ("url","date","place","quote","kind")}) for k in q.split()]
CONF={X.F:"высокая: первичный документ",X.S_:"низкая: заявление заинтересованной стороны",X.R:"средняя: сообщение прессы",X.C:"не оценивается: утверждение истца, спорится",X.U:"не подтверждено",X.I_:"вывод из нескольких источников"}
def r4(x): return round(x,4)
# ---------- финансы
def financials():
    out=[];cum=0
    for y,(rev,ni,a,l,e,ocf,sh,q) in X.FIN.items():
        cum+=ni;cy=y-1;cap=X.CAP.get(cy);own=X.OWN.get(cy)
        out.append(dict(fiscal_year=y,ends=f"{y}-03-31",currency="USD млн",revenue=rev,net_income=ni,cumulative_net_income=round(cum,1),total_assets=a,total_liabilities=l,equity=e,operating_cash_flow=ocf,financing_cash_flow=None,client_assets_off_balance=None,shares_outstanding_m=sh,market_cap_dec_prev_year=cap,price_to_book=r4(cap/e) if cap else None,turlov_share=r4(own) if own else None,free_float_share=r4(1-own) if own else None,trading_volume=None,equity_to_assets=r4(e/a),return_on_equity=r4(ni/e),source_ids=q.split()))
    return out
def lmdi(a,b,f):
    """Точное разложение прироста произведения множителей (логарифмическое среднее)."""
    va=math.prod(a);vb=math.prod(b);L=(vb-va)/math.log(vb/va);return {k:L*math.log(y/x) for k,x,y in zip(f,a,b)}
def decomposition():
    """Стоимость пакета = доля × капитал компании × (капитализация / капитал). Капитализация — декабрь, капитал — следующий март."""
    out=[]
    for c0,c1 in ((2019,2025),(2020,2025),(2019,2020)):
        f0,f1=X.FIN[c0+1],X.FIN[c1+1];E0,E1=f0[4],f1[4];a=(X.OWN[c0],E0,X.CAP[c0]/E0);b=(X.OWN[c1],E1,X.CAP[c1]/E1);D=lmdi(a,b,("доля владения","капитал компании","оценка рынком"))
        ni=sum(X.FIN[y][1] for y in range(c0+2,c1+2));dE=E1-E0;s=min(1,ni/dE);V0,V1=math.prod(a),math.prod(b)
        out.append(dict(window=f"декабрь {c0} — декабрь {c1}",stake_start=round(V0),stake_end=round(V1),growth=round(V1-V0),from_ownership=round(D["доля владения"]),from_equity=round(D["капитал компании"]),of_which_reported_profit=round(D["капитал компании"]*s),of_which_other_equity=round(D["капитал компании"]*(1-s)),from_multiple=round(D["оценка рынком"]),price_to_book_start=round(a[2],2),price_to_book_end=round(b[2],2),equity_growth_x=round(E1/E0,1),cap_growth_x=round(X.CAP[c1]/X.CAP[c0],1),net_income_sum=round(ni,1),equity_change=round(dE,1)))
    return out
def stake():
    L=[dict(date=d,price=p,stake_usd_m=round(X.SHARES*p/1e6),note=n,source_ids=[q]) for d,p,q,n in X.PRICE]; e=X.FIN[2026][4];own=X.SHARES/61.3e6
    return dict(shares=X.SHARES,by_price=L,book_value_of_stake=round(e*own),one_day_loss_2026_12_04=round(X.SHARES*(X.PRICE[1][1]-X.PRICE[2][1])/1e6),forbes=[dict(year=y,usd_m=v,source_ids=[q]) for y,v,q in X.FORBES],market_value_2025_12=round(X.CAP[2025]*X.OWN[2025]),premium_over_book_share=r4(1-e/X.CAP[2025]),free_float_shares_m=round(61.3-X.SHARES/1e6,1),liquid_wealth=None,cash=None,note="Оценка Forbes — расчётная величина. Продать контрольный пакет по биржевой цене нельзя: он вдвое больше всего свободного обращения. Личные деньги Турлова неизвестны.",sec_liability_to_equity=r4(4000/e),sec_note="SEC оценивает незаписанное обязательство почти в $4 млрд. Это утверждение истца; соотношение с капиталом показано только для масштаба, а не как скорректированный капитал.")
# ---------- влияние на основную модель
def gini(v): v=sorted(v);n=len(v);return sum((2*i-n-1)*x for i,x in enumerate(v,1))/(n*sum(v))
def metrics(ex=False):
    W={k:v for k,v in C["all_2026"].items() if not(ex and k==N)};T=sum(W.values());L=sorted(W.values(),reverse=True);return dict(participants=len(W),total_usd_m=round(T),top1=r4(L[0]/T),top5=r4(sum(L[:5])/T),top10=r4(sum(L[:10])/T),hhi=round(sum((x/T)**2 for x in L)*1e4),gini=r4(gini(L)))
def group_kept(mode):
    """Доля капитала первых 50 строк 2026 года у групп и людей списка 2013 года. mode: base, linked, exclude, exclude_refill."""
    A={x["name"] for x in C["list_2013"]}|{"Каппарова"};GA={x["group"] for x in C["list_2013"]};B=C["list_2026"][:50]
    if mode.startswith("exclude"): B=[x for x in C["list_2026"] if x["name"]!=N][:50 if mode=="exclude_refill" else 49]
    T=sum(x["usd_m"] for x in B);g=[x for x in B if x["group"] in GA or(mode=="linked" and x["name"]==N)];p=[x for x in B if x["name"] in A]
    return dict(lines=len(B),capital_usd_m=round(T),groups_kept_usd_m=round(sum(x["usd_m"] for x in g)),groups_kept=r4(sum(x["usd_m"] for x in g)/T),people_kept_usd_m=round(sum(x["usd_m"] for x in p)),people_kept=r4(sum(x["usd_m"] for x in p)/T))
def scenarios():
    NW=C["newcomers"];TN=sum(x["usd_m"] for x in NW);cat={}
    for x in NW: cat[x["category"]]=cat.get(x["category"],0)+x["usd_m"]
    tv=next(x["usd_m"] for x in NW if x["name"]==N);a="новый предприниматель";b="перенёс бизнес из другой страны";out=[]
    def row(nm,c,tot,ex,g,txt): 
        M=metrics(ex);T=M["total_usd_m"];out.append(dict(scenario=nm,meaning=txt,newcomers_usd_m=round(tot),newcomers_share_of_total=r4(tot/T),categories=[dict(category=k,usd_m=round(v),share_of_newcomers=r4(v/tot)) for k,v in sorted(c.items(),key=lambda t:-t[1])],new_independent_usd_m=round(c.get(a,0)),new_independent_share_of_newcomers=r4(c.get(a,0)/tot),new_independent_share_of_total=r4(c.get(a,0)/T),concentration=M,group_stability=g))
    row("Независимый предприниматель",dict(cat),TN,False,group_kept("base"),"Как в v4")
    c=dict(cat);c[a]-=tv;c[b]=c.get(b,0)+tv;row("Импортированный бизнес",c,TN,False,group_kept("base"),"Капитал отнесён к переносу бизнеса из другой страны")
    c=dict(cat);c[a]-=tv;c["новый участник, вошедший в старые сети"]=tv;row("Интегрирован в старые сети",c,TN,False,group_kept("linked"),"Поздние сделки с прежними участниками считаются преемственностью групп. Это верхняя граница")
    c=dict(cat);c[a]-=tv;c["Турлов отдельно"]=tv;row("Отдельная категория",c,TN,False,group_kept("base"),"Ни одна группа не растёт за его счёт")
    c=dict(cat);c[a]-=tv;row("Без Турлова",c,TN-tv,True,group_kept("exclude"),"Исключён из числителей и знаменателей")
    net=[dict(mode=m,with_turlov=r4(v["largest_usd_m"]/C["total_usd_m"]),without_turlov=r4(v["largest_without_turlov_usd_m"]/(C["total_usd_m"]-tv)),turlov_inside=v["turlov_inside"]) for m,v in C["components"].items()]
    IB=json.load(open(MAIN+"/independence_bounds.json"));return dict(control=C["control"],v4_category_note="Столбец «новые независимые» — ручная категория v4 «новый предприниматель». Она не измеряет независимость и оставлена только для сравнения версий.",independence_bounds=[{k:x[k] for k in ("bound","people","usd_m","note")} for x in IB],turlov_usd_m=tv,share_of_total=r4(tv/C["total_usd_m"]),share_of_new_entrepreneurs=r4(tv/cat[a]),scenarios=out,network=net,exclusion_with_refill=group_kept("exclude_refill"),note="Список Forbes — не выборка населения Казахстана. Доли описывают только участников списка.")
def network():
    out=[]
    for a,b,l,s,e,f,c,q in X.EDGES: out.append(dict(source=a,target=b,layer=l,start=s,end=e,phase=X.PH(s),fact=f,claim_class=c,confidence=CONF[c],evidence=ev(q)))
    return out
def build():
    save("timeline",[dict(date=a,event=b,section=c,claim_class=d,confidence=CONF[d],phase=X.PH(int(a[:4])),note=f,evidence=ev(e)) for a,b,c,d,e,f in X.TIMELINE])
    save("ownership",[dict(date=a,company=b,owner=c,percent=d,shares=e,note=g,evidence=ev(f)) for a,b,c,d,e,f,g in X.OWNERSHIP])
    k=("date","target","buyer","seller","seller_beneficiary","stake","price","financing","approvals","result","status","claim_class");save("acquisitions",[dict(zip(k,x[:12]),evidence=ev(x[12])) for x in X.ACQ])
    save("financials",dict(by_year=financials(),decomposition=decomposition(),stake=stake(),related_parties=[dict(fiscal_year=a,fact=b,basis=c,share=e,usd_m=f,evidence=ev(d)) for a,b,c,d,e,f in X.RELATED],missing=X.MISSING_FIN))
    save("network_edges",dict(edges=network(),empty_layers=X.EMPTY_LAYERS));save("hypotheses",[dict(id=a,claim=b,verdict=c,support=d,against=e,gaps=f,alternative=g) for a,b,c,d,e,f,g in X.HYP])
    save("sensitivity_analysis",scenarios());save("state_relations",[dict(topic=a,fact=b,comparison=c,evidence=ev(d) if d else []) for a,b,c,d in X.STATE])
    save("sources",[dict(id=k,**v) for k,v in SRC.items()]);save("conflicts",[dict(topic=a,conflict=b,source_ids=c.split()) for a,b,c in X.CONFLICTS]);save("open_questions",X.GAPS)
if __name__=="__main__":
    build();f=json.load(open(DATA+"/financials.json"));print(json.dumps(f["decomposition"],ensure_ascii=False,indent=0));print(f["stake"]);S=json.load(open(DATA+"/sensitivity_analysis.json"))
    for x in S["scenarios"]: print(x["scenario"],x["newcomers_usd_m"],x["newcomers_share_of_total"],x["new_independent_usd_m"],x["new_independent_share_of_newcomers"],x["concentration"],x["group_stability"])
    print(S["network"],S["exclusion_with_refill"],S["share_of_total"],S["share_of_new_entrepreneurs"])
