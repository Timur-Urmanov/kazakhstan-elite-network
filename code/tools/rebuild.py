"""Полная пересборка таблиц, страниц и отчётов по порядку."""
import pathlib, subprocess, sys, time
S = pathlib.Path(__file__).resolve().parents[1]/"elite/src"
for n in "layout build stage7 stage8 stage9 stage10 page docs docs7 docs8 docs9 docs10".split():
    t = time.time(); subprocess.run([sys.executable, str(S/f"{n}.py")], check=True, stdout=subprocess.DEVNULL); print(f"{n}: {time.time()-t:.0f} с", flush=True)
