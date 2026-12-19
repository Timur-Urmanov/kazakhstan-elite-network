"""Финальный аудит: согласованность таблиц, отчётов и страниц, даты, единицы, источники, чужие данные.
Пишет reports/v7/AUDIT.md. Код возврата не ноль, если есть ошибка."""
import csv, json, pathlib, re, subprocess, sys
from collections import Counter
R = pathlib.Path(__file__).resolve().parents[2]; D = R/"data/elite"; TODAY = "2026-12-17"; out = []
L = lambda n: json.loads((D/f"{n}.json").read_text(encoding="utf-8")); T = lambda p: (R/p).read_text(encoding="utf-8")
def check(area, name, bad, note=""): out.append((area, name, not bad, note if not bad else "; ".join(map(str, list(bad)[:5])) if not isinstance(bad, bool) else note))
J = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(D.glob("*.json"))}
# --- согласованность
bad = []
for p in sorted(D.glob("*.csv")):
    d = J.get(p.stem)
    if not isinstance(d, list): bad.append(p.stem); continue
    q = list(csv.DictReader(open(p, encoding="utf-8-sig")))
    K = list(dict.fromkeys(k for r in d for k in r)) if d and isinstance(d[0], dict) else []
    if len(q) != len(d): bad.append(f"{p.stem}: {len(q)} и {len(d)} строк"); continue
    for a, b in zip(d, q):
        for k in K:
            v = a.get(k); w = "" if v is None else json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else str(v)
            x = b.get(k) or ""
            if w != x and not (isinstance(v, (list, dict)) and (x or not v)): bad.append(f"{p.stem}.{k}"); break
        else: continue
        break
