"""Сеть людей и фирм вокруг Народного банка, 1991–2006 (шаг 95): связи с периодом действия, карьеры, движение пакетов, нормы, сравнение моделей.

Данные — state/network.json; условия опровержения моделей записаны до поиска в state/network_prereg.json и не меняются.
Связь и её раскрытие — две разные даты. Состояние графа на любую дату даёт state_at().
"""
import json
import research_state as RSN
from joint_share import shown

TYPES = ("владение", "конечное владение", "управление", "представительство", "официальная аффилированность", "финансирование", "общий адрес", "профессиональная связь", "предполагаемая координация")
STRENGTH = ("документ", "слова участника", "утверждение стороны", "расчёт", "спорно", "косвенное", "предположение")
SOLID = ("документ", "слова участника")
MODELS = ("M1", "M2", "M3", "M4", "M5")
STATUS = ("выполнено подтверждено", "подтверждения не найдено", "не требовалось", "норма не прочитана", "не применимо")
KIND = ("человек", "фирма", "банк", "государство", "держатели", "акт")


def lo(d): return (d + "-01-01")[:10] if len(d) == 4 else (d + "-01")[:10]
def hi(d): return (d + "-12-31")[:10] if len(d) == 4 else (d + "-31")[:10]


def state_at(d, date, solid_only=False):
    """Связи, действовавшие на дату. known=False: связь тогда уже была, но раскрыта позже. exact=False: начало или конец не известны."""
    out = []
    for e in d["edges"]:
        a, b = e["valid_from"], e["valid_to"]
        if not a and not b: continue
        if a and lo(a) > hi(date): continue
        if b and hi(b) < lo(date): continue
        if not a and lo(b) > hi(date): continue
        # конец не назван: связь показана только на последнюю дату свидетельства
        if not b and hi(e["last_seen"]) < lo(date): continue
        if solid_only and e["strength"] not in SOLID: continue
        out.append(dict(e, known=lo(e["disclosed"]) <= hi(date), exact=bool(a and b)))
    return out


def data(claims, register, sources):
    d = RSN.load("network"); d["prereg"] = RSN.load("network_prereg"); C = {c["id"] for c in claims}; S = {s["id"]: s for s in sources}; ids = {h["id"] for h in register}
    assert set(d["hypotheses"]) <= ids, set(d["hypotheses"]) - ids
    N = {n["id"]: n for n in d["nodes"]}; assert len(N) == len(d["nodes"]) and all(n["kind"] in KIND for n in N.values())
    for i, e in enumerate(d["edges"], 1):
        e["id"] = f"E{i:03d}"; e.setdefault("last_seen", e["valid_to"] or e["valid_from"])
        assert e["from"] in N and e["to"] in N and e["type"] in TYPES and e["strength"] in STRENGTH and e["source"] in S and e["quote"] and e["disclosed"], e
        assert not (e["valid_from"] and e["valid_to"]) or lo(e["valid_from"]) <= hi(e["valid_to"]), e
        assert not e["type"] in ("владение", "конечное владение") or e["strength"] not in ("косвенное", "предположение") , e
    for p in d["positions"]: assert p["source"] in S and p["role"] and (not p["start"] or not p["end"] or lo(p["start"]) <= hi(p["end"])), p
    for m in d["moves"]:
        m["pct"] = shown(100 * m["shares"] / m["total"]) if m.get("shares") is not None and m.get("total") else m.get("pct"); assert m["source"] in S and m["base"], m
    for x in d["matrix"]: assert x["status"] in STATUS, x
    for x in d["models"]: assert x["model"] in MODELS and set(x["refs"]) <= C, (x["model"], set(x["refs"]) - C)
    assert [m["id"] for m in d["prereg"]["models"]] == list(MODELS) == [m["model"] for m in d["models"]]
    d["snapshots"] = {t: [dict(id=e["id"], known=e["known"], exact=e["exact"]) for e in state_at(d, t)] for t in d["dates"]}
    d["sources"] = {k: dict(title=S[k]["title"], url=S[k]["url"], published=S[k]["published"]) for k in sorted({x["source"] for g in ("edges", "positions", "moves") for x in d[g]})}
    return d


