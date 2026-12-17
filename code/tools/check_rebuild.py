"""Сравнивает пересобранные данные с опубликованными в HEAD. Координаты карты не сравниваются."""
import json, math, pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parents[2]; SKIP = {"layout.json", "page_data.json"}; bad = []
def same(a, b):
    if isinstance(a, bool) or isinstance(b, bool) or a is None or b is None: return a is b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)): return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-6)
    if type(a) != type(b): return False
    if isinstance(a, dict): return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list): return len(a) == len(b) and all(map(same, a, b))
    return a == b
files = [f for f in sorted((R/"data").glob("*/*.json")) if f.name not in SKIP]
for f in files:
    old = subprocess.run(["git", "show", f"HEAD:{f.relative_to(R).as_posix()}"], cwd=R, capture_output=True)
    if old.returncode or not same(json.loads(old.stdout), json.loads(f.read_text(encoding="utf-8"))): bad.append(f.name)
print(f"таблиц: {len(files)}, отличаются: {bad or 'нет'}"); sys.exit(bool(bad))
