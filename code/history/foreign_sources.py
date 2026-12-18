"""Пятый проход, 18.12.2026: семейства зарубежных источников.
Зарубежные документы — вторая, независимая от казахстанских линия проверки. Каждое семейство имеет свои правила чтения:
что документ способен доказать и чего не способен. Модуль дописывает источники и утверждения в списки banks3."""
import banks3 as B3
from data import PRIM, OFF, WIT, PRESS, AN, ORIG, EXTR, SNIP, STK, G as GOV
from finance import AGR, BAL, INTENT, COURT, FACT, PARTY, PRESSR, RULE
from banks3 import TRU, REL, UNC, DIR

LEAK = "указатель из утечки"
FAMILIES = [
("mfi", "Международные финансовые организации: МВФ, Всемирный банк, ЕБРР, IFC, MIGA, АБР",
 "условия кредитов и программ, требования к приватизации, оценки итогов, проекты с конкретными банками и компаниями",
 "покупателей и цены называют редко; оценки — взгляд организации, а не реестр",
 "обзор госоргана или международной организации — класс B; проектные карточки IFC и ЕБРР — B"),
("exchange", "Биржевые документы: проспекты GDR/ADR на Лондонской бирже, сообщения RNS, отчётность и формы SEC",
 "цепочки владения на дату проспекта, посредников, сделки со связанными сторонами, заявления о бенефициарах",
 "это заявления эмитента; бенефициар «по заявлению эмитента» не равен записи реестра; формы SEC N-PX показывают только голосования фондов",
 "первичный документ — класс A"),
("registry", "Корпоративные реестры: Companies House (Англия), Нидерланды, Люксембург, Кипр, Делавэр, Джерси, Лихтенштейн",
 "дату регистрации, прежние названия, директоров, а с 2016 года в Англии — лиц со значительным контролем",
 "номинальный директор или держатель не равен бенефициару; сведения о контроле в Англии — только с 2016 года, не задним числом; реестры Нидерландов, Кипра и Делавэра — платные или закрытые",
 "первичный документ — класс A, но только о том, что записано"),
("court", "Суды США и Великобритании: уголовные дела (в том числе по FCPA), гражданские иски, конфискации, банкротства",
 "установленные судом факты, признанное в соглашениях о признании вины, движение денег по счетам, названным в деле",
 "обвинительное заключение — позиция обвинения, а не вывод суда; соглашение о признании вины доказывает только признанный пункт",
 "решение суда — B; обвинительное заключение — B, тип «утверждение стороны»"),
("foia", "Документы правительства США, раскрытые по FOIA, и президентские библиотеки",
 "переписку посольства и ведомств на дату событий",
 "многие депеши по Казахстану остаются засекреченными; депеши WikiLeaks — не FOIA, а утечка",
 "рассекреченный документ — B; утечка — отдельная пометка"),
("leaks", "Материалы ICIJ (Offshore Leaks, Panama, Paradise, Pandora, Bahamas Leaks) и швейцарские разбирательства",
 "существование офшорной компании, юрисдикцию, дату регистрации, агента; для швейцарских дел — процессуальный статус",
 "совпадение названия не доказывает тождества; наличие в базе не означает нарушения (предупреждение самой ICIJ); закрытое дело — не вывод о вине; частные лица из утечек не публикуются",
 "указатель из утечки — не доказательство владения; швейцарские дела — по официальным сообщениям или прессе, класс B или C"),
]
RULES = [
 "Утечка — указатель, а не доказательство: по ней ищут документ, но выводов о владении на ней не строят.",
 "Совпадение названия и юрисдикции не доказывает, что это та же компания, пока нет совпадения адреса, номера или документа, связывающего обе записи.",
 "Обвинительное заключение излагает позицию обвинения. Факт считается установленным, только если его признал суд или подсудимый в соглашении.",
 "Номинальный директор или держатель не отождествляется с бенефициаром. Бенефициар «по заявлению эмитента» хранится отдельной формой контроля.",
 "Закрытое расследование не является выводом о вине и не используется как доказательство нарушения.",
 "Частные лица, названные только в утечках, в репозиторий не вносятся.",
]
SRC9 = {
"ICIJ1": ("Offshore Leaks Database: DAUPHIN ASSOCIATES LIMITED (Bahamas Leaks)","ICIJ","2016",AN,ORIG,"https://offshoreleaks.icij.org/nodes/20090547","карточка юрлица"),
"ICIJ2": ("Offshore Leaks Database: HILLFORD INVESTMENT CORP. (Bahamas Leaks) и HILLFORD INVESTMENTS CORP. (Panama Papers)","ICIJ","2016",AN,ORIG,"https://offshoreleaks.icij.org/nodes/20090559","карточки юрлиц 20090559 и 10212449"),
"ICIJ3": ("Offshore Leaks Database: поиск «Perfetto»","ICIJ","2026-12-18",AN,ORIG,"https://offshoreleaks.icij.org/search?q=Perfetto","результатов нет"),
"DOJG03": ("United States v. James H. Giffen, Indictment 03 Cr. 404 (S.D.N.Y.)","Министерство юстиции США","2003-04-02",WIT,SNIP,"https://www.justice.gov/sites/default/files/criminal-fraud/legacy/2011/02/16/04-02-03giffen-indict.pdf","пп. 1–13; позиция обвинения"),
"DOJG04": ("United States v. James H. Giffen, Second Superseding Indictment","Министерство юстиции США","2004-08",WIT,SNIP,"https://www.justice.gov/sites/default/files/criminal-fraud/legacy/2011/02/16/08-04-04giffen-second-superseding-indict.pdf","позиция обвинения"),
"DOJW03": ("United States v. J. Bryan Williams — обвинение в уклонении от налогов","Министерство юстиции США","2003",WIT,SNIP,"https://www.justice.gov/file/511821/dl","пп. 2–10"),
"DOJGP10": ("United States v. Giffen, Plea Agreement, 6 August 2010","Министерство юстиции США","2010-08-06",WIT,SNIP,"https://www.justice.gov/criminal/fraud/fcpa/cases/giffen/08-06-10giffen-plea-agree.pdf","п. 1 о счетах"),
"DOJPR10": ("Press release 10-crm-909: Mercator Corporation and Giffen plead guilty","Министерство юстиции США","2010-08-06",OFF,SNIP,"https://www.justice.gov/opa/pr/2010/August/10-crm-909.html","сообщение"),
"DOJF15": ("United States v. Approximately $84 Million on Deposit in Account No. T-94025 (S.D.N.Y. 07 Civ. 3559) — ходатайство о прекращении","Министерство юстиции США","2015",WIT,SNIP,"https://justice.gov/opa/file/798321/dl","фрагменты"),
"CHBOTA": ("Restitution of stolen assets to Kazakhstan successfully completed","Федеральный совет Швейцарии","2015",OFF,SNIP,"https://admin.ch/gov/en/start/documentation/media-releases.msg-id-59867.html","сообщение"),
"BUSH41": ("FOIA 2004-0824-F: Records on Jim Giffen and Kazakhstan — опись","Президентская библиотека Дж. Буша-старшего","2004",OFF,SNIP,"https://www.bush41library.gov/digital-research-room/finding-aid/foia/records-jim-giffen-and-kazakhstan","опись фонда"),
"WBCAE01": ("Kazakhstan Country Assistance Evaluation, Report No. 21862","Всемирный банк, OED/OEG/MIGA","2001-02-20",OFF,EXTR,"https://ieg.worldbankgroup.org/node/2952","пп. 2.22, 3.7–3.20, обзор"),
"WBFSAL": ("Kazakhstan — Financial Sector Adjustment Loan (FSAL), IBRD 4051","Всемирный банк","1996-06-25",OFF,SNIP,"https://projects.worldbank.org/en/projects-operations/project-detail/P035762","карточка проекта"),
"IMF98PN": ("IMF Public Information Notice 98/47: Kazakhstan","МВФ","1998",OFF,SNIP,"https://www.imf.org/external/np/sec/pn/1998/pn9847.htm","фрагмент о приватизации"),
"CHKZM": ("Companies House: KAZ MINERALS LIMITED (05180783), прежние названия","Companies House (Англия и Уэльс)","2026",PRIM,ORIG,"https://find-and-update.company-information.service.gov.uk/company/05180783","прежние названия"),
"CHENRC": ("Companies House: EURASIAN NATURAL RESOURCES CORPORATION LIMITED (06023510), история подач","Companies House (Англия и Уэльс)","2026",PRIM,SNIP,"https://find-and-update.company-information.service.gov.uk/company/06023510/filing-history","записи о лицах со значительным контролем"),
"KZM06": ("Kazakhmys PLC — Share transfers amongst major shareholders","Kazakhmys PLC / KASE","2006-12-21",PRIM,SNIP,"https://kase.kz/en/news/show/1013907/","сообщение компании"),
"GW14": ("Questions still remain over who controls Kazakhmys plc","Global Witness","2014",AN,SNIP,"https://www.globalwitness.org/library/questions-still-remain-over-who-controls-kazakhmys-plc","со ссылкой на сообщения компании"),
"SWI10": ("Money probe into Kazakh leader's son-in-law","swissinfo.ch","2010-11-26",PRESS,SNIP,"https://www.swissinfo.ch/eng/money-probe-into-kazakh-leader-s-son-in-law/28890258","заметка; источник — адвокат заявителей"),
"LT13": ("Berne classe la plainte pénale visant le gendre du chef d'État kazakh (пересказ zakon.kz и Tengrinews)","Le Temps","2013-06",PRESS,SNIP,"https://www.letemps.ch/economie/berne-classe-plainte-penale-visant-gendre-chef-detat-kazakh","фрагменты; пересказ на zakon.kz"),
"KASE128059": ("Results of 1999 annual meeting of Mangistaumunaigas OJSC shareholders","KASE / ИРБИС","2001-01-16",PRESS,SNIP,"https://kase.kz/en/news/show/128059/","заметка"),
"KASE1064278": ("KazMunaiGaz and Central Asia Petroleum signed an agreement on acquisition of 50% + 2 voting shares of Mangistaumunaigaz","KASE / Интерфакс-Казахстан","2009-01-13",PRESS,SNIP,"https://kase.kz/en/news/show/1064278/","заметка"),
"EIA02": ("Kazakhstan: Energy Market Privatization","Управление энергетической информации США (EIA)","2002-01",OFF,SNIP,"https://corpora.tika.apache.org/base/docs/govdocs1/473/473612.html","копия страницы EIA в корпусе govdocs1"),
"WL06": ("Cable 06ALMATY282: 2006 Investment Climate Statement — Kazakhstan (несекретная депеша, опубликованная WikiLeaks)","WikiLeaks, копия","2006-01-25",PRESS,SNIP,"https://wikileaks.jcvignoli.com/cable_06ALMATY282","фрагмент; утечка, не FOIA"),
}
CLASS9 = {**{s: "A" for s in "CHKZM CHENRC KZM06".split()}, **{s: "B" for s in "DOJG03 DOJG04 DOJW03 DOJGP10 DOJPR10 DOJF15 CHBOTA BUSH41 WBCAE01 WBFSAL IMF98PN EIA02".split()},
          **{s: "C" for s in "GW14 SWI10 LT13 KASE128059 KASE1064278 WL06 ICIJ1 ICIJ2 ICIJ3".split()}}
