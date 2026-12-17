# Сеть элиты Казахстана, 1991–2026

> **Вы в рабочей ветке `research/v7-elite-reproduction`.** Аудит не закончен, проверенной версии ещё нет. Публичная версия — в ветке `main`.
>
> [Краткий отчёт](reports/v7/SUMMARY.md) · [технический отчёт](reports/v7/TECHNICAL_REPORT.md) · [вторая](reports/v7/ITERATION_2.md) и [третья](reports/v7/ITERATION_3.md), [четвёртая](reports/v7/ITERATION_4.md) итерации · [случай Freedom и OpenAI](reports/v7/CASE_FREEDOM_OPENAI.md) · [причинные модели](reports/v7/CAUSAL_MODELS.md) · [происхождение капитала](reports/v7/CAPITAL_ORIGINS.md) · [история ошибки](reports/v7/ERROR_HISTORY.md) · [архитектура данных Forbes](reports/v7/FORBES_DATA_ARCHITECTURE.md) · [аудит временных утечек](reports/v7/LOOK_AHEAD_AUDIT.md) · [что не сделано](reports/v7/OPEN_QUESTIONS.md) · страница `docs/v7/index.html`

[![CI](https://github.com/Timur-Urmanov/kazakhstan-elite-network/actions/workflows/ci.yml/badge.svg)](https://github.com/Timur-Urmanov/kazakhstan-elite-network/actions/workflows/ci.yml) · [English](README.en.md) · [Интерактивная страница](https://timur-urmanov.github.io/kazakhstan-elite-network/) · [Отчёт](reports/elite/REPORT.md)

> **Предварительная версия 6.0.0-beta.1.** Независимой проверки ещё не было. Ошибки возможны, исправления с источником приветствуются: [CONTRIBUTING.md](CONTRIBUTING.md).

Открытый реестр связей между участниками рейтингов Forbes Kazakhstan, компаниями и государственными органами. 478 связей, 291 узел, у каждой связи есть источник. Все расчёты можно запустить заново.

## Что получилось
Вопрос: обновляется ли элита или воспроизводятся прежние сети?

- **Капитал в основном остался у прежних участников.** 73% капитала первых 50 строк 2026 года — у тех, кто был в списке 2013 года. Ещё 5,3% — у новых со связью до входа. В зависимости от определения группы доля прежних составляет от 73% до 91%.
- **Имена меняются быстрее.** Из 50 участников 2013 года осталось 23.
- **Единой группы данные не показывают.** В 2026 году крупнейшая связная часть сети держит 20% капитала, если считать только документированные сроки.
- **Насколько новые участники независимы, неизвестно.** Без найденных связей до входа — от $0,9 до $8,3 млрд. Отсутствие найденной связи не доказывает, что её нет.

## Чего отсюда не следует
Связь, родство, сделка или общая школа не доказывают коррупцию, сговор, общий контроль или зависимость. Forbes — не выборка населения. Подробнее: [LIMITATIONS.md](LIMITATIONS.md).

## Три части
| Папка | Что внутри | Лицензия |
|---|---|---|
| [`code/`](code) | расчёты на Python, C и JavaScript, тесты | MIT |
| [`data/`](data/elite) | реестр и результаты в JSON и CSV, [словарь](reports/elite/DATA_DICTIONARY.md) | CC BY 4.0 |
| [`reports/`](reports/elite), [`docs/`](docs) | отчёт, источники, интерактивная страница | CC BY 4.0 |

Таблицы связей прежних версий лежат в [`history/`](history), полные версии — в ветках `archive/v1`–`archive/v5`. Что и почему менялось: [CHANGELOG.md](CHANGELOG.md).

## Отдельное исследование: Тимур Турлов
Ветка [`research/turlov`](https://github.com/Timur-Urmanov/kazakhstan-elite-network/tree/research/turlov). Там же [иск SEC и позиция Freedom Holding](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/research/turlov/reports/turlov/SEC_LAWSUIT.md). Утверждения иска судом не установлены.

## Запуск
```bash
pip install -r requirements.txt
python3 code/elite/src/layout.py && python3 code/elite/src/build.py
python3 code/elite/src/page.py && python3 code/elite/src/docs.py
python3 -m pytest code/elite/tests
```
Подробно: [REPRODUCE.md](REPRODUCE.md).

## Документы
[Методология](METHODOLOGY.md) · [Ограничения](LIMITATIONS.md) · [Что проверить](KNOWN_ISSUES.md) · [Происхождение версий](PROVENANCE.md) · [Сторонние материалы](THIRD_PARTY.md) · [Как цитировать](CITATION.cff)
