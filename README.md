# Сеть элиты Казахстана, 1991–2026

[![CI](https://github.com/Timur-Urmanov/kazakhstan-elite-network/actions/workflows/ci.yml/badge.svg)](https://github.com/Timur-Urmanov/kazakhstan-elite-network/actions/workflows/ci.yml) · [English](README.en.md) · [Интерактивная страница](https://timur-urmanov.github.io/kazakhstan-elite-network/) · [Отчёт о сети](reports/elite/REPORT.md) · [Отчёт о динамике](reports/v7/SUMMARY.md)

> **Предварительная версия 7.0.0-beta.1, открыта для независимой проверки.** Независимой проверки ещё не было. Ошибки возможны, исправления с источником приветствуются: [CONTRIBUTING.md](CONTRIBUTING.md).

Открытый реестр связей между участниками рейтингов Forbes Kazakhstan, компаниями и государственными органами. 478 связей, 291 узел, у каждой связи есть источник. Все расчёты можно запустить заново.

> **Что значит «элита» в этом проекте.** Это публично видимая экономическая элита по версии Forbes Kazakhstan. Владельцы, которых редакция не нашла или не смогла оценить, сюда не входят. Выводы относятся к рейтингу, а не ко всем крупным собственникам страны.

> **Ветка версии 8.** Здесь начата [выборка крупных собственников без опоры на Forbes](reports/v8/BEYOND_FORBES.md) и [пробное сравнение с контрольной группой](reports/v8/CONTROL_GROUP.md). Данные — в `data/beyond`, код — в `code/beyond`. Отдельно идёт [аудит данных о госзакупках](reports/v8/procurement/PROCUREMENT_DATA_AUDIT.md).
>
> **Структурный анализ графа.** [Что видно по всей сети](reports/graph/SUMMARY.md), [все отчёты](reports/graph/README.md), метод — [METHOD.md](code/graph/METHOD.md).
>
> **Истории групп капитала.** [Хронологии с самого раннего документа](reports/graph/15_HISTORIES.md), [сделки с обеих сторон](reports/graph/16_DEALS_BOTH_SIDES.md), [где мало изучено](reports/graph/12_FRONTIER.md).
>
> **Финансовая ревизия.** [Кто получил выгоду и кто понёс убыток](reports/forensic/README.md), метод — [METHOD.md](code/forensic/METHOD.md). Умысел не доказан ни в одном случае.
>
> **Ошибка загрузчика.** [Какие сайты мы закрыли сами и что это изменило](reports/methodology/ACCESS_DEFECT.md): разбор от 24.12.2026, правила доступа, показатели до и после.
>
> **Избирательность закона.** [Выступление президента 11 июля 2001 года, участники встречи, дела и доводы за и против](reports/history/SELECTIVE_ENFORCEMENT.md). Отсутствие уголовного дела не считается доводом ни за, ни против законности капитала.
>
> **Ветка зарубежных архивов.** [Приватизация 1991–2012](reports/history/PRIVATIZATION_1991_2012.md), [первые капиталы](reports/history/CAPITAL_ORIGINS_HISTORICAL.md), [источники](reports/history/HISTORICAL_ARCHIVES.md), [пробелы](reports/history/ARCHIVE_GAPS.md), [сравнение с версиями 7 и 8](reports/history/COMPARISON_WITH_V8.md). Второй проход: [банки](reports/history/BANKING_HISTORY_1991_2012.md), [их приватизация](reports/history/BANK_PRIVATIZATION.md), [чем платили за активы](reports/history/CAPITAL_FINANCING.md), [господдержка](reports/history/STATE_SUPPORT_HISTORICAL.md), [иностранный капитал](reports/history/FOREIGN_CAPITAL_FLOWS.md), [информационное преимущество](reports/history/INFORMATION_ASYMMETRY.md), [модели накопления](reports/history/ACCUMULATION_MODELS.md). Третий проход: [Народный банк](reports/history/HALYK_PRIVATIZATION.md), [Казкоммерцбанк](reports/history/KAZKOMMERTSBANK_HISTORICAL.md), [аудит поддержки ТуранАлема](reports/history/BTA_RECAPITALIZATION_AUDIT.md), [банки и промышленность](reports/history/BANKS_AND_INDUSTRIAL_ASSETS.md), [залоги и формы контроля](reports/history/COLLATERAL_AND_CONTROL.md), [реинвестирование](reports/history/CAPITAL_REINVESTMENT.md). Четвёртый проход: [история капитала Народного банка и отношения с государством](reports/history/HALYK_CAPITAL_HISTORY.md) ([English](reports/history/HALYK_CAPITAL_HISTORY_EN.md)). Пятый проход: [зарубежные источники — семейства, правила, перекрёстная проверка](reports/history/FOREIGN_SOURCE_FAMILIES.md) ([English](reports/history/FOREIGN_SOURCE_FAMILIES_EN.md)); [Народный банк: пробелы для графа](reports/history/HALYK_GRAPH_GAPS.md); [«Алмэкс» в 2001–2007 годах](reports/history/ALMEX_EARLY.md); [денежные потоки 2004 года](reports/history/ALMEX_CASH_2004.md); [документы только из поискового индекса](reports/history/SEARCH_INDEX_SOURCES.md); [реконструкция 2004 года](reports/history/ALMEX_2004_RECONSTRUCTION.md) ([English](reports/history/ALMEX_2004_RECONSTRUCTION_EN.md)). Данные — в `data/history`, лента и граф — `docs/history/index.html`. Предварительно.

## Что получилось
Вопрос: обновляется ли элита или воспроизводятся прежние сети?

- **Имена меняются, капитал — меньше.** Из 50 участников списка 2013 года в первых 50 осталось 23. У них 73% капитала.
- **Верх устойчивее низа.** За год из первых 50 выпадают 1,5% участников первой пятёрки и 17% участников с мест 26–50.
- **Группы почти не меняют картину.** По связям, известным к 2013 году, осталось 19 из 38 групп.
- **Проданные активы остаются внутри круга примерно в половине случаев.** Участникам рейтингов достались 29 из 53 активов с известным получателем. По деньгам надёжного ответа нет: точных цен мало.
- **Связь с властью и размер капитала не разделить.** Что было причиной, по нашим данным сказать нельзя.
- **О начале капитала известно мало.** Первые деньги описаны у 16 из 127 участников, документов нет.

Единой группы данные не показывают: в 2026 году крупнейшая связная часть сети держит 20% капитала по документированным срокам.

## Чего отсюда не следует
Связь, родство, сделка или общая школа не доказывают коррупцию, сговор, общий контроль или зависимость. Forbes — не выборка населения. Подробнее: [LIMITATIONS.md](LIMITATIONS.md).

## Три части
| Папка | Что внутри | Лицензия |
|---|---|---|
| [`code/`](code) | расчёты на Python, C и JavaScript, тесты | MIT |
| [`data/`](data/elite) | реестр и результаты в JSON и CSV, [словарь](reports/elite/DATA_DICTIONARY.md) | CC BY 4.0 |
| [`reports/`](reports/elite), [`docs/`](docs) | отчёты, источники, страницы | CC BY 4.0 |

**Чужие данные.** Имена, места и оценки состояний взяты из Forbes Kazakhstan. CC BY 4.0 на них не распространяется. Поля перечислены в [`third_party_fields`](data/elite/third_party_fields.csv), вопрос о правах открыт: [THIRD_PARTY.md](THIRD_PARTY.md).

Таблицы связей прежних версий лежат в [`history/`](history), полные версии — в ветках `archive/v1`–`archive/v5`. Что и почему менялось: [CHANGELOG.md](CHANGELOG.md).

## Отдельное исследование: Тимур Турлов
Ветка [`research/turlov`](https://github.com/Timur-Urmanov/kazakhstan-elite-network/tree/research/turlov). Там же [иск SEC и позиция Freedom Holding](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/research/turlov/reports/turlov/SEC_LAWSUIT.md). Утверждения иска судом не установлены.

## Запуск
```bash
pip install -r requirements.txt
python3 code/tools/rebuild.py          # все таблицы, страницы и отчёты, около 4 минут
python3 -m pytest code/elite/tests
python3 code/tools/audit_release.py    # финальный аудит
```
Подробно: [REPRODUCE.md](REPRODUCE.md).

## Отчёты версии 7
[Краткий](reports/v7/SUMMARY.md) · [технический](reports/v7/TECHNICAL_REPORT.md) · [причинные модели](reports/v7/CAUSAL_MODELS.md) · [происхождение капитала](reports/v7/CAPITAL_ORIGINS.md) · [проверка цен](reports/v7/PRICE_AUDIT.md) · [Freedom, OpenAI и Bilim Group](reports/v7/CASE_FREEDOM_OPENAI.md) · [история ошибок](reports/v7/ERROR_HISTORY.md) · [финальный аудит](reports/v7/AUDIT.md) · [готовность](reports/v7/READINESS.md) · итерации [2](reports/v7/ITERATION_2.md), [3](reports/v7/ITERATION_3.md), [4](reports/v7/ITERATION_4.md)

## Документы
[Методология](METHODOLOGY.md) · [Ограничения](LIMITATIONS.md) · [Что проверить](KNOWN_ISSUES.md) · [Происхождение версий](PROVENANCE.md) · [Сторонние материалы](THIRD_PARTY.md) · [Что нового](RELEASE_NOTES_V7.md) · [План версии 8](ROADMAP_V8.md) · [Как цитировать](CITATION.cff)