LEAK_SRC = {"ICIJ1", "ICIJ2", "ICIJ3", "WL06"}
NEW_C9 = [
("kazchrome","1999-05-19",BAL,"","DAUPHIN ASSOCIATES LIMITED (Багамы) — запись в базе ICIJ",None,None,None,"ICIJ1","Указатель из утечки (Bahamas Leaks): компания зарегистрирована на Багамах 19.05.1999, посредник — ICAZA, GONZALEZ-RUIZ & ALEMAN (BAHAMAS); владельцы и директора в карточке не указаны. Совпадение названия и юрисдикции с держателем 17,5% «Казхрома» в 2004 году; тождество не установлено",PRESSR),
("kazchrome","1999-05-19",BAL,"","HILLFORD INVESTMENT CORP. (Багамы) — запись в базе ICIJ",None,None,None,"ICIJ2","Указатель из утечки (Bahamas Leaks и Panama Papers): зарегистрирована на Багамах в тот же день, 19.05.1999; агент — Mossack Fonseca; деятельность прекращена 02.04.2007, исключена из реестра 31.12.2007. Владельцы и директора не указаны. Совпадение названия и юрисдикции с держателем 7% «Казхрома» в 2004 году; тождество не установлено. Одинаковая дата регистрации двух компаний — наблюдение, а не доказательство общего владельца",PRESSR),
("kazchrome","2026-12-18",BAL,"","Perfetto Investments B.V. — поиск в базе ICIJ",None,None,None,"ICIJ3","В базе ICIJ записей не найдено",FACT),
("tco","1996-05-03",STK,GOV,"Mobil Oil",25,1050,None,"DOJW03","Документ обвинения: Mobil закрыл покупку 25% Тенгиза за $1,05 млрд; по соглашению Mobil оплатил вознаграждение банку-консультанту правительства — 5% от цены — сверх цены покупки",FACT),
("tco","1995",AGR,"Mercator Corporation (консультант правительства)","счета в швейцарских банках",None,None,None,"DOJG03","Позиция обвинения, не вывод суда: консультант правительства направлял часть вознаграждений от шести нефтяных сделок 1995–1999 годов (Тенгиз, Карачаганак и другие) на тайные швейцарские счета; более $78 млн — двум высокопоставленным чиновникам, которые в документе не названы по именам",PARTY),
("tco","2004-08",AGR,"Mercator Corporation (консультант правительства)","счета в швейцарских банках",None,None,None,"DOJG04","Второе изменённое обвинение (позиция обвинения): более $84 млн — трём высокопоставленным чиновникам; имена в документе не названы",PARTY),
("paz","2023-11-14",BAL,"","Комитет госимущества и приватизации Минфина Казахстана",None,None,None,"CHENRC","Вне периода, пример записи реестра: Companies House отметил прекращение статуса лица со значительным контролем у Комитета 14.11.2023",FACT),
("tco","1999-08",COURT,"","швейцарские власти",None,None,None,"DOJGP10","Соглашение о признании вины: около $84 млн на счёте Orel Capital Ltd. в CAI Indosuez (Женева) заморожены Швейцарией примерно в августе 1999 года; подсудимый отказался от притязаний на эти и девять других счетов",FACT),
("tco","2010-08-06",COURT,"","Окружной суд Южного округа Нью-Йорка",None,None,None,"DOJPR10","Обвинения по закону о коррупции за рубежом сняты; подсудимый признал один пункт о налоговой отчётности (непредставление сведений о швейцарских счетах); компания-консультант признала один пункт",RULE),
("tco","2007-05-03",COURT,"","BOTA Foundation",None,None,None,"DOJF15","Гражданский иск о конфискации около $84 млн на счёте в банке Pictet (Женева) на имя Казначейства Министерства финансов Казахстана; по соглашению США, Швейцарии и Казахстана средства переданы фонду BOTA под надзором Всемирного банка; около $115 млн с процентами израсходовано, фонд ликвидирован в 2015 году",RULE),
("mmg","1997",STK,GOV,"Central Asia Petroleum Ltd.",60,None,None,"EIA02","Индонезийская Central Asia Petroleum (по сообщению биржи 2009 года — компания с Британских Виргинских островов) получила 60% Мангистаумунайгаза в 1997 году",FACT),
("mmg","2000-12",AGR,GOV,"Central Asia Petroleum Ltd.",None,None,None,"KASE128059","Материалы собрания: договор купли-продажи акций между Казахстаном и Central Asia Petroleum предусматривал зачёт налоговых обязательств компании на 9 851,1 млн ₸",PRESSR),
("mmg","2009-01-12",AGR,"Central Asia Petroleum Ltd.","Казмунайгаз",50,None,None,"KASE1064278","Соглашение о покупке 50% плюс две голосующие акции; Central Asia Petroleum Ltd. — компания с Британских Виргинских островов, владелец 100% голосующих акций",PRESSR),
("zhez","2004-07-15",BAL,"","KCC International PLC (Англия, № 05180783)",None,None,None,"CHKZM","Реестр Companies House: компания создана 15.07.2004 как KCC International PLC, 26.09.2005 переименована в Kazakhmys PLC, 31.10.2014 — в KAZ Minerals PLC",FACT),
("zhez","2006-12",STK,"","В. Ким (через Perry Partners S.A.)",None,None,None,"KZM06","Сообщение компании: весь капитал Perry Partners S.A. продан В. Киму по цене закрытия акций Kazakhmys на бирже; Perry Partners теперь полностью принадлежит ему и держит 4,6% Kazakhmys PLC",FACT),
("zhez","2010",BAL,"","Cuprum Holding B.V. (25,4%)",25.4,None,None,"GW14","По сообщению компании в изложении Global Witness: Cuprum Holding B.V. в конечном счёте контролируется трастом Folin Universal Trust (Лихтенштейн); сам траст в реестрах не проверен",PRESSR),
]
COLL9 = [("Z33","zhez","Folin Universal Trust (Лихтенштейн) → Cuprum Holding B.V.",TRU,"Траст, который, по заявлению Kazakhmys в изложении Global Witness, в конечном счёте контролирует Cuprum Holding B.V. (25,4% Kazakhmys PLC); реестр Лихтенштейна не проверен","2010","","GW14")]
SWISS = [
 dict(case="Счета, связанные с нефтяными сделками 1995–1999 годов", opened="1999-08", status="закрыто: средства переданы фонду BOTA (2007–2015)", what="заморожено около $84 млн; по соглашению трёх государств использованы на программы для детей и молодёжи", sources=["DOJGP10", "DOJF15", "CHBOTA"]),
 dict(case="Расследование прокуратуры Швейцарии по заявлению группы граждан Казахстана (2010)", opened="2010-09", status="закрыто примерно в июне 2013 года; все меры отменены", what="по словам адвоката заявителей — около 600 млн; заморожены счета в трёх банках; по словам советника, почти все деньги освобождены через шесть недель. Закрытое дело не является выводом ни о вине, ни о её отсутствии по существу", sources=["SWI10", "LT13"]),
]
MFI = [
 ("WBCAE01", "Управление крупными предприятиями по контрактам доставалось в основном казахстанским компаниям, иногда без тендера, и условия держались в тайне (п. 3.8); банк признаёт, что должен был активнее добиваться открытости через условия кредитов (п. 3.9). Покупатели и цены в документе не названы"),
 ("WBCAE01", "Финансовый сектор: кредит FSAL поддержал реструктуризацию или приватизацию трёх из четырёх крупных государственных банков (п. 3.14); IFC работает с четырьмя из пяти крупнейших банков, ранние кредитные линии — ABN AMRO и Казкоммерцбанку (пп. 2.22, 3.17)"),
 ("WBFSAL", "Кредит Всемирного банка на реформу финансового сектора — $180 млн, обязательство от 25.06.1996"),
 ("IMF98PN", "МВФ: продажа предприятий нефтегазовой отрасли временно приостановлена при пересмотре политики приватизации стратегических объектов (1998)"),
]
FOIA = [("BUSH41", "Опись фонда FOIA 2004-0824-F: в основном депеши посольства в Алма-Ате и Госдепартамента о Казахстане; почти все засекречены и недоступны"),
        ("WL06", "Депеша 06ALMATY282 (несекретная, опубликована WikiLeaks): обзор инвестиционного климата 2006 года. Это утечка, а не FOIA; используется только как указатель")]
