# Как воспроизвести

## Сначала выберите версию

Не смешивайте код и данные разных тегов. Используйте отдельную рабочую копию или `git worktree`.

### v7 — основной выпуск

```bash
git clone --branch v7.0.0 https://github.com/Timur-Urmanov/kazakhstan-elite-network.git elite-v7
cd elite-v7
pip install -r requirements.txt
python3 code/tools/rebuild.py
for d in code/*/tests; do python3 -m pytest -q "$d" || exit 1; done
python3 code/tools/check_rebuild.py
python3 code/tools/audit_release.py
```

См. [инструкцию версии](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/v7.0.0/REPRODUCE.md).

### v8 — Beyond Forbes

```bash
git clone --branch v8.0.0-beta.1 https://github.com/Timur-Urmanov/kazakhstan-elite-network.git elite-v8
cd elite-v8
pip install -r requirements.txt
python3 code/tools/rebuild.py
python3 code/beyond/build.py && python3 code/beyond/report.py
python3 code/procurement/build.py && python3 code/procurement/report.py
for d in code/*/tests; do python3 -m pytest -q "$d" || exit 1; done
python3 code/tools/check_rebuild.py
python3 code/tools/audit_release.py
```

Историческая ветка ещё развивается: для неё фиксируйте SHA, смотрите [CI](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/research/privatization-archives/.github/workflows/ci.yml). Не выдавайте рабочую ветку за релиз.

## Воспроизведение исторической v6

Нужны Python 3.13, Node.js 22 и gcc. Сеть нужна только для установки библиотек.

```bash
git clone --branch v6.0.0-beta.1 https://github.com/Timur-Urmanov/kazakhstan-elite-network.git elite-v6
cd elite-v6
pip install -r requirements.txt
python3 code/elite/src/layout.py   # координаты карты
python3 code/elite/src/build.py    # таблицы в data/elite, около 3 минут
python3 code/elite/src/page.py     # docs/index.html
python3 code/elite/src/docs.py     # отчёт, словарь, источники
python3 -m pytest code/elite/tests
python3 code/tools/check_rebuild.py   # сравнивает результат с опубликованными данными
```

Случайные числа имеют постоянное зерно, поэтому результаты должны совпасть. Координаты карты на другом процессоре могут немного отличаться, на расчёты они не влияют.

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
git checkout turlov-v1.1-beta
python3 code/turlov/src/build.py && python3 code/turlov/src/page.py && python3 code/turlov/src/docs.py
python3 -m pytest code/turlov/tests
```

## Пересборка main и сайта

Нужны Python 3.13, Node.js 22 и gcc. Используйте команды v7 выше в клоне `main`. Порядок этапов: `layout` → `build` → `stage7` → `stage8` → `stage9` → `stage10` → `page` → `docs` → `docs7` → `docs8` → `docs9` → `docs10`. Координаты карты могут отличаться на другой архитектуре; расчёты от них не зависят.

```bash
git fetch --depth 1 origin refs/tags/turlov-v1.1-beta
python3 code/tools/assemble_site.py _site FETCH_HEAD
```

Сайт собирается в `_site`: главная страница, карта, динамика, инфографика и зафиксированный кейс Турлова. CI проверяет ссылки и загружает ровно этот артефакт; деплой выполняется только после успеха всей сборки `main`. V8 и исторические материалы доступны отдельными ссылками.
