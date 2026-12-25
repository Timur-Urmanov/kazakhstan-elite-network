"""Ищет в файлах репозитория секреты, почту, телефоны и локальные пути."""
import pathlib, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parents[2]
P = {"токен": r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_\w{20,}|(?<![A-Za-z0-9])sk-[A-Za-z0-9-]{20,}|AKIA[0-9A-Z]{16}|xox[abp]-\w+|AIza[\w-]{30,}", "ключ": r"-----BEGIN [A-Z ]*PRIVATE KEY", "почта": r"[\w.+-]+@[\w-]+\.(?:com|kz|ru|org|net)\b", "телефон": r"\+7[ (-]*7\d\d[ )-]*\d{3}[ -]*\d\d[ -]*\d\d(?!\d)", "ИИН": r"(?i)\bИИН\D{0,5}\d{12}", "локальный путь": r"/(?:home|Users)/[a-z]\w+/"}
# A published source has a URL path /home/article/, not a local home directory.
# Exclude only the exact public URLs from the local-path rule; all secret/PII checks still see it.
PUBLIC_ARTICLES = ("https://www.ogj.com/home/article/17234182/oil-pipelines-on-tap-to-connect-fields-in-western-kazakhstan",
                   "https://www.ogj.com/home/article/17293340/part-1-geology-and-field-development-financial-economics-of-the-arman-oil-field-in-kazakhstan",
                   "https://www.ogj.com/home/article/17215786/kazakh-recovery-lifts-hurricane-tests-creditors",
                   "https://www.ogj.com/home/article/17241804/fsu-megadeal-action-suddenly-heating-up",
                   "https://www.ogj.com/home/article/17241969/bg-agip-to-sell-texaco-stake-in-karachaganak",
                   "https://www.ogj.com/home/article/17220543/us-independent-presses-kazakh-ed-ventures")
# Public library title contains the substring sk-i-kustanaj, not an API key.
PUBLIC_KDZ_ARTICLE = "https://elib.skolib.kz/novosti/vedenko-v-po-puti-tekhnicheskogo-progressa-omsk-i-kustanaj-kazakhstanskaya-pravda-2003-g-22-aprelya-208"
bad = []
def plain(t):
    for u in PUBLIC_ARTICLES: t = t.replace(u, "")
    return t
for f in subprocess.run(["git", "ls-files", "-z"], cwd=R, capture_output=True, text=True).stdout.split("\0"):
    if not f or f.endswith("check_public.py"): continue
    try: t = (R/f).read_text(encoding="utf-8")
    except (UnicodeDecodeError, FileNotFoundError): continue
    bad += [f"{f}: {k}: {m.group()[:12]}…" for k, p in P.items() for m in [re.search(p, plain(t) if k == "локальный путь" else t.replace(PUBLIC_KDZ_ARTICLE, "") if k == "токен" else t)] if m]
print("\n".join(bad) or "секретов и личных данных не найдено"); sys.exit(bool(bad))
