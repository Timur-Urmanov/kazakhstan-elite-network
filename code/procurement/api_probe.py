"""Читает карточки договоров через официальный API портала. Нужен собственный токен в переменной GOSZAKUP_TOKEN.
Не проверено на живом сервисе: токена у проекта нет. Адрес метода взят из документации OWS v3.
Запуск: GOSZAKUP_TOKEN=... python code/procurement/api_probe.py 050740000618/240054/03"""
import json, os, sys, urllib.parse, urllib.request
BASE = "https://ows.goszakup.gov.kz/v3/contract/number/?number="
KEEP = ("id", "parent_id", "root_id", "contract_number_sys", "trd_buy_number_anno", "ref_contract_type_id", "ref_contract_status_id", "fin_year", "sign_date", "contract_sum_wnds", "fakt_sum_wnds", "ref_currency_code", "supplier_id", "supplier_biin", "customer_bin")
def supplier_state(c):
    """Различает ноль, null и отсутствие поля: это разные дефекты."""
    if "supplier_id" not in c: return "поля supplier_id нет"
    if c["supplier_id"] is None: return "supplier_id = null"
    if c["supplier_id"] == 0: return "supplier_id = 0"
    return "идентификатор есть, БИН/ИИН пуст" if not c.get("supplier_biin") else "поставщик указан"
def safe(c):
    b = str(c.get("supplier_biin") or ""); z = {k: c[k] for k in KEEP if k in c}
    if len(b) == 12 and b[4] in "0123": z["supplier_biin"] = "ИИН скрыт"
    return dict(z, supplier_state=supplier_state(c))
def main(numbers):
    t = os.environ.get("GOSZAKUP_TOKEN") or sys.exit("Нет токена. Как его получить: reports/v8/procurement/API_ACCESS.md")
    for n in numbers:
        with urllib.request.urlopen(urllib.request.Request(BASE+urllib.parse.quote(n, safe=""), headers={"Authorization": "Bearer "+t}), timeout=60) as r: d = json.load(r)
        for c in d.get("items", [d]) if isinstance(d, dict) else d: print(json.dumps(safe(c), ensure_ascii=False))
if __name__ == "__main__": main(sys.argv[1:])