check("согласованность", "CSV и JSON совпадают построчно", bad, f"{len(list(D.glob('*.csv')))} таблиц")
def page(p): s = T(p); i = s.index("const D=")+8; return json.JSONDecoder().raw_decode(s[i:])[0]
A, C = page("docs/v7/index.html"), page("docs/v7/cards.html"); check("согласованность", "данные страницы и инфографики одинаковы", A != C, "один и тот же набор")
pairs = {"vf": "value_flows", "vs": "value_sensitivity", "cv": "coverage", "rc": "recipient_shares", "of": "case_openai_facts", "ct": "causal_testability", "cm": "causal_models"}
check("согласованность", "данные страницы и JSON одинаковы", [k for k, t in pairs.items() if A[k] != J[t]], ", ".join(pairs.values()))
G = J["groups_by_date_retention"][-1]; t = f'{G["present"]} из {G["groups_2013"]}'; a = J["recipient_shares"][0]; u = f'{a["to_listed"]} из {a["known"]}'; o = J["origin_summary"]["by_degree"]["1. описаны первые деньги"]
check("согласованность", "главные числа в отчётах", [f for f, x in (("reports/v7/SUMMARY.md", t), ("reports/v7/SUMMARY.md", u), ("reports/v7/ITERATION_4.md", t), ("reports/v7/ERROR_HISTORY.md", u), ("README.md", u), ("README.md", t), ("RELEASE_NOTES_V7.md", u), ("RELEASE_NOTES_V7.md", t), ("README.en.md", f'{a["to_listed"]} of {a["known"]}')) if x not in T(f)], f"{t}; {u}")
check("согласованность", "число первых денег на карточке", f"у {o} из 127" not in T("docs/v7/cards.html"), str(o))
gone = ["21 из 36 групп", "$2 200", "из 36 групп"]; docs = [p for p in list((R/"docs").rglob("*.html"))+[R/"reports/v7"/n for n in ("SUMMARY.md", "TECHNICAL_REPORT.md", "ITERATION_4.md", "CASE_FREEDOM_OPENAI.md")]]
check("согласованность", "отозванных чисел нет в действующих текстах", [f"{p.name}: {g}" for p in docs for g in gone if g in p.read_text(encoding="utf-8")])
v = re.search(r"^version: (\S+)", T("CITATION.cff"), re.M).group(1); check("согласованность", "версия одинакова", [f for f in ("README.md", "README.en.md", "LICENSE-DATA.md", "RELEASE_NOTES_V7.md", "docs/index.html", "docs/v7/index.html") if v not in T(f)], v)
# --- даты и утечки
def dates(x): return [m for m in re.findall(r"\b(20\d\d-\d\d(?:-\d\d)?)\b", str(x))]
bad = [f'{n}: {m}' for n in ("asset_deals", "deal_details", "transfers", "akims", "officials", "case_openai_timeline", "privatisation_events") for r in J[n] for k, w in r.items() if k in ("date", "start", "end") for m in dates(w) if m > TODAY]
check("даты", "нет событий позже даты выпуска", bad, TODAY)
check("даты", "конец связи не раньше начала", [e["id"] for e in J["edges"] if e["end"] and e["end"] < e["start"]], f'{len(J["edges"])} связей')
check("даты", "срок должности не отрицательный", [x["person"] for x in J["akims"] if x["end"] and x["end"][:len(x["start"])] < x["start"]])
P = J["political_timing"]; x = next(r for r in P if r["variant"].startswith("существовали") and r["definition"].startswith("плюс приватизация")); check("даты", "расчёт без временной утечки", (x["linked_stayed"], x["linked_2013"], x["unlinked_stayed"], x["unlinked_2013"]) != (10, 19, 13, 31), "10 из 19 и 13 из 31")
# --- люди и группы
N = [n["label"] for n in J["nodes"]]; check("люди", "имена узлов не повторяются", [k for k, c in Counter(N).items() if c > 1], f"{len(N)} узлов")
pn = {}; [pn.setdefault(r["name"], set()).add(r["printed_name"]) for r in J["annual_panel"] if r["printed_name"]]
inv = Counter(p for s in pn.values() for p in s); check("люди", "одно печатное имя — один участник", [k for k, c in inv.items() if c > 1], f"{len(pn)} строк панели")
check("люди", "каждый участник ровно в одной группе за год", [f'{y}: {m}' for y in range(2013, 2027) for m, c in Counter(m for g in J["groups_by_date"] if g["year"] == y for m in g["members"]).items() if c > 1])
# --- знаменатели и единицы
X = J["annual_panel"]; cnt = Counter(r["year"] for r in X); check("единицы", "число строк рейтингов по годам", [f"{y}: {c}" for y, c in cnt.items() if c not in (49, 50, 75)], ", ".join(f"{y} — {c}" for y, c in sorted(cnt.items())))
check("единицы", "оценки в миллионах долларов правдоподобны", [(r["year"], r["name"]) for r in X if not 20 <= r["usd_m"] <= 12000], "от $20 до 12 000 млн")
bad = []
for d in J["deal_details"]:
    if d["price_usd_m"] is not None and d["price_original"] and d["currency"] == "KZT млрд" and not 120 < d["price_original"]*1000/d["price_usd_m"] < 560: bad.append(d["asset"])
