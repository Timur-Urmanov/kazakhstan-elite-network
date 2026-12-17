"""Контрольная группа: 10 пар компаний, одинаковый поиск для каждой стороны. Правила: reports/v8/CONTROL_GROUP_PROTOCOL.md.
Запуск: python code/beyond/control.py"""
import csv, json, pathlib
from scipy.stats import binomtest
R = pathlib.Path(__file__).resolve().parents[2]; D = R/"data/beyond"
CODES = {"state_asset": "предприятие из госсобственности или советское", "office": "владелец работал в госоргане, маслихате или госкомпании", "kin": "близкий родственник — депутат или чиновник", "state_orders": "названы госзаказы", "bio": "найдены возраст, учёба или прежняя работа"}
MAIN = ["state_asset", "office", "kin", "state_orders"]
F = "https://forbes.kz/"; MS = "https://uk.marketscreener.com/insider/GAIDAR-NURTASOVICH-ADAMSOPIYEV-A1O26F/"; BES = "https://bes.media/news/sayran-prostili-sud-dal-pshembaevim-i-ih-rechnomu-portu-zelyoniy-svet-na-novie-tenderi/"
# (пара, сторона, ключ, компания, владельцы, о ком запрос, {код: (что нашли, источник)})
ROWS = [
(1,"рейтинг","esen","Алель Агро","Галимжан Есенов; семья Сейсембаевых","Галимжан Есенов",{"bio":("учёба и даты работы","https://alataucitybank.kz/ru/bank-management/galimzhan-esenov")}),
(1,"контроль","c75","Павлодарский речной порт","Долорес Пшембаева; Анетта Сагынбек","Долорес Пшембаева",{"kin":("отец — бывший депутат мажилиса Мейрам Пшембаев","https://kapital.kz/business/155383/dolores-pshembaeva-voshla-v-sostav-investorov-futbolnogo-kluba-irtysh.html"),"state_orders":("один из крупнейших поставщиков госзакупок",BES)}),
(2,"рейтинг","msars","Исткомтранс","Марат Сарсенов; Steinhardt Holding N.V.","Марат Сарсенов",{"bio":("учёба","https://ca.marketscreener.com/insider/MARAT-SARSENOV-A1M4BQ")}),
(2,"контроль","c61","Эврика","Рустам Мусаев; Мехралы Мусаев; Ханалы Эйбов","Рустам Мусаев",{}),
(3,"рейтинг","ogai","Каражыра","Эдуард Огай с семьёй; Владимир Джуманбаев","Эдуард Огай",{"office":("заместитель акима Восточно-Казахстанской области, 2005–2006","https://kapital.kz/dossier/ogaj-eduard/"),"bio":("учёба и даты работы","https://kapital.kz/dossier/ogaj-eduard/")}),
(3,"контроль","c56","Эйкос","Александр Соловьев; Виктор Гудин","Александр Соловьев",{"bio":("возраст и начало бизнеса",F+"articles/krutyaschiy_moment_1")}),
(4,"рейтинг","osp","Зерновой консорциум Казахстана","Бахтияр Оспанов","Бахтияр Оспанов",{"bio":("учёба и прежняя работа","https://kapital.kz/naznacheniya/156451/bahtiyar-ospanov-vozglavil-altynalmas.html")}),
(4,"контроль","c63","Aqniet Group","Сырымбек Тау; Жандос Мылтыкбаев; Сержан Мадиев","Сырымбек Тау",{}),
(5,"рейтинг","sey","Саутс-Ойл","семьи Сейтжановых и Каныбековых","Серикжан Сейтжанов",{"office":("депутат Южно-Казахстанского маслихата с 1994 года",F+"articles/forbes_kazakhstan_nazval_biznesmena_goda_1"),"bio":("возраст и место рождения",F+"articles/forbes_kazakhstan_nazval_biznesmena_goda_1")}),
(5,"контроль","c65","Бузачи нефть","Мурат Сафин","Мурат Сафин",{"kin":("брат — бывший сенатор","https://kz.kursiv.media/2024-08-19/zhnb-buzachikaraturunoil/")}),
(6,"рейтинг","alaguz","Galanz Bottlers","Турсенгали Алагузов; Ихтияр Заурбеков","Турсенгали Алагузов",{"bio":("начало бизнеса до компании","https://digitalbusiness.kz/2025-08-17/kak-tursengali-alaguzov-zarabotal-millioni-dollarov-na-holodnom-chae/")}),
(6,"контроль","c41","Олжа Агро","Алишер Ходжаназаров; Динмухамед Шахасанов","Алишер Ходжаназаров",{"kin":("брат — депутат мажилиса Айдарбек Ходжаназаров, прежде заместитель главы «КазАгро»","https://dairynews.today/kz/news/kholding-olzha-agro-vozglavil-mladshiy-brat-aydarb.html")}),
(7,"рейтинг","zhgres","Жамбылская ГРЭС","Владимир Сидельковский; Ривнер Давлетбаев; Эршат Салимов","Владимир Сидельковский",{"state_asset":("станция 1964 года, продана «Самрук-Энерго» в 2015 году",F+"ranking/object/917")}),
(7,"контроль","c35","KazPetroDrilling","Гайдар Адамсопиев; Балжановы","Гайдар Адамсопиев",{"state_asset":("год основания — 1965; советское происхождение — наш вывод из даты",MS.replace("uk.","ca.")+"relations"),"office":("раньше работал в «КазМунайГазе»",MS),"bio":("учёба и прежняя работа",MS)}),
(8,"рейтинг","tat","Kazpetrol Group","Еркин Татишев; Копбаев; Нуржанов","Еркин Татишев",{"bio":("прежняя работа","https://cavac.at/cavacopedia/Yerkin%20Tatishev")}),
(8,"контроль","c36","Texol","Шота Абхазава","Шота Абхазава",{"bio":("возраст и учёба","https://en.wikipedia.org/wiki/Shota_Abkhazava")}),
(9,"рейтинг","olimp","КДЛ «Олимп»","Ерлан Сулейменов","Ерлан Сулейменов",{"bio":("учёба и начало бизнеса","https://digitalbusiness.kz/2025-12-27/kazahstanets-hotel-stat-kardiologom-a-teper-vladeet-odnoy-iz-krupneyshih-setey-laboratoriy-v-strane/")}),
(9,"контроль","c38","Алматыинжстрой","Бронислав Шин","Бронислав Шин",{"state_asset":("создано в 1995 году на базе советского треста",F+"ranking/object/912"),"state_orders":("четвёртое место среди получателей госзаказа, 2018",F+"articles/bronya_krepka_1526036314"),"bio":("в компании с 1967 года","https://www.nur.kz/society/2384436-ao-almatyinzhstroy-65-let-stroitelstva-kotoroe-menyaet-zhizn-millionov-kazahstancev")}),
(10,"рейтинг","turl","Транстелеком","Тимур Турлов","Тимур Турлов",{"bio":("возраст и учёба","https://www.rbc.ru/person/6ab5934a9a7947108f5c40b4")}),
(10,"контроль","c54","AlemAgro","Канат Темирбеков; Амангельды Абдыкадыров","Канат Темирбеков",{"bio":("учёба и прежняя работа",F+"articles/umnye-fermery-kak-stroili-odin-iz-krupneyshih-agroholdingov-kazahstana")}),
]
def rows():
    return [dict(pair=p, side=s, key=k, company=c, owners=o.split("; "), searched=q, **{x: "да" if x in f else "нет сведений" for x in CODES}, facts=[f"{CODES[x]}: {t}" for x, (t, _) in f.items()], sources=sorted({u for _, u in f.values()})) for p, s, k, c, o, q, f in ROWS]