q = lambda s: str(s if s not in (None, "") else "—").replace("\n", " ").replace("|", "/")
tb = lambda head, rows: ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(q(c) for c in r) + " |" for r in rows]


def _head(d, title): return [f"# {title}", "", f"Шаг {d['step']}, {d['date']}. Сгенерировано из `code/history/state/network.json`.", ""]
def _span(a, b): return f"{a or '?'} — {b or '?'}" if a != b else a
def _link(d, k): return f"[{q(d['sources'][k]['title'])}]({d['sources'][k]['url']})"


def report(d):
    N = {n["id"]: n["name"] for n in d["nodes"]}; P = {m["id"]: m for m in d["prereg"]["models"]}
    r = _head(d, "Сеть людей и фирм вокруг Народного банка, 1991–2006")
    r += [f"**Вопрос.** {d['prereg']['question']}", "", f"**Ответ.** {d['answer']}", "", "Подробные таблицы: [карьеры](CAREERS_NETWORK.md), [движение пакетов](SHARE_MOVES.md), [нормы и сделки](REGULATORY_MATRIX.md). Граф с выбором даты: `docs/history/network.html`.", "", "## Главное", ""] + [f"{i}. {x}" for i, x in enumerate(d["findings"], 1)]
    r += ["", "## Пять моделей", "", "Условия опровержения записаны до поиска (`state/network_prereg.json`). Свидетельство, одинаково ожидаемое при двух моделях, не засчитано ни одной.", ""]
    r += tb(["Модель", "Оценка", "Сработало ли опровержение", "Изменилось за шаг"], [[f"{m['model']}. {P[m['model']]['name']}", m["verdict"], m["refutation"], m["change"]] for m in d["models"]])
    for m in d["models"]:
        r += ["", f"### {m['model']}. {P[m['model']]['name']}", "", P[m["model"]]["claim"], ""]
        for k, t in (("yes", "За"), ("no", "Против"), ("unexplained", "Не объясняет"), ("need", "Какой документ нужен")): r += [f"**{t}:**", ""] + [f"- {x}" for x in m[k]] + [""]
        r += [f"**Опровергнет:** {P[m['model']]['refuted_if']}.", "", "Записи: " + (", ".join(m["refs"]) or "—")]
    r += ["", "## Четыре разных вопроса о контроле", ""] + tb(["Дата", "Большинство голосов", "Экономический интерес", "Управление банком", "Юридическое владение"], [[x["date"], x["votes"], x["interest"], x["management"], x["legal"]] for x in d["control"]])
    r += ["", "## Чем круг отличается от случайного фона", ""] + tb(["Проверка", "Круг", "Контроль", "Вывод"], [[x["what"], x["circle"], x["control"], x["result"]] for x in d["baseline"]])
    r += ["", "## Связи", "", "Дата связи и дата её раскрытия — разные вещи. Общий адрес, переход человека и знакомство не означают контроль.", ""]
    r += tb(["№", "Кто", "С кем", "Тип", "Действовала", "Показана до", "Раскрыта", "Сила", "Цитата", "Ограничение", "Источник"], [[e["id"], N[e["from"]], N[e["to"]], e["type"], _span(e["valid_from"], e["valid_to"]), e["last_seen"], e["disclosed"], e["strength"], "«" + q(e["quote"]).strip("«»") + "»", e["limits"], _link(d, e["source"])] for e in d["edges"]])
    r += ["", "## Сколько связей видно на дату", ""] + tb(["Дата", "Всего", "Из них документ или слова участника", "Тогда уже были раскрыты"], [[t, len(v), sum(next(e for e in d["edges"] if e["id"] == x["id"])["strength"] in SOLID for x in v), sum(x["known"] for x in v)] for t, v in d["snapshots"].items()])
    r += ["", "## Противоречия", ""] + tb(["Вопрос", "Версии", "Состояние"], [[x["what"], " / ".join(x["versions"]), x["state"]] for x in d["contradictions"]])
    r += ["", "## Чего не нашли", ""] + tb(["Что искали", "Где", "Итог"], [[x["what"], x["where"], x["result"]] for x in d["negative"]])
    r += ["", "## Что запросить официально", ""] + tb(["Документ", "Где", "Какой вопрос решит"], [[x["document"], x["where"], x["resolves"]] for x in d["requests"]])
    r += ["", "## Исправления прежних шагов", ""] + [f"- {x}" for x in d["corrections"]] + ["", "## Независимый аудит", ""] + [f"- {x}" for x in d["audit"]] + ["", "## Ограничения", ""] + [f"- {x}" for x in d["limits"]]
    return "\n".join(r) + "\n"


