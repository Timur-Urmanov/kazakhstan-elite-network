"""Проверяет, зависит ли попадание владельца в рейтинг от размера компании.
Список 75 крупнейших частных компаний взят у Forbes Kazakhstan и не публикуется: он лежит в private/.
В репозиторий попадают только сводные числа. Запуск: python code/beyond/companies75.py"""
import csv, json, pathlib, random
from collections import defaultdict
from scipy.stats import fisher_exact, mannwhitneyu
R = pathlib.Path(__file__).resolve().parents[2]; SRC = R/"private/companies75_2026.csv"; OUT = R/"data/beyond/companies75_summary.json"
def main():
    Y = defaultdict(dict)
    for r in json.loads((R/"data/elite/annual_panel.json").read_text(encoding="utf-8")): Y[r["name"]][r["year"]] = r["usd_m"]
    Q = [dict(rank=int(r["rank"]), revenue=float(r["revenue"]), group=r["group"], rows=[x for x in r["rows"].split(";") if x]) for r in csv.DictReader(open(SRC, encoding="utf-8"), delimiter="|")]
    unknown = [r for r in Q if r["rows"] == ["?"]]; K = [r for r in Q if r["rows"] != ["?"]]
    for r in K:
        assert all(x in Y for x in r["rows"]), r["rows"]; r["now"] = any(2026 in Y[x] for x in r["rows"]); r["ever"] = bool(r["rows"])
    def band(q, key, cuts):
        return [dict(band=n, companies=len(z), listed_2026=sum(r["now"] for r in z), ever_listed=sum(r["ever"] for r in z)) for n, f in cuts for z in [[r for r in q if f(r[key])]]]
    first = {}; [first.setdefault(r["group"], r) for r in sorted(K, key=lambda r: -r["revenue"])]; G = list(first.values())
    a, b = [r["revenue"] for r in G if r["now"]], [r["revenue"] for r in G if not r["now"]]; hi = [r for r in G if r["revenue"] >= 100]; lo = [r for r in G if r["revenue"] < 100]
    t = [[sum(r["now"] for r in z), sum(not r["now"] for r in z)] for z in (hi, lo)]
    d = dict(companies=len(Q), owner_unknown=len(unknown), owner_groups=len(G), list_threshold_usd_m=min(v[2026] for v in Y.values() if 2026 in v), list_people_2026=sum(2026 in v for v in Y.values()),
        companies_by_rank=band(K, "rank", [("1–25", lambda x: x <= 25), ("26–50", lambda x: 26 <= x <= 50), ("51–75", lambda x: x > 50)]),
        groups_by_revenue=band(G, "revenue", [("от 200 млрд ₸", lambda x: x >= 200), ("100–200 млрд ₸", lambda x: 100 <= x < 200), ("меньше 100 млрд ₸", lambda x: x < 100)]),
        median_revenue_listed=sorted(a)[len(a)//2], median_revenue_not_listed=sorted(b)[len(b)//2], mannwhitney_p=float(f"{mannwhitneyu(a, b).pvalue:.2g}"), over_under_100bn=t, fisher_p=float(f"{fisher_exact(t)[1]:.2g}"), note="Одна группа владельцев считается один раз, по самой большой компании")
    OUT.write_text(json.dumps(d, ensure_ascii=False, indent=1)+"\n", encoding="utf-8"); return d
if __name__ == "__main__": print(json.dumps(main(), ensure_ascii=False, indent=1))
