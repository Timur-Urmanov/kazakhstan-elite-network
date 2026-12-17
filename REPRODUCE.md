# Как воспроизвести

Нужны Python 3.13, Node.js 22 и gcc. Сеть нужна только для установки библиотек.

```bash
git clone https://github.com/Timur-Urmanov/kazakhstan-elite-network
cd kazakhstan-elite-network
pip install -r requirements.txt
python3 code/elite/src/layout.py   # координаты карты
python3 code/elite/src/build.py    # таблицы в data/elite, около 3 минут
python3 code/elite/src/stage7.py   # ежегодная панель, связи на дату прогноза
python3 code/elite/src/page.py     # docs/index.html
python3 code/elite/src/stage8.py   # концентрация, модели выхода, судьба активов
python3 code/elite/src/stage9.py   # происхождение, сделки, группы по датам, причинные модели
python3 code/elite/src/stage10.py  # цены и контроль, действующая связь, покрытие
python3 code/elite/src/docs7.py    # отчёты и страница версии 7
python3 code/elite/src/docs8.py    # отчёт второй итерации, история ошибки
python3 code/elite/src/docs9.py    # отчёты третьей итерации
python3 code/elite/src/docs10.py   # отчёты четвёртой итерации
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
git checkout research/turlov
python3 code/turlov/src/build.py && python3 code/turlov/src/page.py && python3 code/turlov/src/docs.py
python3 -m pytest code/turlov/tests
```