def report_careers(d):
    r = _head(d, "Карьеры вокруг Народного банка, 1991–2006") + ["Только служебные роли. «Показано на» — дата, на которую это утверждает документ.", ""]
    for p in sorted({x["person"] for x in d["positions"]}):
        X = sorted((x for x in d["positions"] if x["person"] == p), key=lambda x: (x["start"] or x["end"] or x["as_of"] or "9999"))
        r += [f"## {p}", ""] + tb(["Начало", "Конец", "Организация", "Должность", "Точность", "Показано на", "Противоречие", "Источник"], [[x["start"], x["end"], x["org"], x["role"], x["precision"], x["as_of"], x["contradicts"], _link(d, x["source"])] for x in X]) + [""]
    return "\n".join(r) + "\n"


def report_moves(d):
    num = lambda v: f"{v:,}".replace(",", " ") if v is not None else "—"
    r = _head(d, "Движение пакетов акций Народного банка, 1998–2004") + ["Доля считается от числа, указанного в столбце «Знаменатель». Доля голосов и доля всего капитала — разные величины.", ""]
    r += tb(["Дата", "Держатель", "Акций", "Знаменатель", "База", "Доля", "Примечание", "Источник"], [[m["date"], m["holder"], num(m.get("shares")), num(m.get("total")), m["base"], (f"{m['pct']:.2f}%".replace(".", ",") if m["pct"] is not None else "—"), m["note"], _link(d, m["source"])] for m in d["moves"]])
    r += ["", "## Откуда могли взяться 12 457 117 акций «Алмэкса» (31.01–26.06.2002)", ""] + tb(["Вариант", "Проходит арифметически", "Почему"], [[x["option"], x["fits"], x["why"]] for x in d["origin_1246"]])
    return "\n".join(r) + "\n"


def report_matrix(d):
    r = _head(d, "Нормы и сделки с акциями Народного банка, 1997–2004") + ["Нормы не применяются назад. Если подтверждение не найдено, это не доказывает нарушения: документ мог просто не публиковаться.", ""]
    r += tb(["Дата", "Сделка", "Держатель", "Доля", "Норма", "Что требовалось", "Что найдено", "Статус", "Примечание"], [[x["date"], x["deal"], x["holder"], x["stake_basis"], x["norm"], x["required"], x["found_evidence"], x["status"], x["note"]] for x in d["matrix"]])
    return "\n".join(r) + "\n"


def page(d):
    """Самодостаточная страница: граф на выбранную дату, сплошные линии — документ, пунктир — косвенное."""
    slim = dict(step=d["step"], date=d["date"], dates=d["dates"], nodes=d["nodes"], snapshots=d["snapshots"], sources=d["sources"], date_notes=d["date_notes"],
                edges=[{k: e[k] for k in ("id", "from", "to", "type", "valid_from", "valid_to", "last_seen", "disclosed", "strength", "quote", "limits", "source")} for e in d["edges"]])
    return (RSN.ST / "network_page.html").read_text(encoding="utf-8").replace("/*DATA*/null", json.dumps(slim, ensure_ascii=False).replace("</", "<\\/"))
