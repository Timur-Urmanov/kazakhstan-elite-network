# Сеть элиты Казахстана, 1991–2026

[![CI](https://github.com/Timur-Urmanov/kazakhstan-elite-network/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Timur-Urmanov/kazakhstan-elite-network/actions/workflows/ci.yml) · [English](README.en.md) · [Публичная страница](https://timur-urmanov.github.io/kazakhstan-elite-network/) · [Релизы](https://github.com/Timur-Urmanov/kazakhstan-elite-network/releases) · [Как цитировать](CITATIONS.md) · [Предложить исправление](CONTRIBUTING.md)

Открытый исследовательский проект о воспроизводстве публично видимой экономической элиты Казахстана, структуре собственности и происхождении капитала. Реестры основаны на открытых источниках, расчёты и ограничения документированы. Независимой экспертной проверки пока не было.

## Исследования и версии

| Исследование | Статус | Где читать |
|---|---|---|
| Сеть и воспроизводство элиты | [v7.0.0](https://github.com/Timur-Urmanov/kazakhstan-elite-network/releases/tag/v7.0.0), основной опубликованный срез | [Краткий отчёт](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/v7.0.0/reports/v7/SUMMARY.md) · [Методология](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/v7.0.0/METHODOLOGY.md) · [История ошибок](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/v7.0.0/reports/v7/ERROR_HISTORY.md) |
| Beyond Forbes: охват рейтинга и независимые источники | [v8.0.0-beta.1](https://github.com/Timur-Urmanov/kazakhstan-elite-network/releases/tag/v8.0.0-beta.1), предварительная версия | [Отчёт](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/v8.0.0-beta.1/reports/v8/BEYOND_FORBES.md) · [Контрольная группа](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/v8.0.0-beta.1/reports/v8/CONTROL_GROUP.md) · [Аудит госзакупок](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/v8.0.0-beta.1/reports/v8/procurement/PROCUREMENT_DATA_AUDIT.md) |
| Происхождение и движение капитала, 1991–2012 | [Рабочая ветка](https://github.com/Timur-Urmanov/kazakhstan-elite-network/tree/research/privatization-archives), бета ещё не опубликована | [Архивы](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/research/privatization-archives/reports/history/HISTORICAL_ARCHIVES.md) · [Финансирование](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/research/privatization-archives/reports/history/CAPITAL_FINANCING.md) · [Пробелы источников](https://github.com/Timur-Urmanov/kazakhstan-elite-network/blob/research/privatization-archives/reports/history/ARCHIVE_GAPS.md) |
| Отдельный кейс Тимура Турлова | [turlov-v1.1-beta](https://github.com/Timur-Urmanov/kazakhstan-elite-network/releases/tag/turlov-v1.1-beta), предварительная версия | [Рабочая ветка](https://github.com/Timur-Urmanov/kazakhstan-elite-network/tree/research/turlov) |

**Версии:** `main` интегрирует неизменённые расчёты и данные [v7.0.0](https://github.com/Timur-Urmanov/kazakhstan-elite-network/releases/tag/v7.0.0), обновлённую документацию и навигацию. Pages публикует только результат успешного CI на `main`. В файлах замороженного v7 сохранено внутреннее обозначение 7.0.0-beta.1; при цитировании используйте тег v7.0.0 и SHA. Стабильность сборки не равна независимой научной проверке. V8 и историческое исследование остаются отдельными ветками; на сайте доступны ссылки, но их рабочие данные не включены в сборку.

## Основные результаты v7

- Из 50 участников списка Forbes Kazakhstan 2013 года в первых 50 строках 2026 года осталось 23; на них приходится примерно 73% капитала этой выборки.
- Верх рейтинга устойчивее низа: наблюдаемая ежегодная доля выходов — 1,5% для первой пятёрки и 17% для мест 26–50.
- Исправлена временная утечка v6: при учёте только связей, известных к 2013 году, различие в удержании между группами статистически неубедительно (p = 0,56).
- По связям, доказанным к 2013 году, сохранилось 19 из 38 групп.
- Выборка сделок неполна: участникам рейтингов достались 30 из 53 активов с известным получателем; это не оценка всех сделок страны.

## Что добавляет v8

Сопоставляет рейтинг с данными регулятора, налогоплательщиков, госзакупок и другими выборками собственников. Охват отличается по сектору и масштабу компаний. Не все выборки независимы от Forbes; контрольные группы малочисленны, а суммы контрактов не являются оценками богатства.

## Как читать результаты

«Связь не найдена» не означает «связи нет». Родство, сделка, совместная учёба или государственный контракт сами по себе не доказывают коррупцию, сговор, общий контроль или незаконность. Forbes не представляет население или всех крупных собственников; вероятность войти в элиту по этим данным не оценена. В историческом графе связей веса состояний 2026 года не являются историей богатства. Подробнее: [LIMITATIONS.md](LIMITATIONS.md).

## Код, данные, источники

| Папка | Что внутри |
|---|---|
| [code/](code) | код и тесты (MIT) |
| [data/](data) | машиночитаемые данные и результаты |
| [reports/](reports), [docs/](docs) | отчёты, источники, страницы |

Собственные данные и тексты — CC BY 4.0; сторонние данные и оценки Forbes не лицензируются автором проекта. См. [THIRD_PARTY.md](THIRD_PARTY.md). Прежние версии и исправления: [CHANGELOG.md](CHANGELOG.md), [PROVENANCE.md](PROVENANCE.md).

## Воспроизведение и проверка

Выберите нужный тег и инструкции для него: [REPRODUCE.md](REPRODUCE.md). [Методология](METHODOLOGY.md) · [Ограничения](LIMITATIONS.md) · [Известные проблемы](KNOWN_ISSUES.md) · [Как цитировать](CITATIONS.md).

## Отчёты версии 7
[Краткий](reports/v7/SUMMARY.md) · [технический](reports/v7/TECHNICAL_REPORT.md) · [причинные модели](reports/v7/CAUSAL_MODELS.md) · [происхождение капитала](reports/v7/CAPITAL_ORIGINS.md) · [проверка цен](reports/v7/PRICE_AUDIT.md) · [Freedom, OpenAI и Bilim Group](reports/v7/CASE_FREEDOM_OPENAI.md) · [история ошибок](reports/v7/ERROR_HISTORY.md) · [финальный аудит](reports/v7/AUDIT.md) · [готовность](reports/v7/READINESS.md) · итерации [2](reports/v7/ITERATION_2.md), [3](reports/v7/ITERATION_3.md), [4](reports/v7/ITERATION_4.md)

## Документы
[Методология](METHODOLOGY.md) · [Ограничения](LIMITATIONS.md) · [Что проверить](KNOWN_ISSUES.md) · [Происхождение версий](PROVENANCE.md) · [Сторонние материалы](THIRD_PARTY.md) · [Что нового](RELEASE_NOTES_V7.md) · [План версии 8](ROADMAP_V8.md) · [Как цитировать](CITATIONS.md)

[Карта связей](https://timur-urmanov.github.io/kazakhstan-elite-network/network.html) · [Динамика](https://timur-urmanov.github.io/kazakhstan-elite-network/v7/index.html) · [Инфографика](https://timur-urmanov.github.io/kazakhstan-elite-network/v7/cards.html) · [Турлов](https://timur-urmanov.github.io/kazakhstan-elite-network/turlov/index.html)
