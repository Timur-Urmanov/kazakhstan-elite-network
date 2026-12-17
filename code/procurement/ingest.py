"""Готовит исходные выгрузки портала к публикации: убирает ИИН и имена частных лиц, считает SHA-256.
Запуск один раз: python code/procurement/ingest.py <папка с выгрузками>. Папка с оригиналами в репозиторий не входит."""
import hashlib, html, json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[2]; OUT = R/"data/procurement/raw"; MASK = "частное лицо или ИП, имя и ИИН скрыты"
sha = lambda b: hashlib.sha256(b).hexdigest()
def main(src):
    L = []
    for p in sorted(pathlib.Path(src).glob("*top_suppliers*.xls")):
        b = p.read_bytes(); s = b.decode("utf-8"); t = html.unescape(re.search(r"<title[^>]*>([^<]*)", s)[1]).strip(); ys = re.findall(r"20\d\d", t); n = 0
        def clean(m):
            nonlocal n
            r = m[0]; c = re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)
            if len(c) < 5 or not re.fullmatch(r"\d{4}[0-3]\d{7}", c[2].strip()): return r
            n += 1; return re.sub(r'data-id="\d+"', 'data-id=""', r).replace(c[1], MASK, 1).replace(c[2], "", 1)
        z = re.sub(r"<tr data-id.*?</tr>", clean, s, flags=re.S); by_sum = "суммой" in t
        name = f"top100_sum_{ys[0] if len(ys) == 1 else 'all_years'}.xls" if by_sum else None
        if name: (OUT/name).write_bytes(z.encode("utf-8"))
        L.append(dict(original=re.sub(r"^[0-9a-f]{8}-", "", p.name), title=t, original_sha256=sha(b), published=name, published_sha256=sha(z.encode("utf-8")) if name else None, rows_masked=n, note="без изменений" if name and not n else "скрыты данные частных лиц" if name else "не публикуется: рейтинг по числу договоров, много частных лиц с ИИН"))
    L.sort(key=lambda r: r["published"] or "~"); (R/"data/procurement/raw_manifest.json").write_text(json.dumps(L, ensure_ascii=False, indent=1)+"\n", encoding="utf-8")
    for r in L: print(r["published"], r["rows_masked"], r["title"][-40:])
if __name__ == "__main__": main(sys.argv[1])
