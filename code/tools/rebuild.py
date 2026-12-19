"""Полная пересборка таблиц, страниц и отчётов по порядку."""
import os, pathlib, subprocess, sys, time
# одинаковые ядра OpenBLAS: иначе координаты карты зависят от процессора
ENV = {"OPENBLAS_CORETYPE": "Haswell", "OPENBLAS_NUM_THREADS": "1", **os.environ}
S = pathlib.Path(__file__).resolve().parents[1]/"elite/src"
for n in "layout build stage7 stage8 stage9 stage10 page docs docs7 docs8 docs9 docs10".split():
    t = time.time(); subprocess.run([sys.executable, str(S/f"{n}.py")], check=True, stdout=subprocess.DEVNULL, env=ENV); print(f"{n}: {time.time()-t:.0f} с", flush=True)