NOT_REACHED = [("Нидерланды (KvK)", "Perfetto Investments B.V., ENRC Kazakhstan Holding B.V., Cuprum Holding B.V.", "выписки платные; из рабочей среды недоступны"),
               ("Кипр, Люксембург, Делавэр, Лихтенштейн", "офшорные держатели и трасты", "платные или закрытые реестры; не запрашивались"),
               ("Багамы", "Dauphin Associates, Hillford Investment", "официальный реестр не проверялся; есть только записи ICIJ"),
               ("OpenCorporates", "ENRC Kazakhstan Holding B.V.", "сайт отказал в доступе"),
               ("SEC EDGAR", "банки Казахстана 1990–2012", "казахстанские банки не регистрировали ценные бумаги в SEC; найдены только формы N-PX фондов о голосованиях"),
               ("Засекреченные депеши (FOIA)", "посольство США в Алма-Ате, 1992–1998", "большинство записей фонда Bush41 недоступны")]
def family_of(sid, s):
    u = (s[5] or "").lower(); p = (s[1] or "").lower()
    if sid in LEAK_SRC or "icij" in u or "wikileaks" in u or "admin.ch" in u or "swissinfo" in u or "letemps" in u: return "leaks"
    if any(k in u for k in ("worldbank", "imf.org", "ebrd", "ifc.org", "miga", "adb.org")) or any(k in p for k in ("мвф", "всемирный банк", "ебрр", "ifc", "miga")): return "mfi"
    if "company-information.service.gov.uk" in u or "opencorporates" in u: return "registry"
    if any(k in u for k in ("caselaw", "justice.gov", "bailii", "courtlistener", "judiciary")) or "суд" in p: return "court"
    if any(k in u for k in ("foia", "library.gov", "state.gov", "eia.", "govdocs")) or "госдеп" in p: return "foia"
    if any(k in u for k in ("sec.gov", "lse.co.uk", "londonstockexchange", "gb_enrc", "gb_kzms", "hkexnews")) or "(rns)" in p: return "exchange"
    return "domestic"
