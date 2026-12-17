"""Этап 5: группы при разных определениях, независимые признаки новичков, траектории, расширенный реестр должностей, история активов, реестр утверждений."""
from stage4 import *
from statistics import median
from sources5 import SRC5, OFF5, SNAP_2018, SNAP_2022, GOV_2021, CAPITAL, ASSETS, CASES, CLAIMS
SRC.update({k:v for k,v in SRC5.items() if k not in SRC})
ACCESSED = "2026-12-17"
LISTS = sorted(PANEL); can = lambda n: SUCCESSOR.get(n,n)
top = lambda y,k=50: [(can(n),v[0]) for n,v in list(PANEL[y].items())[:k]]
PLUS = set(PEOPLE)|{can(n) for y in PANEL for n in PANEL[y]}
# ---------- 1. группы
def clusters(y, rule):
    """Группы людей к году y. Совладение: два человека держат долю одной компании в один год."""
    G = nx.Graph(); G.add_nodes_from(PLUS); own = {}
    for e in E_:
        if e["layer"] in ("kin","marriage") and active(e,y,"documented" if rule!="накопленное совладение" else "cumulative"):
            if e["source"] in PLUS and e["target"] in PLUS: G.add_edge(e["source"],e["target"])
    M = {"родство":None,"родство и совладение: документ":"documented","родство и совладение: интерполяция":"interpolated","родство и совладение: верхняя граница":"possible","накопленное совладение":"cumulative"}[rule]
    if M:
        for e in E_:
            if e["layer"]=="own" and e["source"] in PLUS and active(e,y,M): own.setdefault(e["target"],set()).add(e["source"])
        for s in own.values(): G.add_edges_from(combinations(sorted(s),2))
    out = {}
    for c in nx.connected_components(G):
        for n in c: out[n] = frozenset(c)
    for a,b in SUCCESSOR.items(): out.setdefault(b,out.get(a))
    return out
# ручной вариант с датами: группа меняется, когда источник называет дату
def dyn(n, y):
    if n in ("А. Есім","Есенов"): return "Есенов и Есім" if y<=2020 else n           # развод в 2020 году
    if n in ("Ю. Цхай","Я. Цхай"): return "Цхай"
    if n=="Лаврентьев": return "Лаврентьев" if y>=2023 else "Allur"                 # Ю. Цхай вышел из Allur в 2023 году
    if n=="Софья Сарсенова": return "Сарсеновы"
    if n=="Амирханов": return "ЦАТЭК" if y<=2018 else n                              # продал долю в 2018 году
    if n in ("Огай",): return "Казахмыс / KAZ Minerals"
    return grp(n)
CONTESTED = {"Татишев, Копбаев, Нуржанов — к прежнему БТА":["Татишев","Копбаев","Нуржанов"],"Лаврентьев — к Цхаю и Каспийскому банку":["Лаврентьев"],"Абулгазины — к Кулибаевым":["Абулгазины"],"Карибжанов — к Казкоммерцбанку":["Карибжанов"],"Гарбер — к «Астана-Холдингу»":["Гарбер"],"Джуманбаев — преемник актива Кулибаева":["Джуманбаев"],"Артыкбаев — преемник «Казахмыса»":["Артыкбаев"]}
ADD_OK = {"Огай — отдельно от Казахмыса":["Огай"],"А. Есім — отдельно от Есенова":["А. Есім"],"Исабаев, Омаров — отдельно от Рахимбаева":["Исабаев","Омаров"],"Аблазимов — отдельно от Идрисова":["Аблазимов"],"А. Утемуратов — отдельно":["А. Утемуратов"],"Каныбековы, В. Ли — отдельно":["Каныбековы","В. Ли"]}
def continuity(a, b, gid_a, gid_b, k=50):
    """Доля первых k года b, чья группа была в первых k года a."""
    A,B = top(a,k),top(b,k); old = {gid_a(n) for n,_ in A}; T = sum(v for _,v in B); S = [(n,v) for n,v in B if gid_b(n) in old]
    g = {gid_b(n) for n,_ in B}; return dict(start=a,end=b,people_kept=len(S),people=len(B),capital_kept=round(sum(v for _,v in S)/T,4),groups_start=len(old),groups_end=len(g),groups_kept=len(g&old))
