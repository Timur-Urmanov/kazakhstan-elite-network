"""Аудит рейтинга поставщиков госзакупок. Запуск: python code/procurement/build.py"""
import csv, html, json, pathlib, re
from collections import defaultdict
from decimal import Decimal
R = pathlib.Path(__file__).resolve().parents[2]; D = R/"data/procurement"; D6 = lambda x: round(float(x), 2)
def parse(p):
    s = p.read_text(encoding="utf-8"); out = []
    for i, r in re.findall(r'<tr data-id="(\d*)">(.*?)</tr>', s, re.S):
        c = [re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", "", x))).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)]
        out.append(dict(rank=int(c[0]), data_id=int(i) if i else None, supplier=c[1] or None, bin=c[2] or None, contracts=int(c[3].replace(" ", "")), sum_kzt=Decimal(c[4].replace(" ", ""))))
    return out
RAW = D/"raw"; YEARS = range(2016, 2027)
load = lambda: (parse(RAW/"top100_sum_all_years.xls"), {y: parse(RAW/f"top100_sum_{y}.xls") for y in YEARS})
# Карточка прочитана 18.12.2026: https://zakup.gov.kz/registry/contract/91853255
RECORD = dict(contract_id=91853255, number="050740000618/240054/03", card_url="https://zakup.gov.kz/registry/contract/91853255", customer="АО «Финансовый центр»", customer_bin="050740000618", supplier=None, supplier_bin=None,
 subject="Услуги в области образования/обучения; по сайту заказчика — подготовка кадров с высшим и послевузовским образованием", sum_kzt="22204576464.00", paid_kzt="22203324863.41", currency="KZT", fin_year=2024, sign_date="2024-12-26", first_sign_date="2024-02-02", valid_until="2024-12-31", method="Договор на услуги государственного образовательного заказа", method_basis=None, form="Не посредством портала", status="Частично исполнен",
 versions=[dict(number="050740000618/240054/00", contract_id=103250372, sign_date="2024-02-02", sum_kzt="22003948380.00", status="Изменен"), dict(number="050740000618/240054/01", contract_id=103327181, sign_date="2024-02-29", sum_kzt="22552434435.00", status="Изменен"), dict(number="050740000618/240054/02", contract_id=91354166, sign_date="2024-06-07", sum_kzt="22553536523.00", status="Изменен"), dict(number="050740000618/240054/03", contract_id=91853255, sign_date="2024-12-26", sum_kzt="22204576464.00", status="Частично исполнен")],
 documents=["https://fincenter.kz/financing/informations/higher-and-postgraduate/"], membership="очень вероятно, но порталом не подтверждено: год 2024, поставщик пуст, сумма меньше строки")
REJECTED = [dict(number="050740000618/250023/00", contract_id=91895684, supplier="ТОО «Астанаэнергосбыт»", reason="в реестре под этим номером другой договор, поставщик указан. На сайте заказчика этим номером назван договор присоединения с частными школами; вероятно, номер там указан неверно", source_url="https://fincenter.kz/about/press-releases/news-114/")]
# Независимый сервис Zakup AI, 2024–2026, основные договоры; цифры округлены самим сервисом
CUSTOMERS = [("АО «Финансовый центр»","050740000618",805,1500,331,1500,411,1200),("Министерство науки и высшего образования","220840048968",411,329,130,315,124,5.4),("Управление образования Астаны","880740000016",2744,449,2538,419,87,1.2),("Министерство по чрезвычайным ситуациям","201040031419",650,202,0,0,238,.471),("Комитет телекоммуникаций","141040019229",133,159,0,0,16,.0338),("ҚазАвтоЖол","090140000306",3981,1700,0,0,1153,3.8),("Алматинские тепловые сети","060640007336",2233,237,0,0,966,1.5),("Затобольская теплоэнергетическая компания","981140000286",1270,151,0,0,672,.187),("Казаэронавигация","130940015918",7895,128,0,0,3233,1.9),("Атырау Innovations","140340007530",51,97.9,0,0,21,.0143)]
def panel(Y): return [dict(year=y, **{k: (f"{r[k]:.2f}" if k == "sum_kzt" else r[k]) for k in r}) for y in YEARS for r in Y[y]]
def unnamed(A, Y):
    """Строка с data-id="0". Идентификатор взят из HTML, в базе портала поле может быть устроено иначе."""
    g = []
    for y in YEARS:
        z = [r for r in Y[y] if r["data_id"] == 0]
        if z: g.append(dict(year=y, rank=z[0]["rank"], contracts=z[0]["contracts"], sum_kzt=f"{z[0]['sum_kzt']:.2f}", avg_kzt=f"{z[0]['sum_kzt']/z[0]['contracts']:.2f}", identified=1 if y == 2024 else 0, status="одна карточка найдена, остальные не установлены" if y == 2024 else "договоры не установлены"))
    a = next(r for r in A if r["data_id"] == 0); s = sum(Decimal(r["sum_kzt"]) for r in g); n = sum(r["contracts"] for r in g)
    return dict(total=dict(contracts=a["contracts"], sum_kzt=f"{a['sum_kzt']:.2f}"), by_year=g, difference=dict(contracts=n-a["contracts"], sum_kzt=f"{s-a['sum_kzt']:.2f}"), html_marker='data-id="0"', found_records=[RECORD], rejected=REJECTED, remaining_2024=dict(contracts=4, sum_kzt=f"{Decimal(next(r for r in g if r['year'] == 2024)['sum_kzt'])-Decimal(RECORD['sum_kzt']):.2f}", assumption="в строку входит только последняя версия договора"), note="Прочитана одна карточка с пустым поставщиком. Остальные договоры не установлены. Поля, которых нет в источнике, равны null")
def versions_check(Y):
    """Сколько версий договора может входить в строку за 2024 год."""
    z = next(r["sum_kzt"] for r in Y[2024] if r["data_id"] == 0); v = sorted(Decimal(x["sum_kzt"]) for x in RECORD["versions"]); k = 0
    while k < len(v) and sum(v[:k+1]) <= z: k += 1
    return dict(row_2024_kzt=f"{z:.2f}", all_versions_kzt=f"{sum(v):.2f}", three_smallest_kzt=f"{sum(v[:3]):.2f}", versions_at_most=k)
def consistency(A, Y):
    """Сумма годовых строк против общей строки. В годах поставщик может не войти в сотню, поэтому меньше — нормально, больше — расхождение."""
    g = defaultdict(list); [g[r["data_id"]].append(r) for y in YEARS for r in Y[y] if r["data_id"]]; out = []
    for a in A:
        q = g.get(a["data_id"], []) if a["data_id"] else []
        if not q: continue
        n = sum(r["contracts"] for r in q)-a["contracts"]; t = sum(r["sum_kzt"] for r in q)-a["sum_kzt"]
        out.append(dict(data_id=a["data_id"], supplier=a["supplier"], contracts_all=a["contracts"], contracts_excess=n, sum_excess_kzt=f"{t:.2f}", kind="в годах больше договоров" if n > 0 else "договоров поровну, сумма другая" if n == 0 and t else "в годах больше сумма" if t > 0 else "полное совпадение" if n == 0 else "в годах меньше: не все годы вошли в сотню"))
    return out
def totals(Y):
    return [dict(year=y, contracts=sum(r["contracts"] for r in Y[y]), sum_kzt=f"{sum(r['sum_kzt'] for r in Y[y]):.2f}", unnamed_kzt=f"{sum(r['sum_kzt'] for r in Y[y] if r['data_id'] == 0):.2f}", median_supplier_kzt=f"{sorted(r['sum_kzt'] for r in Y[y])[49]:.2f}", threshold_kzt=f"{min(r['sum_kzt'] for r in Y[y]):.2f}", suppliers_over_50bn=sum(r["sum_kzt"] > 50*10**9 for r in Y[y]), rows_without_bin=[r["rank"] for r in Y[y] if not r["bin"] and r["data_id"] is not None]) for y in YEARS]
def ids(A, Y):
    S = defaultdict(set); [S[r["data_id"]].add(r["bin"]) for r in A+[r for y in YEARS for r in Y[y]] if r["data_id"]]
    f = next(r for r in A if r["data_id"] and not r["bin"]); return dict(suppliers_with_id=len(S), id_with_several_bins=[k for k, v in S.items() if len(v) > 1], id_without_bin=[dict(data_id=r["data_id"], supplier=r["supplier"]) for r in A if r["data_id"] and not r["bin"]], zero_id_rows=1+sum(r["data_id"] == 0 for y in YEARS for r in Y[y]))
def customers(): return [dict(customer=a, bin=b, contracts=c, sum_kzt_bn=s, education_contracts=e, education_kzt_bn=es, no_card_contracts=n, no_card_kzt_bn=ns, no_card_share=round(ns/s, 4), source_url=f"https://zakup-gov.kz/org/{b}/") for a, b, c, s, e, es, n, ns in CUSTOMERS]
def main():
    A, Y = load(); P = panel(Y)
    with open(D/"procurement_annual_panel.csv", "w", encoding="utf-8-sig", newline="") as f: w = csv.DictWriter(f, list(P[0]), lineterminator="\n"); w.writeheader(); w.writerows(P)
    T = dict(unidentified_contracts=unnamed(A, Y), versions_check=versions_check(Y), consistency_checks=consistency(A, Y), year_totals=totals(Y), identifier_checks=ids(A, Y), customers_without_supplier_card=customers())
    for k, v in T.items(): (D/f"{k}.json").write_text(json.dumps(v, ensure_ascii=False, indent=1)+"\n", encoding="utf-8")
    return T
if __name__ == "__main__":
    T = main(); from collections import Counter; print(T["unidentified_contracts"]["difference"], Counter(r["kind"] for r in T["consistency_checks"]), T["identifier_checks"])
    print([(r["supplier"][:22], r["contracts_excess"], r["sum_excess_kzt"]) for r in T["consistency_checks"] if r["kind"].startswith(("в годах больше дог", "договоров пор"))])
