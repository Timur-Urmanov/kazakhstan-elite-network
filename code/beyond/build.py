"""Проверяет, кого из крупных собственников видит рейтинг Forbes Kazakhstan. Запуск: python code/beyond/build.py"""
import csv, json, pathlib, sys
from collections import Counter, defaultdict
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from scipy.stats import beta, fisher_exact
from sources import *
R = pathlib.Path(__file__).resolve().parents[2]; D = R/"data/beyond"; V = lambda n: json.loads((R/f"data/elite/{n}.json").read_text(encoding="utf-8"))
Y = defaultdict(set); [Y[r["name"]].add(r["year"]) for r in V("annual_panel")]
def save(n, d):
    (D/f"{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1)+"\n", encoding="utf-8")
    if isinstance(d, list):
        with open(D/f"{n}.csv", "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, list(d[0])); w.writeheader(); w.writerows({k: "; ".join(map(str, v)) if isinstance(v, list) else v for k, v in r.items()} for r in d)
def ci(k, n): return [round(float(beta.ppf(.025, k, n-k+1)), 4) if k else 0., round(float(beta.ppf(.975, k+1, n-k)), 4) if k < n else 1.]
def status(n, year):
    """Есть ли человек или его семья в рейтинге: в заданном году и когда-либо."""
    row, why = MATCH.get(n, (OWN26.get(n), E_ if n in OWN26 else "строки в рейтинге не найдено"))
    if row is None or why == Q_: return dict(forbes_row=row, basis=why, in_year=False, ever=False, unsure=why == Q_)
    return dict(forbes_row=row, basis=why, in_year=year in Y[row], ever=bool(Y[row]), unsure=False)
def owners():
    """Одна строка — один человек в одном независимом списке."""
    m = defaultdict(lambda: dict(companies=[], kinds=set()))
    for c, k, q in REG:
        for n in q.split(";"): x = m["регулятор, 2026", n]; x["companies"].append(c); x["kinds"].add(k)
    for i, c, t, q in K300:
        for n in q.split(";"): x = m["налогоплательщики, 2020", n]; x["companies"].append(c); x["kinds"].add("компания")
    out = []
    for (f, n), x in m.items():
        y = 2026 if "2026" in f else 2020; s = status(n, y)
        out.append(dict(frame=f, person=n, companies=x["companies"], kind="банк" if "банк" in x["kinds"] else sorted(x["kinds"])[0], foreign=n in FOREIGN, year=y, forbes_row=s["forbes_row"], in_list_that_year=s["in_year"], ever_in_list=s["ever"], unsure=s["unsure"], basis=s["basis"], source_ids=["K300"] if "налог" in f else sorted({"ARB" if k == "банк" else "ARI" for k in x["kinds"]})))
    return sorted(out, key=lambda r: (r["frame"], r["kind"], r["person"]))
def capture(O):
    """Какую долю людей из независимого списка видит рейтинг. Граница сверху засчитывает недоказанные совпадения."""
    out = []
    for nm, q in (("крупные участники банков", [r for r in O if r["frame"][0] == "р" and r["kind"] == "банк"]), ("только страховые компании", [r for r in O if r["frame"][0] == "р" and r["kind"] == "страховая"]), ("регулятор, всего", [r for r in O if r["frame"][0] == "р"]), ("владельцы налогоплательщиков, 2020", [r for r in O if r["frame"][0] == "н"])):
        q = [r for r in q if not r["foreign"]]; n = len(q); a = sum(r["in_list_that_year"] for r in q); e = sum(r["ever_in_list"] for r in q); u = sum(r["unsure"] for r in q)
        out.append(dict(frame=nm, people=n, in_list_that_year=a, share_that_year=round(a/n, 4), ever_in_list=e, share_ever=round(e/n, 4), ci_ever=ci(e, n), unsure=u, share_ever_max=round((e+u)/n, 4)))
    return out
FAMILY = {"Кулибаева Д.Н.": "Кулибаев Т.А.", "Ибрагимова М.Н.": "Ибрагимов Шухрат Алиджанович", "Машкевич Алла А.": "Машкевич Анна А.", "Машкевич Лариса В.": "Машкевич Анна А.", "Альжанов М.К.": "Альжанов Т.К.", "Альжанов Ж.К.": "Альжанов Т.К.", "Альжанова Т.М.": "Альжанов Т.К.", "Сафина М.М.": "Сафин Мурат"}
def families(O):
    """Группы по фамилии и общей компании в списке регулятора. Родство отдельно не проверялось."""
    out = {}
    for k in ("банк", "страховая"):
        g = defaultdict(list); [g[FAMILY.get(r["person"], r["person"])].append(r) for r in O if r["frame"][0] == "р" and r["kind"] == k and not r["foreign"]]
        out[k] = [sum(any(r["ever_in_list"] for r in q) for q in g.values()), len(g)]
    return out
def by_company(O):
    S = {(r["frame"], r["person"]): r for r in O}; out = []
    for f, rows in (("регулятор, 2026", [(c, k, q) for c, k, q in REG]), ("налогоплательщики, 2020", [(c, "компания", q) for _, c, _, q in K300])):
        for c, k, q in rows:
            z = [S[f, n] for n in q.split(";")]; e = sum(r["ever_in_list"] for r in z); out.append(dict(frame=f, company=c, kind=k, owners=q.split(";"), owners_ever_listed=e, result="все владельцы из рейтинга" if e == len(z) else "часть владельцев из рейтинга" if e else "никого из рейтинга"))
    return out
def taxpayers():
    out = []
    for i, c, t, k, q, s in TOP:
        n = [x for x in q.split(";") if x]; z = [status(x, 2024) for x in n]; out.append(dict(rank=i, company=c, tax_kzt_bn=t, owner_kind=k, owners=n, owners_listed_2024=sum(r["in_year"] for r in z), owners_ever_listed=sum(r["ever"] for r in z), ownership_checked=s != "нет", source_ids=["MF50"]+([s] if s != "нет" else [])))
    return out
def tax_summary(T):
    A = sum(r["tax_kzt_bn"] for r in T); P = [r for r in T if r["owner_kind"] == P_]; return dict(total_kzt_bn=round(A, 1), by_owner={k: dict(companies=sum(r["owner_kind"] == k for r in T), tax_kzt_bn=round(sum(r["tax_kzt_bn"] for r in T if r["owner_kind"] == k), 1), share=round(sum(r["tax_kzt_bn"] for r in T if r["owner_kind"] == k)/A, 4)) for k in (G_, M_, I_, P_, U_)}, private_companies=len(P), private_with_listed_owner=sum(r["owners_listed_2024"] > 0 for r in P), private_with_all_owners_ever_listed=sum(r["owners_ever_listed"] == len(r["owners"]) for r in P), ownership_not_checked=sum(not r["ownership_checked"] for r in T))
def suppliers():
    out = []
    for r in csv.DictReader(open(R/"code/beyond/input/top_suppliers_2026-12-17.csv", encoding="utf-8")):
        i = int(r["rank"]); k, q, g, row, s = OWNERS100.get(i, ("не разобран", "", "", None, "нет")); t = float(r["sum_kzt"])/1e9; n = int(r["contracts"])
        out.append(dict(rank=i, supplier=r["supplier"] or None, bin=r["bin"] or None, contracts=n, sum_kzt_bn=round(t, 3), avg_kzt_bn=round(t/n, 3), owner_kind=k, owners=[x for x in q.split(";") if x], group=g or None, forbes_row=row, ownership_checked=s not in ("нет", "GZ"), source_ids=["GZ"]+([s] if s not in ("нет", "GZ") else [])))
    return out
def supplier_periods(S):
    """Организации, попавшие в обе выгрузки: за все годы и за 2016–2025. Разница — 2026 год и договоры без указанного года."""
    m = {r["bin"]: r for r in S}; out = []
    for r in csv.DictReader(open(R/"code/beyond/input/suppliers_2016_2025_overlap.csv", encoding="utf-8")):
        a = m[r["bin"]]; n = int(r["contracts"]); t = round(float(r["sum_kzt"])/1e9, 3)
        out.append(dict(supplier=a["supplier"], bin=r["bin"], contracts_all=a["contracts"], contracts_2016_2025=n, contracts_rest=a["contracts"]-n, sum_all_bn=a["sum_kzt_bn"], sum_2016_2025_bn=t, sum_rest_bn=round(a["sum_kzt_bn"]-t, 3), source_ids=["GZ", "GZ10"]))
    return out
def supplier_years(S, G):
    """Строка без поставщика и группы владельцев по годам портала. Ноль не ставится: группа могла не дотянуть до первой сотни."""
    R_ = [dict(r, year=int(r["year"]), contracts=int(r["contracts"]), t=float(r["sum_kzt"])/1e9) for r in csv.DictReader(open(R/"code/beyond/input/top_suppliers_by_year.csv", encoding="utf-8"))]; ys = range(2016, 2027)
    u = {r["year"]: r for r in R_ if not r["supplier"]}; top = {y: sum(r["t"] for r in R_ if r["year"] == y) for y in ys}
    unnamed = [dict(year=y, top100_kzt_bn=round(top[y], 1), threshold_kzt_bn=round(min(r["t"] for r in R_ if r["year"] == y), 2), unnamed_rank=int(u[y]["rank"]) if y in u else None, unnamed_contracts=u[y]["contracts"] if y in u else None, unnamed_kzt_bn=round(u[y]["t"], 3) if y in u else None, unnamed_share=round(u[y]["t"]/top[y], 4) if y in u else None, source_ids=["GZY"]) for y in ys]
    b = {r["supplier"]: r["bin"] for r in S}; gy = []
    for g in G:
        m = {b[x] for x in g["suppliers"]}
        for y in ys:
            q = [r for r in R_ if r["year"] == y and r["bin"] in m]
            gy.append(dict(group=g["group"], in_forbes=g["in_forbes"], year=y, suppliers_in_top100=len(q), contracts=sum(r["contracts"] for r in q) if q else None, sum_kzt_bn=round(sum(r["t"] for r in q), 1) if q else None, source_ids=["GZY"]))
    return unnamed, gy
def supplier_groups(S):
    """Частные поставщики из первых двадцати, сложенные по группам владельцев."""
    m = defaultdict(list); [m[r["group"]].append(r) for r in S if r["owner_kind"] == P_]
    return sorted((dict(group=g, suppliers=[r["supplier"] for r in q], contracts=sum(r["contracts"] for r in q), sum_kzt_bn=round(sum(r["sum_kzt_bn"] for r in q), 1), owners=sorted({x for r in q for x in r["owners"]}), forbes_row=q[0]["forbes_row"], in_forbes="владелец не установлен" if not q[0]["owners"] else "да" if q[0]["forbes_row"] and 2026 in Y[q[0]["forbes_row"]] else "нет") for g, q in m.items()), key=lambda r: -r["sum_kzt_bn"])
def supplier_summary(S, G):
    A = sum(r["sum_kzt_bn"] for r in S); u = S[0]
    return dict(rows=len(S), total_kzt_bn=round(A, 1), unnamed_contracts=u["contracts"], unnamed_kzt_bn=u["sum_kzt_bn"], unnamed_share=round(u["sum_kzt_bn"]/A, 4), rows_without_bin=[r["rank"] for r in S if not r["bin"]], top20_private_groups=len(G), **{f"groups_{k}": [sum(g["in_forbes"] == v for g in G), round(sum(g["sum_kzt_bn"] for g in G if g["in_forbes"] == v), 1)] for k, v in (("listed", "да"), ("not_listed", "нет"), ("unknown", "владелец не установлен"))})
def main():
    D.mkdir(exist_ok=True); O = owners(); C = capture(O); B = by_company(O); T = taxpayers(); s = tax_summary(T); S = suppliers(); G = supplier_groups(S); Z = supplier_summary(S, G); UY, GY = supplier_years(S, G)
    i, b = next(c for c in C if c["frame"].startswith("только")), next(c for c in C if "банков" in c["frame"])
    gap = dict(banks=[b["ever_in_list"], b["people"]], insurers=[i["ever_in_list"], i["people"]], fisher_p=round(float(fisher_exact([[b["ever_in_list"], b["people"]-b["ever_in_list"]], [i["ever_in_list"], i["people"]-i["ever_in_list"]]])[1]), 4), note="Люди из одной семьи зависимы, поэтому p по людям занижено. Основной расчёт — по группам")
    f = families(O); (a, n), (c, m) = f["банк"], f["страховая"]; gap.update(groups_banks=[a, n], groups_insurers=[c, m], groups_fisher_p=round(float(fisher_exact([[a, n-a], [c, m-c]])[1]), 4))
    miss = [dict(person=r["person"], frame=r["frame"], companies=r["companies"], unsure=r["unsure"], source_ids=r["source_ids"]) for r in O if not r["ever_in_list"] and not r["foreign"]]
    for n, d in (("owners", O), ("capture", C), ("companies", B), ("top_taxpayers", T), ("top_taxpayers_summary", s), ("banks_vs_insurers", gap), ("missed_by_ranking", miss), ("suppliers_top100", S), ("suppliers_groups", G), ("suppliers_periods", supplier_periods(S)), ("suppliers_unnamed_by_year", UY), ("suppliers_groups_by_year", GY), ("suppliers_summary", Z), ("queue", [dict(company=a, contracts=b, owner="не установлен", source_ids=["GZ"]) for a, b in QUEUE]), ("sources", [dict(id=k, title=a, publisher=p, url=u, date=d) for k, (a, p, u, d) in SRC.items()])): save(n, d)
    return O, C, B, T, s, gap, miss
if __name__ == "__main__":
    for x in main()[1]: print(x)