def _install():
    B3.SRC3.update(SRC9); B3.CLASS.update(CLASS9); B3.NEW_C3.extend(NEW_C9); B3.COLL.extend(COLL9)
    B3.GAPS3.extend([(f"Реестр: {a} — {b}", "официальный реестр юрисдикции", c) for a, b, c in NOT_REACHED])
_install()
def output(SRC):
    fam = {k: [] for k, *_ in FAMILIES}; fam["domestic"] = []
    for sid, s in SRC.items(): fam[family_of(sid, s)].append(sid)
    return dict(families=[dict(id=k, name=n, can_show=c, cannot_show=x, grading=g, sources=sorted(fam[k])) for k, n, c, x, g in FAMILIES],
                domestic_sources=len(fam["domestic"]), foreign_sources=sum(len(v) for k, v in fam.items() if k != "domestic"),
                rules=RULES, leak_sources=sorted(LEAK_SRC), swiss_cases=SWISS, mfi_findings=[dict(source=s, finding=t) for s, t in MFI], foia=[dict(source=s, finding=t) for s, t in FOIA],
                not_reached=[dict(jurisdiction=a, what=b, why=c) for a, b, c in NOT_REACHED])

# ══ Второй шаг пятого прохода: проспекты, IFC 1996–1999, суды Англии по ENRC, ТуранАлем 2001 ══
from banks3 import BEN, OWN, LOAN, NOM
from finance import ISSUE
SRC10 = {
"IFC99K": ("Summary of Proposed Investment: Kazakhstan — SEF Kazkommertsbank SME Loan (№ 8868)","IFC","1999-03-11",OFF,ORIG,"https://disclosures.ifc.org/project-detail/SPI/8868/sef-kazkommertsbank-sme-credit-line","Technical Partner and/or Major Shareholders"),
"IFCKRC": ("Summary of Project Information: Kazakhstan — Kazak Registry Company (№ 7288)","IFC","1996-11-18",OFF,ORIG,"https://disclosures.ifc.org/project-detail/SPI/7288/sef-abn-amro-registrars","акционеры и вложение IFC"),
"IFCKAR": ("Summary of Project Information: Kazakhstan — Ispat Karmet (№ 7837)","IFC","1997-09-03",OFF,SNIP,"https://disclosures.ifc.org/project-detail/SPI/7837/ispatkarmet-ltd","стоимость проекта и вложение IFC"),
"IFCKGM": ("Summary of Project Information: Akshabulak Oil Field Development — Kazgermunai (№ 7416)","IFC","1996-02-28",OFF,SNIP,"https://disclosures.ifc.org/project-detail/SPI/7416/eeg-akshabulak-oil-field-development","стоимость проекта и вложение IFC"),
"SFO23": ("ENRC Ltd — case page","Serious Fraud Office (Великобритания)","2023-08-24",OFF,SNIP,"https://www.sfo.gov.uk/?p=2058","страница дела"),
"GOVUK25": ("ENRC litigation concluded","Правительство Великобритании (SFO)","2025",OFF,SNIP,"https://www.gov.uk/government/news/enrc-litigation-concluded","сообщение"),
"EWHC23E": ("[2023] EWHC 3280 (Comm), Eurasian Natural Resources Corporation Ltd v Dechert LLP and the Director of the SFO","Высокий суд Англии, судья Ваксман","2023-12-21",WIT,SNIP,"https://caselaw.nationalarchives.gov.uk/ewhc/comm/2023/3280","заголовок и краткое изложение"),
"EWHC22A": ("[2022] EWHC 1138 (Comm), ENRC v Dechert — Appendix 2, Dramatis Personae","Высокий суд Англии","2022-05-16",WIT,SNIP,"https://www.judiciary.uk/wp-content/uploads/2022/05/ENRC-v-Dechert-Appendix-2-160521.pdf","записи о компаниях"),
"KASE131506": ("Shareholders of Bank TuranAlem OJSC: information published regarding TuranAlem Finance B.V.","KASE / ИРБИС","2001-07-18",PRESS,EXTR,"https://kase.kz/en/news/show/131506/","заметка целиком"),
}
CLASS10 = {**{s: "B" for s in "IFC99K IFCKRC IFCKAR IFCKGM SFO23 GOVUK25 EWHC23E EWHC22A".split()}, "KASE131506": "C"}
B3.SRC3.update(SRC10); B3.CLASS.update(CLASS10)
B3.SRC3["HAL06"] = ("Проспект Halyk Bank, 2006 (облигации $300 млн, 7,75%)","Halyk Savings Bank / KASE","2006",PRIM,EXTR,"https://kase.kz/files/emitters/HSBK/hsbkf9e2_2006e.pdf","с. 6–17, 43–45, 116–117; F-29–F-36")
NEW_C10 = [
("halyk","2006-03-31",BAL,"","Т. Кулибаев с семьёй — бенефициары 100% «Алмэкса» (по заявлению эмитента)",None,None,None,"HAL06","Проспект, раздел «Основные акционеры» (с. 116): «Алмэкс» — 736 122 100 простых акций (82,13%); Т. Кулибаев вместе с семьёй — бенефициарный владелец 100% «Алмэкса». У «Алмэкса» есть также доли в AON Kazakhstan, «Казахинстрахе» (33,09% у самого банка) и Caspian Financial Industrial Group",FACT),
("halyk","2003-03",BAL,"","одна связанная сторона (не названа)",None,None,None,"HAL06","Проспект: в марте 2003 года банк превысил предел Нацбанка — 10% капитала на одну связанную сторону; нарушение устранено в 2004 году. Связанные стороны (с. 117): кредиты 4 265 / 5 970 / 753 млн ₸ и средства в банке 30 455 / 72 981 / 495 млн ₸ на конец 2003 / 2004 / 2005 годов",FACT),
("halyk","2003",STK,"не названы","Народный банк",59.3,None,None,"HAL06","Банк докупил 266 768 акций своего пенсионного фонда (59,3% выпущенных) за 363,2 млн ₸; до этого ему принадлежало 20,77%, после — около 85%. Фонд в 2004 году держал 18,96% акций самого банка",FACT),
("kkb","1999-03-11",BAL,"","менеджмент банка 62%; американские и европейские фонды через ADR 32%; прочие 6%",94,None,None,"IFC99K","IFC: руководство владеет 62% капитала; 32% у инвестиционных фондов через ADR после международного размещения 1997 года",FACT),
("kkb","1996-11-18",BAL,"","Kazak Registry Company: ABN AMRO 51%, Global Kazkommerts Securities 29%, IFC 20%",None,None,None,"IFCKRC","IFC вкладывает $20 тыс. (20%) в регистратора ценных бумаг, где 29% у компании группы Казкоммерцбанка. Регистратор ведёт реестры акционеров — это отмечено как связь, а не как вывод о нарушении",FACT),
("turan","2001-01-01",BAL,"","держатели 5% и более: семь компаний, из них четыре — через доверительных управляющих",65.0,None,None,"KASE131506","По изложению облигационного проспекта 2001 года: Семипалатинский мелькомбинат 12%, «Ясы» 11,2%, «Мактаарал» 9,0%; доверительные управляющие акциями «Мелькомбината» 8,8%, «Аралтуза» 6,0%, «Костанайасбеста» 6,0%, Шымкентской макаронной фабрики 6,0%; остальные — 41%. На 01.10.2000 компании группы «Астана Холдинг» держали 30,73%; в 1998 году консорциум купил 100% за $72,0 млн",PRESSR),
("paz","2011-10",BAL,"","International Mineral Resources B.V. (Нидерланды)",None,None,None,"EWHC22A","Приложение к решению английского суда: нидерландская компания, бенефициарами которой были основатели ENRC примерно до октября 2011 года",FACT),
("paz","2023-08-24",COURT,"","Serious Fraud Office",None,None,None,"SFO23","Расследование SFO в отношении ENRC (с 2013 года; Казахстан и Африка) закрыто: недостаточно допустимых доказательств для обвинения",RULE),
("paz","2023-12-21",COURT,"","Высокий суд Англии",None,None,None,"EWHC23E","Решение по искам ENRC к бывшим юристам и SFO; в 2025 году стороны завершили спор на конфиденциальных условиях (сообщение правительства Великобритании). Существо обвинений против ENRC судом не рассматривалось",RULE),
("paz","2025",AGR,"","ENRC, SFO, Dechert",None,None,None,"GOVUK25","Стороны завершили разбирательства на конфиденциальных условиях",FACT),
]
SH10 = [("halyk","2006-03-31","Т. Кулибаев с семьёй (бенефициары «Алмэкса»)",None,BEN,"HAL06","по заявлению эмитента: 100% «Алмэкса»; доля не суммируется с «Алмэксом»"),("halyk","2006-03-31","«Алмэкс»",82.13,DIR,"HAL06",""),
 ("turan","2001-01-01","Семипалатинский мелькомбинат",12.0,DIR,"KASE131506",""),("turan","2001-01-01","«Ясы»",11.2,DIR,"KASE131506",""),("turan","2001-01-01","«Мактаарал»",9.0,DIR,"KASE131506",""),
 ("turan","2001-01-01","доверительный управляющий акциями «Мелькомбината»",8.8,TRU,"KASE131506",""),("turan","2001-01-01","доверительный управляющий акциями «Аралтуза»",6.0,TRU,"KASE131506",""),
 ("turan","2001-01-01","доверительный управляющий акциями «Костанайасбеста»",6.0,TRU,"KASE131506",""),("turan","2001-01-01","доверительный управляющий акциями Шымкентской макаронной фабрики",6.0,TRU,"KASE131506",""),
 ("kkb","1999-03-11","менеджмент банка",62,DIR,"IFC99K","по описанию IFC; лица не названы"),("kkb","1999-03-11","инвестиционные фонды через ADR",32,NOM,"IFC99K","депозитарные расписки 1997 года")]
