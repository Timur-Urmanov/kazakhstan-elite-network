"""Собирает сайт: страницы этой ветки, страница ветки research/turlov и общая навигация. Затем проверяет внутренние ссылки.
Запуск: python code/tools/assemble_site.py [папка] [ссылка git на ветку о Турлове]"""
import io, pathlib, re, shutil, subprocess, sys, tarfile
R = pathlib.Path(__file__).resolve().parents[2]; out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else R/"_site"); ref = sys.argv[2] if len(sys.argv) > 2 else "origin/research/turlov"
if out.exists(): shutil.rmtree(out)
shutil.copytree(R/"docs", out)
a = subprocess.run(["git", "archive", ref, "docs/turlov"], cwd=R, capture_output=True, check=True).stdout
for m in (t := tarfile.open(fileobj=io.BytesIO(a))).getmembers():
    if m.isfile(): p = out/pathlib.PurePosixPath(m.name).relative_to("docs"); p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(t.extractfile(m).read())
v = (out/"v7/index.html").read_text(encoding="utf-8"); css = re.search(r"\.sn\{.*", v).group(); nav = re.search(r'<nav class="sn".*?</nav>', v).group()
nav = nav.replace(" aria-current=page", "").replace('turlov/index.html">', 'turlov/index.html" aria-current=page>')
f = out/"turlov/index.html"; s = f.read_text(encoding="utf-8"); assert "<body>" in s and 'class="sn"' not in s
f.write_text(s.replace("<body>", f"<body><style>{css}</style>{nav}", 1), encoding="utf-8")
bad = []
for h in out.rglob("*.html"):
    for u in re.findall(r'(?:href|src)="([^"$#]+)', re.sub(r"<script\b.*?</script>", "", h.read_text(encoding="utf-8"), flags=re.S)):   # в коде страниц адреса собираются на ходу, это не ссылки
        if not re.match(r"[a-z]+:|//", u) and not (h.parent/u.split("#")[0]).exists(): bad.append(f"{h.relative_to(out)}: {u}")
print("сайт собран:", out, "| неработающие внутренние ссылки:", bad or "нет"); sys.exit(bool(bad))
