"""Ищет в файлах репозитория секреты, почту, телефоны и локальные пути."""
import pathlib, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parents[2]
P = {"токен": r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_\w{20,}|sk-[A-Za-z0-9-]{20,}|AKIA[0-9A-Z]{16}|xox[abp]-\w+|AIza[\w-]{30,}", "ключ": r"-----BEGIN [A-Z ]*PRIVATE KEY", "почта": r"[\w.+-]+@[\w-]+\.(?:com|kz|ru|org|net)\b", "телефон": r"\+7[ (]*7\d\d[ )-]*\d{3}", "ИИН": r"(?i)\bИИН\D{0,5}\d{12}", "локальный путь": r"/(?:home|Users)/[a-z]\w+/"}
bad = []
for f in subprocess.run(["git", "ls-files", "-z"], cwd=R, capture_output=True, text=True).stdout.split("\0"):
    if not f or f.endswith("check_public.py"): continue
    try: t = (R/f).read_text(encoding="utf-8")
    except (UnicodeDecodeError, FileNotFoundError): continue
    bad += [f"{f}: {k}: {m.group()[:12]}…" for k, p in P.items() for m in [re.search(p, t)] if m]
print("\n".join(bad) or "секретов и личных данных не найдено"); sys.exit(bool(bad))