def group_definitions():
    out=[]
    for a,b in combinations(LISTS,2):
        A,B = top(a),top(b); pa = {n for n,_ in A}; T = sum(v for _,v in B)
        add = lambda nm,S,extra={}: out.append(dict(definition=nm,start=a,end=b,people_kept=len(S),capital_kept=round(sum(v for _,v in S)/T,4),added=[n for n,_ in S if n not in pa],**extra))
        add("каждый участник сам по себе",[x for x in B if x[0] in pa])
        for r in ("родство","родство и совладение: документ","родство и совладение: интерполяция","родство и совладение: верхняя граница","накопленное совладение"):
            ca,cb = clusters(a,r),clusters(b,r); old = {n for n,_ in A}; add(r,[x for x in B if x[0] in old or cb.get(x[0],frozenset())&old or any(x[0] in ca.get(o,()) for o in old)])
        for nm,g in (("вручную, как в v4",lambda n,y:grp(n)),("вручную, с датами разделов",dyn)):
            c = continuity(a,b,lambda n:g(n,a),lambda n:g(n,b)); add(nm,[x for x in B if g(x[0],b) in {g(n,a) for n in pa}],dict(groups_start=c["groups_start"],groups_kept=c["groups_kept"],groups_end=c["groups_end"]))
        # преемственность по активу: владеет активом, которым раньше владел участник прежнего списка
        own = lambda n:{e["target"]:e["start"] for e in E_ if e["source"]==n and e["layer"]=="own"}; oa = {}
        for n in pa:
            for t,s in own(n).items(): oa.setdefault(t,[]).append((n,s))
        add("преемственность актива",[x for x in B if x[0] in pa or any(m!=x[0] and s<=st for t,st in own(x[0]).items() if st<=b for m,s in oa.get(t,[]))])
    return out