from banks3 import NOM
B3.NEW_C3.extend(NEW_C10); B3.SH.extend(SH10)
B3.RPL.append(("2003-12-31",4265,"HAL06","проспект 2006 года, с. 117")); B3.RPL.append(("2004-12-31",5970,"HAL06","проспект 2006 года")); B3.RPL.append(("2005-12-31",753,"HAL06","проспект 2006 года"))
B3.RPD.extend([("2003-12-31",30455,"HAL06","проспект 2006 года"),("2004-12-31",72981,"HAL06","проспект 2006 года"),("2005-12-31",495,"HAL06","проспект 2006 года")])
B3.CONF3.append(("halyk","кредиты связанным сторонам на конец 2003 года (три версии)",["1 841 млн ₸ (отчётность 2003 года)","4 265 млн ₸ (проспект 2006 года)","4 622 млн ₸ (отчётность 2004 года, вместе с Казмунайгазом)"],["HAL03FS","HAL06","HAL04F"],"не разрешено","цена"))
MFI += [("IFC99K", "IFC (1999): у руководства Казкоммерцбанка 62%, у американских и европейских фондов — 32% через ADR после размещения 1997 года"),
        ("IFCKRC", "IFC (1996): регистратор Kazak Registry Company — ABN AMRO 51%, Global Kazkommerts Securities 29%, IFC 20%"),
        ("IFCKAR", "IFC (1997): проект «Испат Кармет» стоимостью $831 млн, вложение IFC — $132 млн"),
        ("IFCKGM", "IFC (1996): «Казгермунай» — до $62 млн за участие до 12,5%")]