def compare(Q, name, f):
    P = {p: {r["side"]: f(r) for r in Q if r["pair"] == p} for p in sorted({r["pair"] for r in Q})}
    a = sum(v["рейтинг"] for v in P.values()); b = sum(v["контроль"] for v in P.values()); x = sum(v["рейтинг"] and not v["контроль"] for v in P.values()); y = sum(v["контроль"] and not v["рейтинг"] for v in P.values())
    return dict(sign=name, pairs=len(P), listed=a, control=b, only_listed=x, only_control=y, p=round(float(binomtest(x, x+y, .5).pvalue), 4) if x+y else 1.0)
def summary(Q):
    T = [compare(Q, CODES[c], lambda r, c=c: r[c] == "да") for c in CODES]+[compare(Q, "хотя бы одна связь с государством", lambda r: any(r[c] == "да" for c in MAIN))]
    W = [r for r in Q if r["pair"] != 5]; return dict(web_queries=len(Q), table=T, without_pair_5=compare(W, "хотя бы одна связь с государством", lambda r: any(r[c] == "да" for c in MAIN)))
def text(Q, S):
    T = S["table"]; n = lambda x: str(x).replace(".", ","); bio, any_ = T[4], T[5]; w = S["without_pair_5"]
    t = "\n".join(f"| {r['sign']} | {r['listed']} из {r['pairs']} | {r['control']} из {r['pairs']} | {n(r['p'])} |" for r in T)
    pr = "\n".join(f"| {r['pair']} | {r['side']} | {r['company']} | {r['searched']} | "+("; ".join(f"[{x[0]}]({x[1]})" for c, x in f.items() if c != "bio") or "нет сведений")+" |" for r, f in zip(Q, [x[6] for x in ROWS]))
    return f"""# Контрольная группа: пробное сравнение

Собрано 18.12.2026. [Правила](CONTROL_GROUP_PROTOCOL.md) записаны до сбора. Код: `code/beyond/control.py`.

## Главное
- **Особой близости участников рейтинга к государству пробный сбор не показал.** Хотя бы одна связь нашлась у {any_['listed']} из {any_['pairs']} владельцев из рейтинга и у {any_['control']} из {any_['pairs']} владельцев похожих компаний вне рейтинга 2026 года.
- **Это не доказывает, что группы одинаковы.** Пар всего десять, p = {n(any_['p'])}. Такой размер замечает только очень большую разницу.
- **Связи с государством есть и за пределами списка Forbes.** Считать их отличием именно участников рейтинга пока нет оснований.
- **Внимание прессы разное.** Биография нашлась у {bio['listed']} владельцев из рейтинга и у {bio['control']} вне его. Пробелов во второй группе, вероятно, больше, но связей всё равно найдено не меньше.

## Сравнение
Одна пара — две компании с близкой выручкой. На каждую сторону сделан один одинаковый запрос, всего {S['web_queries']}.

| Признак | Рейтинг | Вне рейтинга | p |
|---|--:|--:|--:|
{t}

«Да» ставится, только если признак прямо есть в результатах поиска. Остальное — «нет сведений», а не «нет». Главным показателем заранее выбрано происхождение предприятия; разницы по нему не видно. p — точный критерий для пар; поправки на число проверок нет.

## Пары
| Пара | Группа | Компания | О ком запрос | Что найдено о государстве |
|--:|---|---|---|---|
{pr}

Это сведения о должностях, сделках и заказах. О нарушениях они не говорят.

## Что поиск пропустил и что нашёл
- **Пропустил:** в версии 7 записан прежний брак Галимжана Есенова с дочерью Ахметжана Есимова, бывшего акима Алматы. Наш запрос эту должность не показал. По протоколу это сведение в сравнение не вошло. Значит, один запрос находит не всё.
- **Нашёл:** в версии 7 не было двух должностей. Эдуард Огай в 2005–2006 годах был заместителем акима области, Серикжан Сейтжанов с 1994 года — депутатом областного маслихата. Версию 7 мы не меняем, эти факты войдут в версию 8.
- **Мурат Сафин:** Forbes прямо пишет, что владелец «Бузачи нефти» был в рейтинге 2013 года. Раньше мы считали совпадение недоказанным. Поправлен и расчёт по страховым компаниям.

## Ограничения
- В паре 5 владелец вне рейтинга 2026 года раньше в нём был. Без этой пары счёт {w['listed']} против {w['control']} из {w['pairs']}.
- Признаки отмечал один кодировщик, и он знал, кто из какой группы. Независимой проверки ещё не было.
- Мы видели выдержки из статей, а не полные тексты.
- Уточнено после сбора: «биография» — это возраст, учёба или прежняя работа; обычная работа на советском предприятии должностью не считается.
- Возраст «KazPetroDrilling» взят из справочника; советское происхождение — наш вывод из даты.
- Компании вне рейтинга тоже отобрала редакция Forbes: список крупнейших компаний составила она. Выручку и места не публикуем.
- Пара подобрана по одной компании. Всё состояние владельцев может отличаться во много раз, например у Тимура Турлова и Эдуарда Огая.

## Дальше
1. Увеличить число пар и дать разметку второму человеку.
2. Проверить те же фамилии и компании в зарубежных источниках: [план](FOREIGN_SOURCES.md).
"""
def main():
    Q = rows(); S = summary(Q)
    for n, d in (("control_group", Q), ("control_summary", S)): (D/f"{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1)+"\n", encoding="utf-8")
    with open(D/"control_group.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, list(Q[0])); w.writeheader(); w.writerows({k: "; ".join(v) if isinstance(v, list) else v for k, v in r.items()} for r in Q)
    (R/"reports/v8/CONTROL_GROUP.md").write_text(text(Q, S), encoding="utf-8"); return S
if __name__ == "__main__": print(json.dumps(main(), ensure_ascii=False, indent=1))