def contested_range(a=2013, b=2026, k=50):
    """Все сочетания спорных решений: 7 возможных присоединений и 6 возможных отделений."""
    A,B = top(a,k),top(b,k); pa = {n for n,_ in A}; T = sum(v for _,v in B); W_ = dict(B); base = {n for n in W_ if grp(n) in {grp(m) for m in pa}}; opts=[]
    for nm,L in CONTESTED.items(): opts.append((nm,sum(W_.get(n,0) for n in L if n not in base)/T,"присоединить"))
    for nm,L in ADD_OK.items(): opts.append((nm,-sum(W_.get(n,0) for n in L if n in base and n not in pa)/T,"отделить"))
    b0 = sum(W_[n] for n in base)/T; v = sorted(b0+sum(o[1] for i,o in enumerate(opts) if m>>i&1) for m in range(1<<len(opts)))
    return dict(base=round(b0,4),lowest=round(v[0],4),highest=round(v[-1],4),combinations=len(v),median=round(v[len(v)//2],4),options=[dict(option=n,kind=k_,change=round(d,4)) for n,d,k_ in opts])
def group_years():
    """Состав групп по годам 2013–2026: родство и совладение с интерполяцией. Вместе с ними — ручные группы с датами."""
    ever = [n for n in PLUS if any(can(m)==n for y in PANEL for m in PANEL[y])]; out=[]
    for y in range(2013,2027):
        c = clusters(y,"родство и совладение: интерполяция")
        for n in sorted(ever):
            m = sorted(x for x in c.get(n,[n]) if x in ever); out.append(dict(year=y,name=n,cluster="; ".join(m) if len(m)>1 else n,cluster_size=len(m),manual_group=dyn(n,y)))
    return out
GEV = [("2013","смена владельца","АТФ Банк: UniCredit → Есенов","FATF"),("2014","поглощение","БТА Банк: государство → Казкоммерцбанк и Ракишев","FSUB"),("2014","разделение","Казахмыс делится: KAZ Minerals остаётся публичной, «Корпорация Казахмыс» уходит к Вл. Киму и Огаю","WKAZ"),("2015","наследование","Н. Каппаров умер; в списке 2020 года его долю представляет Каппарова","F20"),("2016","объединение","Нурбанк: Софья Сарсенова → Сарсеновы","FSAR"),("2017","распад","Казкоммерцбанк: Ракишев → Halyk Bank; прежние владельцы выпали из списков","AIRK FKKB"),("2017","смена владельца","Bank RBK: Идрисов и Аблазимов → Вл. Ким","FRBK"),("2018","выход партнёра","ЦАТЭК: Амирханов → Клебанов и С. Кан","CAP18"),("2020","раздел","Развод Есенова и А. Есім; доля в Казфосфате разделена","FESI"),("2020","менеджер стал собственником","Огай — совладелец «Корпорации Казахмыс»","FN25 F20"),("2021","смена владельца","Казфосфат: Есенов и А. Есім → Вл. Ким","FESI"),("2023","выход партнёра","Allur: Ю. Цхай → Лаврентьев, 16,52%","FLAV"),("2025","смена владельца","Jusan Bank: Есенов → Вяч. Ким","KAPAC"),("2025","смена владельца","«Корпорация Казахмыс»: Вл. Ким и Огай → Артыкбаев","KAPKC"),("2026","вход партнёра","ERG: Муталип покупает долю","F26")]
def group_events(): return [dict(year=int(y),kind=k,event=t,source_ids=[s for s in q.split() if s in SRC]) for y,k,t,q in GEV]
def managers_to_owners():
    out=[]
    for m in E_:
        if m["layer"]!="mgmt" or m["role"]=="past": continue
        for o in E_:
            if o["layer"]=="own" and o["source"]==m["source"] and o["target"]==m["target"] and m["start"]<o["start"]: out.append(dict(name=m["source"],company=m["target"],managed_from=m["start"],owned_from=o["event_date"] or o["start"],owner_date_basis="событие" if o["start_basis"]=="event" else "первое упоминание, начало могло быть раньше",edge_ids=[m["id"],o["id"]],source_ids=sorted(set(m["sources"]+o["sources"]))))
    out.append(dict(name="Огай",company="Казахмыс",managed_from=None,owned_from=2011,owner_date_basis="первое упоминание, начало могло быть раньше",edge_ids=["E075"],source_ids=["HK11","ULKM"]))   # год назначения директором в прочитанном тексте не найден
    return out
# ---------- 2. независимые признаки новых участников
ORIG_B = {"Турлов":("другая страна","Брокерский бизнес начат в России в 2008 году, в Казахстане — с 2012–2013 годов","LNT26 SECK16"),"Томский":("другая страна","Якутск, 2012–2013 годы","KRST25 FTOM25")}
KZ_B = {"Лаврентьев":"FLAV","Огай":"HK11","Артыкбаев":"FN25","Муталип":"FN26","Абулгазины":"F20","Татишев":"F20","Гарбер":"TIM18 F20","Карибжанов":"TNKAR","Исабаев":"FBI","Омаров":"FBI","Копбаев":"F20","Нуржанов":"F20","А. Утемуратов":"KATF07","А. Есім":"FESI","Я. Цхай":"CZC","Ю. Цхай":"KCSB04 SPT","Аблазимов":"F13 F15","В. Ли":"F26","Каныбековы":"F20","Жуман":"FN24","Денисов":"F26","Сытник":"F26 FN26","А. Байтасов":"WABA","Дериглазов":"F26","Итемгенов":"F26","Джуманбаев":"F20","Сейсембаевы":"F26"}
OLD13 = {can(n) for n in PANEL[2013]}|{"Н. Каппаров"}
# связь с участником прежнего списка возникла до входа в рейтинг, но позже даты, на которую крупный капитал уже подтверждён документом
CAPITAL_BEFORE_TIE = {"Турлов":(2019,"В декабре 2019 года пакет Турлова в Freedom Holding стоил около $610 млн по биржевой цене (расчёт ветки research/turlov), до сделки с Утемуратовым","SEC8K20")}
def tie_years(n):
    """Самая ранняя связь с участником списка 2013 года: (год, вид, с кем, дата известна?). Совпадения и учёба не считаются."""
    T=[]
    for e in E_:
        if n not in (e["source"],e["target"]) or e["derived"]: continue
        o = e["target"] if e["source"]==n else e["source"]
        if e["layer"] in ("kin","marriage") and o in OLD13: T.append((e["start"] if e["layer"]=="marriage" else 0,"родство или брак",o,True,e["id"]))
        if e["layer"]=="group" and o in OLD13: T.append((e["start"],"учебная группа",o,False,e["id"]))
    mine = [e for e in E_ if e["source"]==n and e["layer"] in ("own","mgmt") and e["role"]!="past"]
    for e in mine:
        for q in E_:
            if q["source"] in OLD13 and q["source"]!=n and q["layer"] in ("own","mgmt") and q["target"]==e["target"] and q["role"]!="past":
                ys = [y for y in YEARS if active(e,y,"interpolated") and active(q,y,"interpolated")]
                if ys: T.append((ys[0],"общая компания: "+e["target"],q["source"],(e if e["start"]>=q["start"] else q)["start_basis"]=="event",e["id"]+" "+q["id"]))
    for asset,s,b,d,x,_ in TRANSFERS:
        if n in (s,b) and (b if s==n else s) in OLD13: T.append((int(d[:4]),"сделка: "+asset,b if s==n else s,True,""))
    return sorted(T,key=lambda t:t[0])
def newcomer_features():
    out=[]
    for x in newcomers():
        n = x["name"]; Y = x["first_listed"]; T = tie_years(n); kin = [t for t in T if t[1]=="родство или брак"]
        # до входа: дата известна и раньше, либо связь уже названа источником до года входа
        before = [t for t in T if t[0]<Y]; same = [t for t in T if t[0]>=Y and not t[3]]; after = [t for t in T if t[0]>=Y and t[3]]
        off = [e for e in E_ if e["source"]==n and e["layer"]=="office" and e["role"]!="past" and e["start"]<Y]; kinst = [o for e in E_ if e["layer"]=="kin" and n in (e["source"],e["target"]) for o in [e["target"] if e["source"]==n else e["source"]] if any(q["source"]==o and q["layer"]=="office" for q in E_)]
        man = [e for e in E_ if e["source"]==n and e["layer"]=="mgmt" and e["role"]!="past" and e["start"]<Y]
        b = ORIG_B.get(n) or (("Казахстан","По первому активу, названному источником",KZ_B[n]) if n in KZ_B else ("не установлено","","F26")); c = CAPITAL.get(n)
        out.append(dict(name=n,first_listed=Y,first_listed_in_four_lists=x["first_listed_in_four_lists"],usd_m=x["usd_m"],rank_2026=x["rank_2026"],in_top50_2026=x["in_top50_2026"],age_at_entry=(Y-BIRTH[n]) if n in BIRTH else None,
            business_origin=b[0],business_origin_note=b[1],capital_origin=c[0] if c else "не установлено",capital_level=c[1] if c else "нет сведений",
            tie_before=("да" if before else "время неизвестно" if same else "не найдена"),tie_before_detail="; ".join(f"{t[1]}, {t[2]}"+(f", {t[0]}" if t[0] else "") for t in before[:3]) or "; ".join(f"{t[1]}, {t[2]}, впервые видна в {t[0]}" for t in same[:2]),
            tie_at_capital_formation="не найдена" if n in ("Турлов","Томский") else "не проверяется: первоначальный капитал неизвестен" if not c else "родство" if kin else "не проверена",
            capital_before_tie=CAPITAL_BEFORE_TIE[n][1] if n in CAPITAL_BEFORE_TIE and before and min(t[0] for t in before)>CAPITAL_BEFORE_TIE[n][0] else "",
            tie_after="да" if after else "не найдена",tie_after_detail="; ".join(f"{t[1]}, {t[2]}, {t[0]}" for t in after[:3]),
            kin_in_list_2013="да" if kin else "не найдено",inherited="не найдено",relocated="да" if n=="Томский" else "частично: бизнес начат в России, основной рынок стал казахстанским" if n=="Турлов" else "не найдено",
            state_post_before="да" if off else "не найдено",state_kin="да" if kinst else "не найдено",manager_before="да" if man else "не найдено",manager_detail="; ".join(f'{e["target"]}, {e["start"]}' for e in man),source_ids=sorted(set(x["source_ids"])|set(b[2].split())|set(c[4].split() if c else []))))
    return out
def newcomer_matrix(F_):
    f = lambda q:dict(people=len(q),in_top50=sum(x["in_top50_2026"] for x in q),usd_m=sum(x["usd_m"] for x in q)); R=[]
    for k,t in (("business_origin","Где начат бизнес"),("capital_level","Известен ли первоначальный капитал"),("tie_before","Связь со списком 2013 года до входа"),("tie_after","Новая связь после входа"),("kin_in_list_2013","Родня в списке 2013 года"),("state_post_before","Госдолжность до входа"),("state_kin","Родня на госдолжности"),("manager_before","Руководил компанией до входа"),("inherited","Наследование"),("relocated","Перенос бизнеса")):
        for v in sorted({x[k] for x in F_}): R.append(dict(feature=t,value=v,**f([x for x in F_ if x[k]==v])))
    return R
def renewal(F_, k=50):
    """Главный расчёт: из чего состоит капитал первых k строк 2026 года. Классы взаимоисключающие, порядок — по силе свидетельства о преемственности."""
    f = {x["name"]:x for x in F_}; B = top(2026,k); T = sum(v for _,v in B); R = {}
    for n,v in B:
        x = f.get(n)
        c = "1. был в списке 2013 года" if not x else "3. новый, связь до входа, но уже при крупном капитале" if x["capital_before_tie"] else "2. новый, связь с прежним списком до входа" if x["tie_before"]=="да" else "4. новый, время связи неизвестно" if x["tie_before"]=="время неизвестно" else "5. новый, связь появилась после входа" if x["tie_after"]=="да" else "6. новый, связь не найдена, капитал описан" if x["capital_level"]!="нет сведений" else "7. новый, связь не найдена, капитал не описан"
        R.setdefault(c,[]).append((n,v))
    return [dict(depth=k,status=c,people=len(q),capital_share=round(sum(v for _,v in q)/T,4),names=[n for n,_ in q]) for c,q in sorted(R.items())]
def independence_bounds(F_):
    """Границы вместо прежней категории v4 «новый предприниматель». Независимость не доказана ни в одной строке: это капитал, для которого связи не найдены."""
    no = [x for x in F_ if x["tie_before"]=="не найдена"]; kn = [x for x in no if x["capital_level"]!="нет сведений"]; late = [x for x in F_ if x["capital_before_tie"]]
    r = lambda nm,q,t: dict(bound=nm,people=len(q),usd_m=round(sum(x["usd_m"] for x in q)),names=[x["name"] for x in q],note=t)
    return [r("нижняя",kn,"Связь до входа не найдена, происхождение капитала описано источником"),r("верхняя",no,"Связь до входа не найдена; у большинства происхождение капитала неизвестно, поэтому независимость не установлена"),r("верхняя и случаи, где связь появилась уже при крупном капитале",no+late,"Добавлен Турлов")]
# ---------- 4. школы
def school_pairs():
    """Общий актив засчитывается как совместный только при пересечении сроков. Уровень берётся из ownership_relations."""
    rel = {}
    for r in ownership_pairs(): rel.setdefault(frozenset((r["a"],r["b"])),[]).append(r)
    S = {e["source"]:e for e in E_ if e["layer"]=="school"}; U = {EDGES[i]["source"]:EDGES[i] for i in INST()["КазГУ"]}; out=[]
    for nm,G in (("РФМШ",S),("КазГУ",U)):
        for a,b in combinations(sorted(G),2):
            ya,yb = G[a]["study_to"],G[b]["study_to"]; R = rel.get(frozenset((a,b)),[]); pick = lambda *k:[r["asset"] for r in R if r["relation"] in k]
            serv = [e["fact"].split(":")[0] for e in E_ if e["layer"]=="coserv" and {e["source"],e["target"]}=={a,b}]; al = lambda n:{e["target"] for e in E_ if e["source"]==n and e["layer"]=="alumni"}
            j,ji,sq = pick("simultaneous_direct"),pick("simultaneous_interpolated"),pick("successive","transfer"); com = sorted(set(j+ji+serv)); com = ["Акцепт и Lancaster" if c in ("Акцепт","Lancaster Group") else "госкомпании нефтяного сектора и «Самрук-Казына»" if c in ("КазМунайГаз","Казахойл","КазТрансОйл","Самрук-Қазына") else c for c in com]
            out.append(dict(institution=nm,a=a,b=b,cohort="одна параллель" if ya and ya==yb else "разные годы" if ya and yb else "год неизвестен",joint_ownership=j,joint_ownership_interpolated=ji,successive_ownership=sq,undetermined_ownership=pick("undetermined"),joint_service=sorted(set(serv)),associations=sorted(al(a)&al(b)),communities=sorted(set(com))))
    return out
def school_summary(P_):
    out=[]
    for nm in ("РФМШ","КазГУ"):
        for c in ("одна параллель","разные годы","год неизвестен"):
            q = [x for x in P_ if x["institution"]==nm and x["cohort"]==c]
            if not q: continue
            hit = [x for x in q if x["joint_ownership"] or x["joint_ownership_interpolated"] or x["joint_service"]]; com = {}
            for x in hit:
                for k in x["communities"]: com.setdefault(k,[]).append(f'{x["a"]}–{x["b"]}')
            out.append(dict(institution=nm,cohort=c,pairs=len(q),joint_ownership=sum(bool(x["joint_ownership"]) for x in q),joint_ownership_interpolated=sum(bool(x["joint_ownership_interpolated"]) and not x["joint_ownership"] for x in q),successive_only=sum(bool(x["successive_ownership"]) and not(x["joint_ownership"] or x["joint_ownership_interpolated"]) for x in q),joint_service=sum(bool(x["joint_service"]) for x in q),any_joint=len(hit),independent_communities=len(com),communities=[dict(name=k,pairs=v) for k,v in com.items()],
                any_joint_without_largest_community=min([sum(set(x["communities"])!={k} for x in hit) for k in com],default=0)))
    return out
# ---------- 5. карьерные траектории
def careers():
    """Эпизоды по порядку. Переход — смена сектора между соседними по времени эпизодами; наложение отмечается отдельно."""
    SOE = {"Казатомпром","Самрук-Қазына","КазМунайГаз","Казахойл","КазТрансОйл","Продкорпорация"}; out=[]
    for n in sorted({e["source"] for e in E_ if e["layer"]=="office"}):
        ep=[]
        for e in E_:
            if e["source"]!=n or e["layer"] not in ("office","own","mgmt") or e["role"]=="past" or e["target"]=="ПНХЗ" and False: continue
            ep.append(dict(sector="госкомпания" if e["target"] in SOE else "государство" if e["layer"]=="office" else "бизнес",role={"office":"должность","own":"собственник","mgmt":"управленец"}[e["layer"]],place=e["target"],start=e["start"],start_known=e["start_basis"]=="event",end=e["end"] if e["end"] and not e.get("capped") else None,last_seen=e["last_confirmed"],edge_id=e["id"]))
        ep.sort(key=lambda x:(x["start"],x["end"] or x["last_seen"])); 
        if len({x["sector"] for x in ep})<2: continue
        steps=[]; hi=lambda x:x["end"] or x["last_seen"]
        blocks=[]   # соседние эпизоды одного сектора сливаются
        for x in ep:
            if blocks and blocks[-1]["sector"]==x["sector"]: blocks[-1]["end"]=max(blocks[-1]["end"],hi(x)); blocks[-1]["places"].append(x["place"]); blocks[-1]["certain_end"]&=x["end"] is not None
            else: blocks.append(dict(sector=x["sector"],start=x["start"],start_known=x["start_known"],end=hi(x),certain_end=x["end"] is not None,places=[x["place"]]))
        for p,q in zip(blocks,blocks[1:]):
            k = "порядок не установлен" if not q["start_known"] else "совмещение" if q["start"]<p["end"] else "переход"
            steps.append(dict(from_sector=p["sector"],to_sector=q["sector"],kind=k,year=q["start"],gap=max(0,q["start"]-p["end"])))
        out.append(dict(name=n,episodes=ep,path=" → ".join(f'{b["sector"]} ({b["start"]}–{b["end"]})' for b in blocks),steps=steps))
    return out
def career_summary(K):
    c = Counter_((s["from_sector"]+" → "+s["to_sector"],s["kind"]) for k in K for s in k["steps"]); who = {}
    for k in K:
        for s in k["steps"]: who.setdefault((s["from_sector"]+" → "+s["to_sector"],s["kind"]),set()).add(k["name"])
    return [dict(step=a,kind=b,count=v,people=len(who[a,b]),names=sorted(who[a,b])) for (a,b),v in sorted(c.items(),key=lambda t:(t[0][1]!="переход",-t[1]))]
from collections import Counter as Counter_
# ---------- 6. должности
def officials5():
    R = officials(); seen = {(r["person"],r["office"].split(",")[0],r["start"][:4]) for r in R}; ids = {"Досаев Ерболат":"Е. Досаев","Сагинтаев Бакытжан":"Сагинтаев","Мамин Аскар":"Мамин","Смаилов Алихан":"Смаилов","Султанов Бахыт":"Султанов","Шукеев Умирзак":"Шукеев","Ахметов Даниал":"Д. Ахметов","Мынбаев Сауат":"С. Мынбаев","Жамаубаев Ерулан":"Жамаубаев","Байбек Бауыржан":"Байбек"}
    for p,o,org,a,b,st,q,nt in OFF5:
        p = ids.get(p,p)
        if any(r["person"]==p and (r["start"] or "")[:4]==(a or "")[:4] and a and (r["organisation"]==org or o==r["office"]) for r in R): continue
        R.append(dict(person=p,office=o,organisation=org,start=a,end=b,status=st,edge_id=None,source_ids=q.split(),note=nt))
    return sorted(R,key=lambda r:(r["person"],r["start"] or "9999"))
def admin_renewal(O):
    """Срезы: кто из состава был виден в реестре должностей раньше. «Не найден раньше» не доказывает, что человек новый."""
    out=[]; nm = lambda s:{"Досаев Ерболат":"Е. Досаев","Султанов Бахыт":"Султанов","Ахметов Даниал":"Д. Ахметов","Мамин Аскар":"Мамин","Смаилов Алихан":"Смаилов","Жамаубаев Ерулан":"Жамаубаев"}.get(s,s)
    for t,L,y in (("Акимы 17 регионов, сентябрь 2018",SNAP_2018,2018),("Правительство, январь 2021",GOV_2021,2021),("Акимы 20 регионов, декабрь 2022",SNAP_2022,2022)):
        rows=[]
        for x in L:
            p = nm(x[1]); lim = "2019-02-25" if y==2021 else str(y); when = lambda r: r["start"] or ("2018-09" if "NAK18" in r["source_ids"] else "2021-01" if "INF21" in r["source_ids"] else None)
            # другой пост или прежний состав правительства: сам срез не считается
            prev = sorted({f'{r["office"]}, {r["organisation"]}' for r in O if r["person"]==p and when(r) and when(r)<lim and r["organisation"]!=x[0] and r["source_ids"]!=(["INF21"] if y==2021 else None)}); same = any(r["person"]==p and r["organisation"]==x[0] and r["source_ids"]==["NAK18"] for r in O) if y==2022 else False
            rows.append(dict(person=p,post=x[0],earlier=prev,same_post_2018=same))
        out.append(dict(snapshot=t,posts=len(rows),seen_earlier=sum(bool(r["earlier"]) for r in rows),rows=rows))
    a = {nm(x[1]) for x in SNAP_2018}; b = {nm(x[1]) for x in SNAP_2022}; return dict(snapshots=out,akims_2018_2022=dict(posts_2018=len(a),posts_2022=len(b),same_people=sorted(a&b)))
# ---------- 9. чувствительность
def broker_definitions(y=2026):
    """Посредничество четырьмя способами. Берутся люди из рейтинга и вне его."""
    out={}; 
    for m in ("documented","possible","cumulative"):
        pr = pairs(select(y,m,SCEN["econ"][1])); G = nx.Graph(); G.add_edges_from(pr); bt = nx.betweenness_centrality(G); P_ = [n for n in G if n in PEOPLE]; art = set(nx.articulation_points(G)); cl = nx.closeness_centrality(G); rm = {n:(lambda x:x["pairs_before"]-x["pairs_after"])(removal(pr,n)) for n in P_}
        D = {"доля кратчайших путей":{n:bt[n] for n in P_},"число связей":{n:G.degree(n) for n in P_},"потерянные пары при удалении":rm,"близость ко всем":{n:cl[n] for n in P_}}; T = {k:[n for n in sorted(v,key=lambda n:(-v[n],n)) if v[n]>0][:10] for k,v in D.items()}; K = list(D)
        out[m] = dict(top10=T,overlap=[dict(a=a,b=b,common=len(set(T[a])&set(T[b])),rank_correlation=round(spear([D[a][n] for n in P_],[D[b][n] for n in P_]),3)) for a,b in combinations(K,2)],in_all=sorted(set.intersection(*map(set,T.values()))),in_any=len(set.union(*map(set,T.values()))),cut_people=sorted(n for n in P_ if n in art))
    return out
def political_definitions():
    """Расчёт версии 6. Использует связи за весь период, поэтому для прогноза 2013 → 2026 непригоден: см. stage7.political_timing."""
    off = {e["source"] for e in E_ if e["layer"]=="office"}; SOE = {"Казатомпром","Самрук-Қазына","КазМунайГаз","Казахойл","КазТрансОйл","Продкорпорация"}; strict = {e["source"] for e in E_ if e["layer"]=="office" and e["target"] not in SOE}
    kin = lambda S:S|{o for e in E_ if e["layer"] in ("kin","marriage") for s,o in ((e["source"],e["target"]),(e["target"],e["source"])) if s in S}; co = lambda S:S|{e["source"] for e in E_ if e["layer"] in ("own","mgmt") for q in E_ if q["source"] in S and q["source"]!=e["source"] and q["target"]==e["target"] and q["layer"] in ("own","mgmt") and max(e["start"],q["start"])<=min(e["last_confirmed"],q["last_confirmed"])}
    st = {e["source"] for e in E_ if e["layer"] in ("priv","aid","procure")}|{n for n in RANK if resources_state(n)}
    D = [("своя должность в органах власти",strict),("плюс госкомпании",off),("плюс родня и супруги",kin(off)),("плюс совладельцы и коллеги",co(kin(off))),("плюс приватизация, помощь и заказы",co(kin(off))|st)]; out=[]; B13 = list(PANEL[2013])[:50]; fin = {can(n) for n in list(PANEL[2026])[:50]}
    for k,S in D:
        q = [n for n in RANK if n in S]; a = [n for n in B13 if n in S]; z = [n for n in B13 if n not in S]; f = lambda L:sum(can(n) in fin for n in L)
        out.append(dict(definition=k,people_2026=len(q),capital_share_2026=round(sum(W[n] for n in q)/TOTAL,4),linked_2013=len(a),linked_stayed=f(a),unlinked_2013=len(z),unlinked_stayed=f(z),p_two_sided=round(fisher(f(a),len(a)-f(a),f(z),len(z)-f(z)),4)))
    return out
def fisher(a,b,c,d):
    n=a+b+c+d; r=a+b; k=a+c; pr=lambda x:math.comb(r,x)*math.comb(n-r,k-x)/math.comb(n,k); p0=pr(a); return min(1,sum(pr(x) for x in range(max(0,k-(n-r)),min(r,k)+1) if pr(x)<=p0*(1+1e-9)))
def resources_state(n):
    r = RES_.get(n); return bool(r and (r["state_privatisation"]+r["state_transfers"]+r["state_orders"]+r["state_aid_direct"]+r["state_aid_to_own_assets"]))
RES_ = {r["node"]:r for r in resources()}
def capital_coverage():
    K = {"документ":0,"со слов участника или его биографии":0,"деловая пресса":0,"спорные сведения":0}; rows=[]
    for n in RANK:
        c = CAPITAL.get(n); rows.append(dict(name=n,usd_m=W[n],initial_capital=c[0] if c else "не установлено",level=c[1] if c else "нет сведений",period=c[2] if c else "",what_is_missing=c[3] if c else "Источник первоначального капитала не найден",source_ids=c[4].split() if c else []))
    lv = {}; [lv.setdefault(r["level"],[]).append(r) for r in rows]
    return rows,[dict(level=k,people=len(v),capital_share=round(sum(r["usd_m"] for r in v)/TOTAL,4),names=[r["name"] for r in v][:20]) for k,v in sorted(lv.items(),key=lambda t:-sum(r["usd_m"] for r in t[1]))]
COVERAGE5 = [("Премьер-министры","1991–2026","сплошной","WPM"),("Руководители Нацбанка","1992–2026","сплошной, только годы","WNB"),("Министры финансов","1991–2026","сплошной","WMF"),("Руководители «Самрук-Казыны»","2008–2026","сплошной","WSK ULSK"),("Руководители «Казахстан темир жолы»","1998–2025","почти сплошной: нет 2016–2018 годов и даты назначения нынешнего руководителя","SPIK KSAFF INMYN WSAUR"),("Руководители Казатомпрома","1996–2015","сплошной до 2015 года","WKAP"),("Правительство","1991–1994","сплошной","WTER"),("Правительство","2016–2019","почти сплошной: у большинства нет даты окончания","NSAG"),("Правительство","18 января 2021 года","полный срез, 23 поста","INF21"),("Акимы 17 регионов","сентябрь 2018 года","полный срез без дат назначения","NAK18"),("Акимы 20 регионов","декабрь 2022 года","полный срез","TAK22"),("Акимы Алматы","1992–2026","пропуск 2015–2022 закрыт одним срезом: Байбек, 2018 год","WAKA AIRA KAPDO NAK18"),("Правительства","1994–2016, 2019–2020, 2021–2026","не собрано: таблицы страниц пусты",""),("Акимы регионов","остальные годы","не собрано",""),("Заместители министров","1991–2026","только отдельные записи",""),("Руководители КазМунайГаза","1997–2026","отдельные записи, сплошной только 2013–2018","WKMG INMYN"),("Руководители банков","1991–2026","отдельные записи из меморандумов KASE","KH04 KATF07 KCSB04 KKKB06")]