_fam_old = family_of
def family_of(sid, s):
    u = (s[5] or "").lower()
    if "sfo.gov.uk" in u or "gov.uk/government" in u: return "court"
    return _fam_old(sid, s)

# ══ Третий шаг: МВФ 1995, Всемирный банк 1993, ЕБРР 2003 ══
SRC11 = {
"IMF95PR": ("IMF Press Release 95/34: Kazakhstan stand-by arrangement (1995 program)","МВФ","1995",OFF,SNIP,"https://www.imf.org/external/np/sec/pr/1995/pr9534.htm","раздел Structural Reform Policies"),
"WB3649": ("Loan Agreement (Rehabilitation Loan), Loan 3649 KZ","Всемирный банк","1993-10-15",OFF,EXTR,"https://documents1.worldbank.org/curated/en/784331468273290139/pdf/CD5E671B1C57D03085256F030009B885.pdf","разделы 2.01–3.03, приложения 1–4"),
"KASE149286": ("EBRD gave credit of $25m to Kazkommertsbank and opened lines to TuranAlem and CenterCredit (Reuters)","KASE","2003-12-08",PRESS,SNIP,"https://kase.kz/en/news/show/149286","заметка"),
}
CLASS11 = {"IMF95PR": "B", "WB3649": "B", "KASE149286": "C"}
B3.SRC3.update(SRC11); B3.CLASS.update(CLASS11)
B3.NEW_C3.extend([
("kkb","2003-12-08",BAL,"","ЕБРР — миноритарный акционер",None,None,None,"KASE149286","По Reuters: ЕБРР — миноритарный акционер Казкоммерцбанка и ТуранАлема; кредит $25 млн Казкоммерцбанку и линии по $10 млн ТуранАлему и ЦентрКредиту; ставки не раскрыты",PRESSR),
])
MFI += [("IMF95PR", "МВФ (1995): ускорение приватизации — больше предприятий в программе, контракты на управление с руководством ряда предприятий, запуск Реабилитационного банка в середине 1995 года"),
        ("WB3649", "Всемирный банк (1993): реабилитационный заём $180 млн на импорт ($86 млн — заранее определённый импорт, $94 млн — прочий); условий о приватизации и банках в договоре нет")]