check("единицы", "курс тенге в сделках правдоподобен", bad, "от 120 до 560 ₸ за $1")
check("единицы", "у каждой цены указано, за какую долю она заплачена", [d["asset"] for d in J["deal_details"] if d["price_usd_m"] is not None and not d["price_check"]], f'{sum(d["price_usd_m"] is not None for d in J["deal_details"])} цен')
bad = [f'{n}.{k}' for n, d in J.items() if isinstance(d, list) for r in d if isinstance(r, dict) for k, w in r.items() if (k.endswith("_share") or k in ("share", "by_count", "by_capital")) and isinstance(w, float) and not -1e-9 <= w <= 1+1e-9]
check("единицы", "доли лежат между 0 и 1", sorted(set(bad)))
# --- источники
S = {}; [S.update({s["id"]: s for s in J[n]}) for n in ("sources", "sources_v7", "sources_v7_3", "sources_v7_4")]
miss = sorted({f"{n}: {i}" for n, d in J.items() if isinstance(d, list) for r in d if isinstance(r, dict) for i in (r.get("source_ids") or []) if i not in S and i != "реестр"}); check("источники", "каждая ссылка на источник определена", miss, f"{len(S)} источников")
check("источники", "у источников есть адрес", [k for k, s in S.items() if not str(s.get("url", "")).startswith("http")])
E = J["edges"]; ev = Counter(e["evidence_class"] for e in E); lvl = Counter(d["document_level"] for d in J["deal_details"]); off = J["office_verification_summary"]["by_status"]
# --- чужие данные и личные сведения
tr = subprocess.run(["git", "ls-files"], cwd=R, capture_output=True, text=True).stdout.split("\n"); check("права", "исходные рейтинги из private не опубликованы", [f for f in tr if f.startswith("private/")])
check("права", "строки 2012 года не опубликованы", J["forbes_manifest"][0]["rows_published"] is not False)
F = {r["table"] for r in J["third_party_fields"]}; check("права", "таблицы с чужими оценками перечислены", sorted({"annual_panel", "trajectories", "forbes_panel", "wealth_history", "nodes"}-F), f"{len(F)} таблиц")
ref = subprocess.run(["git", "show", "bd5f0fb:data/elite/annual_panel.json"], cwd=R, capture_output=True, text=True); same = ref.returncode or json.loads(ref.stdout) == X; check("права", "строк рейтингов не добавлено после четвёртой итерации", not same, f"{len(X)} строк" + (" (история недоступна, сверено только число)" if ref.returncode else "")) if not ref.returncode or len(X) == 775 else check("права", "строк рейтингов не добавлено", True)
check("обвинения", "об иске SEC сказано, что обвинения не установлены", "Обвинения судом не установлены" not in T("reports/v7/CASE_FREEDOM_OPENAI.md"))
check("обвинения", "ссылок на Википедию в разборе случая нет", "ikipedia" in T("reports/v7/CASE_FREEDOM_OPENAI.md"))
W = re.compile(r"(?i)(?<!не )(?<!не является )\b(взятк|отмыва|мошенни|преступн)\w*"); bad = []
for f in ("reports/v7/SUMMARY.md", "reports/v7/ITERATION_4.md", "reports/v7/CASE_FREEDOM_OPENAI.md", "reports/v7/CAPITAL_ORIGINS.md", "README.md"): bad += [f"{f}: {m.group()}" for m in W.finditer(T(f))]
check("обвинения", "обвинительных слов в действующих отчётах нет", bad)
p = subprocess.run([sys.executable, str(R/"code/tools/check_public.py")], capture_output=True, text=True); check("личные данные", "секретов, почты, телефонов и номеров нет", p.returncode != 0, "check_public.py")
ok = sum(r[2] for r in out); esc = lambda s: str(s).replace("|", "/")
md = f"""# Финальный аудит версии {v}

Отчёт создаёт `code/tools/audit_release.py`. Проверки автоматические. Они не заменяют независимую сверку фактов человеком.

**Пройдено {ok} из {len(out)}.**

| Раздел | Проверка | Итог | Подробности |
|---|---|---|---|
""" + "".join(f"| {a} | {b} | {'пройдена' if c else '**ошибка**'} | {esc(d) or '—'} |\n" for a, b, c, d in out) + f"""
## Качество источников
| Что | Первичный документ | Остальное |
|---|---|---|
| Связи сети, {len(E)} | {ev.get('primary', 0)} | {'; '.join(f'{ {"secondary":"пресса и справки","testimony":"слова участников","unverified":"слабые источники"}.get(k, k)} — {c}' for k, c in ev.most_common() if k != 'primary')} |
| Сделки, {len(J['deal_details'])} | {lvl.get('первичный документ или отчётность', 0)} | пресса и справки — {lvl.get('пресса или справка', 0)} |
| Должности, {sum(off.values())} | {off.get('подтверждено указом или официальным сообщением', 0)+off.get('первичный документ', 0)} | только Википедия — {off.get('только Википедия', 0)}; остальное — пресса и слова участников |
| Первые деньги, 127 имён | 0 | описаны у {o} |

Это главное слабое место версии: автоматические проверки подтверждают, что расчёт верен, а не что верны сами факты.
"""
(R/"reports/v7/AUDIT.md").write_text(md, encoding="utf-8")
print("\n".join(f"{'да ' if c else 'НЕТ'} {a}: {b} — {d}" for a, b, c, d in out)); print(f"пройдено {ok} из {len(out)}"); sys.exit(ok != len(out))
