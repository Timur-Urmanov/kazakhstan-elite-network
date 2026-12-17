# Как воспроизвести

Нужны Python 3.13, Node.js 22 и gcc. Сеть нужна только для установки библиотек.

```bash
git clone https://github.com/Timur-Urmanov/kazakhstan-elite-network
cd kazakhstan-elite-network
pip install -r requirements.txt
python3 code/tools/rebuild.py         # 12 шагов по порядку, около 4 минут
python3 -m pytest code/elite/tests
python3 code/tools/check_rebuild.py   # сравнивает таблицы с опубликованными
python3 code/tools/audit_release.py   # финальный аудит, отчёт в reports/v7/AUDIT.md
```

Случайные числа имеют постоянное зерно, поэтому результаты должны совпасть. Координаты карты зависят от процессора: без настройки точки сдвигаются до 74 единиц. Поэтому `rebuild.py` включает одни и те же ядра OpenBLAS. На процессорах другой архитектуры сдвиг останется, на расчёты он не влияет.

## Шаги сборки
`layout` → `build` → `stage7` → `stage8` → `stage9` → `stage10` → `page` → `docs` → `docs7` → `docs8` → `docs9` → `docs10`. Порядок важен: каждый этап читает таблицы предыдущих. Список рейтинга 2012 года для сборки не нужен, используются только производные показатели.

## Сайт
```bash
git fetch origin research/turlov
python3 code/tools/assemble_site.py _site
```
Команда складывает в `_site` обе страницы этой ветки и страницу о Турлове, добавляет общую навигацию и проверяет ссылки. Страницы берут шрифт с Google Fonts, без сети подставится системный.

## Прежние версии
Каждый тег запускается отдельно, в исходной раскладке файлов:

```bash
git checkout archive/v5   # или тег v5.0.0
pip install networkx==3.7 numpy scipy pytest
python3 src/layout.py && python3 src/build.py && python3 src/page.py
python3 -m pytest tests
```

## Ветка о Тимуре Турлове
```bash
git checkout research/turlov
python3 code/turlov/src/build.py && python3 code/turlov/src/page.py && python3 code/turlov/src/docs.py
python3 -m pytest code/turlov/tests
```