# ══ Четвёртый шаг: история банка по проспекту 2006 года, Реабилитационный банк, проверки ICIJ и KvK ══
SRC12 = {
"YPFS21": ("Nunn S. Kazakhstan's Rehabilitation Bank // Journal of Financial Crises, 2021, vol. 3, no. 2, pp. 290–300","Йельская программа по финансовой стабильности","2021",AN,EXTR,"https://elischolar.library.yale.edu/cgi/viewcontent.cgi?article=1188&context=journal-of-financial-crises","с. 290–298; опирается на отчёт Всемирного банка 13553-KZ (1995)"),
"ICIJ4": ("Offshore Leaks Database: поиск «ENRC Kazakhstan Holding»","ICIJ","2026-12-18",AN,ORIG,"https://offshoreleaks.icij.org/search?q=ENRC+Kazakhstan+Holding","точного совпадения нет"),
}
CLASS12 = {"YPFS21": "C", "ICIJ4": "C"}
LEAK_SRC.add("ICIJ4")
B3.SRC3.update(SRC12); B3.CLASS.update(CLASS12)
B3.NEW_C3.extend([
("halyk","2001-12",BAL,"","АТФ Банк (бывший Алматинский торговый банк, АТФБ)",None,None,None,"HAL06","Один и тот же банк в трёх ролях по документам: в декабре 1999 года — участник консорциума, купившего 16,7% по закрытому тендеру (проспект 2006 года, с. 45); в 2001 году — консультант консорциума Мангистаумунайгаза при покупке госпакета (сообщение января 2002 года); в декабре 2001 года — один из покупателей перепроданного пакета (проспект, с. 45). Бывший председатель его правления в январе 2002 года стал и. о. председателя правления Народного банка. Это совпадение ролей; вывода о нарушении нет",FACT),
("paz","2026-12-18",BAL,"","ENRC Kazakhstan Holding B.V. — поиск в базе ICIJ",None,None,None,"ICIJ4","Точного совпадения в базе ICIJ не найдено",FACT),
])
MFI.append(("YPFS21", "Вторичный пересказ отчёта Всемирного банка 1995 года: Реабилитационный банк создан Нацбанком в 1995 году; принял кредиты 45 крупнейших неплатёжеспособных должников, в основном металлургических и горнодобывающих; вместе с Фондом поддержки сельского хозяйства и Эксимбанком — около 11% ВВП; к 1998 году реструктурировано или ликвидировано 14 предприятий; в июне 1998 года преобразован в Реабилитационный фонд; итоговые взыскания неизвестны. Названия предприятий не приведены"))
NOT_REACHED[0] = ("Нидерланды (KvK)", "Perfetto Investments B.V., ENRC Kazakhstan Holding B.V., International Mineral Resources B.V., Cuprum Holding B.V.", "выписки платные; поиск kvk.nl из облачного браузера не открылся (ошибка соединения)")
_fam2 = family_of
def family_of(sid, s):
    if "elischolar.library.yale.edu" in (s[5] or ""): return "mfi"
    return _fam2(sid, s)
