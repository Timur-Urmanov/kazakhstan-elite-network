"""Assemble the verified v7 site and pinned Turlov snapshot; check local routes.

python code/tools/assemble_site.py [_site] [git ref for turlov-v1.1-beta]
Generated docs are not edited; navigation is added only to the Pages artifact.
"""
import io
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tarfile

R = pathlib.Path(__file__).resolve().parents[2]
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else R / "_site").resolve()
TURLOV_SHA = "043f1e78cfd5ce144f3cc3bdf0e80b323e6df7da"
REF = sys.argv[2] if len(sys.argv) > 2 else "turlov-v1.1-beta"
sha = subprocess.check_output(["git", "rev-parse", f"{REF}^{{commit}}"], cwd=R, text=True).strip()
if sha != TURLOV_SHA:
    raise SystemExit("Turlov release SHA differs from the pinned snapshot")
if OUT == R or OUT in R.parents or OUT == R / "docs" or R / "docs" in OUT.parents:
    raise SystemExit("Unsafe site output directory")
if OUT.exists():
    shutil.rmtree(OUT)
shutil.copytree(R / "docs", OUT)
shutil.move(OUT / "index.html", OUT / "network.html")
shutil.move(OUT / "portal.html", OUT / "index.html")
archive = subprocess.check_output(["git", "archive", sha, "docs/turlov"], cwd=R)
with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
    for member in tar.getmembers():
        if member.isfile():
            rel = pathlib.PurePosixPath(member.name).relative_to("docs")
            if ".." in rel.parts:
                raise SystemExit("Unsafe archive path")
            target = OUT / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(tar.extractfile(member).read())

ROUTES = [
    ("index.html", "Все исследования"),
    ("network.html", "Карта связей"),
    ("v7/index.html", "Динамика капитала"),
    ("v7/cards.html", "Инфографика"),
    ("turlov/index.html", "Турлов (бета)"),
]
STYLE = """<style>.ken-nav{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;padding:12px 20px;background:#122e48;color:white;font:600 14px/1.5 system-ui,sans-serif}.ken-nav a{color:white;text-decoration:none;padding:4px 0}.ken-nav a:hover,.ken-nav a:focus-visible{text-decoration:underline}.ken-nav a[aria-current=page]{border-bottom:2px solid #e9bf72}.ken-nav a:focus-visible{outline:2px solid #e9bf72;outline-offset:3px}</style>"""
for rel, _ in ROUTES:
    page = OUT / rel
    if not page.is_file():
        raise SystemExit(f"Required site page missing: {rel}")
    content = page.read_text(encoding="utf-8")
    links = []
    for dest, label in ROUTES:
        href = os.path.relpath(OUT / dest, page.parent).replace(os.sep, "/")
        current = ' aria-current="page"' if dest == rel else ""
        links.append(f'<a href="{href}"{current}>{label}</a>')
    nav = STYLE + '<nav class="ken-nav" aria-label="Разделы исследования">' + "".join(links) + "</nav>"
    content, count = re.subn(r'<nav class="sn"[^>]*>.*?</nav>', lambda _: nav, content, count=1, flags=re.S)
    if not count:
        content, count = re.subn(r"<body(?:\s[^>]*)?>", lambda m: m[0] + nav, content, count=1)
        if not count:
            raise SystemExit(f"No body: {rel}")
    page.write_text(content, encoding="utf-8")

bad = []
for page in OUT.rglob("*.html"):
    for url in re.findall(r'(?:href|src)="([^"$#]+)', page.read_text(encoding="utf-8")):
        if not re.match(r"[a-z]+:|//", url) and not (page.parent / url.split("#")[0]).exists():
            bad.append(f"{page.relative_to(OUT)}: {url}")
print("сайт собран:", OUT, "| неработающие внутренние ссылки:", bad or "нет")
sys.exit(bool(bad))
