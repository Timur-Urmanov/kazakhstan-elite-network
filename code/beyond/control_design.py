"""Подбор пар для контрольной группы. Правило задано до сбора сведений.
Запуск: python code/beyond/control_design.py (нужен закрытый файл private/companies75_2026.csv)."""
import csv, json, math, pathlib
from collections import defaultdict
R = pathlib.Path(__file__).resolve().parents[2]
def pairs(n=10, top=130.0):
    """Группы владельцев с выручкой крупнейшей компании до 130 млрд ₸; ближайшая по логарифму выручки пара без повторов."""
    Y = defaultdict(set); [Y[r["name"]].add(r["year"]) for r in json.loads((R/"data/elite/annual_panel.json").read_text(encoding="utf-8"))]; G = {}
    for r in csv.DictReader(open(R/"private/companies75_2026.csv", encoding="utf-8"), delimiter="|"):
        if r["rows"] == "?": continue
        v = float(r["revenue"])
        if r["group"] not in G or v > G[r["group"]][0]: G[r["group"]] = (v, int(r["rank"]), any(2026 in Y[x] for x in r["rows"].split(";") if x))
    a = [(v, k, g) for g, (v, k, l) in G.items() if l and v <= top]; b = [(v, k, g) for g, (v, k, l) in G.items() if not l and v <= top]
    D = sorted((abs(math.log(x[0]/y[0])), x[1], y[1], x, y) for x in a for y in b); out = []; used = set()
    for d, _, _, x, y in D:
        if x[2] in used or y[2] in used: continue
        out.append((x, y, round(d, 3))); used |= {x[2], y[2]}
        if len(out) == n: break
    return out
if __name__ == "__main__":
    for x, y, d in pairs(): print(x, y, d)
