# Приватизация 1991–2012 годов по зарубежным документам

Второй проход, 18.12.2026. Предварительно. Факты, расчёты и гипотезы помечены отдельно. Реестр собран без опоры на рейтинг Forbes.

## Главное
- **Сначала крупные предприятия чаще получали иностранцы.** Первым негосударственным держателем иностранная компания была у 24 объектов из 34.
- **Управление часто шло раньше собственности.** С договора управления или концессии начинали 16 объектов. Управляющий потом купил долю у 3: Карагандинский меткомбинат, Павлодарский алюминиевый завод, Жезказганцветмет → «Казахмыс».
- **Первые держатели удерживались плохо:** из 18 известных случаев полностью сохранили актив 4.
- **Цену, обещания и долги теперь считаем отдельно.** Например, «Казцинк»: обещано вложить $400 млн и погасить $133 млн долгов.
- **Противоречий 23.** Разрешено или объяснено 5, остальные хранятся в обеих версиях.

## Правила записи
- Победа на тендере и подписанное соглашение не считаются сделкой.
- Управление и концессия не считаются переходом собственности.
- Национальность капитала не выводится из места регистрации. Kazvit зарегистрирована в Гибралтаре, но связана с Казкоммерцбанком — капитал записан как казахстанский с этой оговоркой.

## Как уходила собственность
Год на стрелке — начало следующего периода. Конец полосы — последний документ, а не конец владения.

### Жезказганцветмет → «Казахмыс»
```mermaid
flowchart TD
  zhez0["Государство<br/>государство, контроль"]
  zhez1["Samsung<br/>иностранный, управление"]
  zhez2["Samsung, 40%<br/>иностранный, доля"]
  zhez3["Ким, Новачук, Ча<br/>казахстанский, контроль; год начала взят из версии 7"]
  zhez0 -->|1995| zhez1
  zhez1 -->|1996| zhez2
  zhez2 -->|2002| zhez3
```

### «Казхром»: Донской ГОК и ферросплавы
```mermaid
flowchart TD
  kazchrome0["Государство<br/>государство, контроль"]
  kazchrome1["Trans World + группа Шодиева<br/>совместный, контроль"]
  kazchrome2["Евразийский банк и группа Шодиева, затем ENRC<br/>казахстанский, контроль"]
  kazchrome0 -->|1995| kazchrome1
  kazchrome1 -->|1999| kazchrome2
```

### Павлодарский алюминиевый завод
```mermaid
flowchart TD
  paz0["Государство<br/>государство, контроль"]
  paz1["Trans World + группа Шодиева<br/>совместный, контроль"]
  paz2["Евразийский банк и группа Шодиева, затем ENRC<br/>казахстанский, контроль"]
  paz0 -->|1994| paz1
  paz1 -->|1999| paz2
```

### Шымкентский НПЗ
```mermaid
flowchart TD
  shnos0["Государство<br/>государство, контроль"]
  shnos1["Kazvit, затем CAIH<br/>казахстанский, контроль"]
  shnos2["Hurricane / PetroKazakhstan<br/>иностранный, контроль"]
  shnos0 -->|1996| shnos1
  shnos1 -->|2000| shnos2
```

### Южнефтегаз
```mermaid
flowchart TD
  ung0["Государство<br/>государство, контроль"]
  ung1["Hurricane / PetroKazakhstan<br/>иностранный, контроль"]
  ung0 -->|1996| ung1
```

### Банк ТуранАлем
```mermaid
flowchart TD
  turan0["Государство<br/>государство, контроль"]
  turan1["казахстанский консорциум<br/>казахстанский, контроль"]
  turan0 -->|1998| turan1
```

### Народный банк
```mermaid
flowchart TD
  halyk0["Государство<br/>государство, контроль"]
  halyk1["«Алмекс», крупнейший акционер<br/>казахстанский, доля"]
  halyk0 -->|2002| halyk1
```

### Казахтелеком
```mermaid
flowchart TD
  ktk0["Государство<br/>государство, контроль"]
  ktk1["Daewoo, 40%<br/>иностранный, доля"]
  ktk2["Казкоммерцбанк, 30%<br/>казахстанский, доля"]
  ktk0 -->|1997| ktk1
  ktk1 -->|1998| ktk2
```

## Противоречия
| Код | Объект | О чём | Версии | Источники | Разбор |
|---|---|---|---|---|---|
| `X01` | Жезказганцветмет → «Казахмыс» | цена | 49 / 351,1 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | частично объяснено. Диссертация называет $351,1 млн суммой «всего». Это близко к $49 млн цены и $300 млн обещаний; разница $2,1 млн не объяснена |
| `X02` | «Казхром»: Донской ГОК и ферросплавы | цена | 65 / 582,6 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | не разрешено. $65 млн у посольства могут относиться к другой сделке или этапу |
| `X03` | «Казхром»: Донской ГОК и ферросплавы | обещанные вложения | 400 / 398 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | объяснено. $400 млн и $398 млн — вероятно, округление |
| `X04` | Мангистаумунайгаз | доля | 70 / 60 | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) / [МВФ](https://www.elibrary.imf.org/view/journals/002/1998/084/article-A001-en.xml) | не разрешено. Обе версии сохранены |
| `X05` | Мангистаумунайгаз | доля | 70 / 60 | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) / [Euromoney](https://www.euromoney.com/article/27bjsstsqxhkmh1335gm4/kazakhstan-builds-its-local-markets/) | не разрешено. Обе версии сохранены |
| `X06` | Актобемунайгаз | доля | 65 / 60 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Jamestown Foundation](https://jamestown.org/program/kazakhstan-takes-first-steps-toward-blue-chips-sale/) | не разрешено. Обе версии сохранены |
| `X07` | Разрез «Степной» | доля | 66 / 70 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | не разрешено. Обе версии сохранены |
| `X08` | Казахтелеком | доля | 30 / 40 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [PLD Telekom / SEC EDGAR](http://sec.edgar-online.com/pld-telekom-inc/10-k-annual-report/1999/04/01/section3.aspx) | не разрешено. Обе версии сохранены |
| `X09` | Шымкентский НПЗ | покупатель | Vitol (тендер присуждён) / Kazvit, связана с Казкоммерцбанком (покупка контроля) | [МЭА / ОЭСР](https://www.oecd.org/content/dam/oecd/en/publications/reports/1998/05/caspian-oil-and-gas_g1gh19d6/9789264180970-en.pdf) / [PetroKazakhstan Inc. / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1013746/000104746904020261/a2138461zex-1_2.htm) | не разрешено. Документы компании и биржи называют Kazvit; посольство в 1999 году — Казкоммерцбанк. Связь Vitol с Kazvit не задокументирована |
| `X10` | Мангистаумунайгаз | владелец | Central Asia Petroleum, Индонезия (покупка контроля) / Medco Energy, Индонезия (снимок долей) | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) / [Euromoney](https://www.euromoney.com/article/27bjsstsqxhkmh1335gm4/kazakhstan-builds-its-local-markets/) | не разрешено. Обе версии сохранены |
| `X11` | Узеньмунайгаз | состоялась ли продажа | CNPC, Китай (тендер присуждён) / CNPC, Китай (покупка доли) | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | не разрешено. Победа на тендере не равна сделке |
| `X12` | Васильковское месторождение | владелец | группа Леваева (покупка контроля) / Государство (снимок долей) | [A. E. Peck, Routledge](https://epdf.pub/economic-development-in-kazakhstan-the-role-of-large-enterprises-and-foreign-inv.html) / [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | не разрешено. Всемирный банк в 2002 году показывает доверительное управление, а не продажу |
| `X13` | Казахтелеком | размер пакета банка | три четверти пакета Daewoo, то есть 30% / весь пакет Daewoo, 40% | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [PLD Telekom / SEC EDGAR](http://sec.edgar-online.com/pld-telekom-inc/10-k-annual-report/1999/04/01/section3.aspx) | частично объяснено. Обе версии дают у банка 30% к июню 1998 года: та же книга пишет, что банк продал 10% западным инвесторам, Telecompaper — что банк выставил 30%. Прошли ли эти 10% через банк, неясно |
| `X14` | Народный банк | операция 1998 года | продано 18% / выпущено около 20% новых акций | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Halyk Savings Bank / KASE](https://kase.kz/files/emitters/HSBK/hsbkf9e2_2006e.pdf) | не разрешено. Продажа и допэмиссия — разные операции |
| `X15` | Народный банк | доля государства в 1999 году | 80% / 66,7% в ноябре 1999 года | [Посольство США / Госдепартамент](https://1997-2001.state.gov/www/about_state/business/com_guides/2000/europe/kazak00_08.html) / [Halyk Savings Bank / KASE](https://kase.kz/files/emitters/HSBK/hsbkf9e2_2006e.pdf) | объяснено датами. Книга написана в июле 1999 года, до сокращения доли |
| `X16` | Банк ТуранАлем | заём и выкуп обязательств | Центральный банк дал взаймы $60 млн / реабилитационный банк выкупил обязательства на $62 млн | [Всемирный банк, отдел оценки](https://documents1.worldbank.org/curated/en/731451474629538123/pdf/000020051-20140519073506.pdf) / [KASE / ИРБИС, по материалам банка](https://kase.kz/ru/information/news/show/128769/) | не разрешено. Могут быть разные операции |
| `X17` | Крамдс Банк | месяц закрытия | сентябрь 1996 / октябрь | [Всемирный банк](https://documents1.worldbank.org/curated/en/891381468272046760/pdf/multi-page.pdf) / [МВФ](https://www.elibrary.imf.org/view/journals/002/1997/067/article-A001-en.xml) | не разрешено. Обе версии сохранены |
| `X18` | Павлодарский алюминиевый завод | дата решения Верховного суда | июль 1998 / январь 1999 | [A. E. Peck, Routledge](https://epdf.pub/economic-development-in-kazakhstan-the-role-of-large-enterprises-and-foreign-inv.html) / [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1998/9422098.pdf) | не разрешено. Возможно, решений было несколько: о собственности и об ущербе |
| `X19` | Карагандинский меткомбинат | когда Ispat купила комбинат | ноябрь 1995 / позже, по опциону | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | не разрешено. В ноябре 1995 года начался договор управления |
| `X20` | Алматыэнерго | что получила Tractebel | купила сети Алматы / концессия на управление | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | не разрешено. Противоречие внутри одной книги |
| `X21` | Жезказганцветмет → «Казахмыс» | доля Samsung | 40% в 1996 году / 90% в таблице 2002 года | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) / [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | объяснено датами частично. Samsung докупала комбинаты и акции в 1997 году; дата таблицы неизвестна |
| `X22` | «Казцинк»: свинец и цинк Востока | доля Glencore | 72,32% в 1999 году / 62% в таблице 2002 года | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) / [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | не разрешено. Дата таблицы неизвестна |
| `X23` | Целинный горно-химический комбинат | регистрация Ivedon | Британские Виргинские острова / Исландия | [Высокий суд Британских Виргинских Островов](https://vg.vlex.com/vid/tykaz-chrome-corporation-ltd-793214925) / [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | не разрешено. Касается Ivedon, а не Целинного комбината; записано здесь для полноты |

## Все утверждения
Доли в процентах, деньги в млн долларов. «Снимок долей» — кто владел на дату документа.

| Код | Объект | Дата | Что произошло | Кто получил | Доля | Цена | Обещано вложить | Принятый долг | Источник | Сверка | Примечание |
|---|---|---|---|---|--:|--:|--:|--:|---|---|---|
| `H001` | Жезказганцветмет → «Казахмыс» | 1995-06 | управление | Samsung | — | — | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | не перепроверено | Договор доверительного управления; собственность не передавал. Давал преимущество при приватизации |
| `H002` | Жезказганцветмет → «Казахмыс» | 1996-01 | покупка доли | покупатели не названы | 5 | — | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | не перепроверено | Аукцион |
| `H003` | Жезказганцветмет → «Казахмыс» | 1996-05 | покупка доли | Samsung | 40 | — | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | не перепроверено | Аукцион |
| `H004` | Жезказганцветмет → «Казахмыс» | 1996-05 | покупка доли | Samsung | — | 49 | 300 | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Цена и обещания по данным посольства |
| `H005` | Жезказганцветмет → «Казахмыс» | 1996 | покупка доли | Samsung Deutschland | 40 | 351,1 | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | сверено: цитата | Названо «всего»; похоже на цену вместе с обещаниями |
| `H006` | Жезказганцветмет → «Казахмыс» | 2001-11 | покупка доли | сама компания, большая часть | 10,35 | — | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | не перепроверено | Аукцион; купленные акции погашены при преобразовании |
| `H007` | Жезказганцветмет → «Казахмыс» | 2002-12 | покупка доли | сама компания, большая часть | 24,65 | — | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | не перепроверено | Аукцион; доля государства стала нулевой |
| `H008` | Жезказганцветмет → «Казахмыс» | не датировано | покупка контроля | Владимир Ким, Олег Новачук, Ю. К. Ча | 97 | — | — | — | [KAZ Minerals](https://www.kazminerals.com/about-us/who-we-are/group-history/) | не перепроверено | Выкуп менеджерами; год в прочитанной части не виден |
| `H009` | Жезказганцветмет → «Казахмыс» | 2010-10-04 | вернулось государству | Самрук-Казына | 11 | — | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | не перепроверено | Пакет Kazakhmys PLC; у государства стало 26% |
| `H010` | Жезказганцветмет → «Казахмыс» | 2011-06 | снимок долей | Владимир Ким | 27,9 | — | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | не перепроверено | Через Cuprum Holding и Perry Partners |
| `H011` | Жезказганцветмет → «Казахмыс» | 2011-06 | снимок долей | Олег Новачук | 6,52 | — | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | не перепроверено | Через Harper Finance и Kinton Trade |
| `H012` | Балхашский медный комбинат | 1995 | управление | CAM Finance | — | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | сверено: цитата | Договор отменён примерно через год |
| `H013` | Балхашский медный комбинат | 1996 | тендер объявлен | участники не подтверждены | 83 | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | не подтверждено при сверке | Правительство выставило 83% на открытый тендер. Участников, записанных в первом проходе, цитата не называет |
| `H014` | Балхашский медный комбинат | 1997-04 | покупка контроля | Samsung | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | $700 млн вложений из первого прохода не подтвердились |
| `H015` | Карагандинский меткомбинат | 1995 | управление | Eisenberg Group | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | Договор не состоялся |
| `H016` | Карагандинский меткомбинат | 1995-11 | управление | Ispat | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | С правом выкупа, которым компания потом воспользовалась |
| `H017` | Карагандинский меткомбинат | 1995-11 | покупка контроля | Ispat | — | 225 | 450 | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Посольство датирует покупку той же датой |
| `H018` | Карагандинский меткомбинат | не датировано | снимок долей | Ispat | 100 | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | сверено: цитата | Опубликовано в 2002 году, дата долей не указана |
| `H019` | «Казхром»: Донской ГОК и ферросплавы | 1995-10 | покупка контроля | Trans World и партнёры | — | 65 | 400 | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Посольство называет только Trans World |
| `H020` | «Казхром»: Донской ГОК и ферросплавы | 1996 | покупка контроля | Japan Chrome: Trans World и группа Шодиева, по 50% | 57,5 | 582,6 | 398 | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | сверено: цитата | Плюс $66,8 млн в бюджет и $398 млн обязательных вложений; источник — Калюжнова, 1998 |
| `H021` | «Казхром»: Донской ГОК и ферросплавы | не датировано | договор отменён | группа Шодиева | — | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | сверено: цитата | Верховный суд Казахстана отменил договорённости Trans World; спор потом урегулирован |
| `H022` | «Казхром»: Донской ГОК и ферросплавы | не датировано | снимок долей | Евразийский банк | 57,14 | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | сверено: цитата | У государства 31,37%. Дата долей не указана |
| `H023` | «Казхром»: Донской ГОК и ферросплавы | 2007 | снимок долей | основатели ENRC | — | — | — | — | [ENRC PLC](https://wpstorage7ceb827ed5.blob.core.windows.net/wpblob7ceb827ed5/formidable/17/AnnualReport2007.pdf) | не перепроверено | Актив в группе к размещению в Лондоне |
| `H024` | «Казхром»: Донской ГОК и ферросплавы | 1998 | договор отменён | группа Шодиева | — | — | — | — | [Высокий суд Британских Виргинских Островов](https://vg.vlex.com/vid/tykaz-chrome-corporation-ltd-793214925) | прочитано в оригинале | Суд БВО пишет, что казахстанский суд вынес окончательное решение в пользу группы Шодиева, хотя суд БВО велел прекратить тот процесс. Год — между приказом июня 1998 и решением мая 1999 года |
| `H025` | «Казхром»: Донской ГОК и ферросплавы | 1994 | финансирование | Japan Chrome, Ivedon и Whiteswan, по 50% у Trans World и группы Шодиева | — | — | — | — | [Высокий суд Британских Виргинских Островов](https://vg.vlex.com/vid/tykaz-chrome-corporation-ltd-793214925) | прочитано в оригинале | Договорённость августа 1994 года; деньги на покупки — займы Trans World. Заводы в решении поимённо не названы, связь — через эти компании |
| `H026` | Соколовско-Сарбайский ГОК | 1995 | управление | Ivedon: Trans World и группа Шодиева, по 50% | — | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | сверено: цитата | Пять лет управления |
| `H027` | Соколовско-Сарбайский ГОК | не датировано | договор отменён | группа Шодиева | — | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | сверено: цитата | То же решение Верховного суда |
| `H028` | Соколовско-Сарбайский ГОК | не датировано | снимок долей | Евразийский банк | 50,5 | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | сверено: цитата | У государства 39,5%. Дата долей не указана |
| `H029` | Соколовско-Сарбайский ГОК | 1996 | покупка контроля | основатели ENRC | — | — | — | — | [ENRC PLC](https://wpstorage7ceb827ed5.blob.core.windows.net/wpblob7ceb827ed5/formidable/17/AnnualReport2007.pdf) | не перепроверено | Компания сама датирует приобретение 1996 годом |
| `H030` | Павлодарский алюминиевый завод | 1994 | управление | Whiteswan: Trans World и группа Шодиева, по 50% | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | подтверждено другим документом |  |
| `H031` | Павлодарский алюминиевый завод | 1995 | покупка контроля | Whiteswan: Trans World и группа Шодиева, по 50% | 52,75 | 22,1 | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | сверено: цитата | Без тендера; источник — Калюжнова, 1998. $123 млн вложений из первого прохода в цитате нет |
| `H032` | Павлодарский алюминиевый завод | не датировано | договор отменён | группа Шодиева | — | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | сверено: цитата | То же решение Верховного суда |
| `H033` | Павлодарский алюминиевый завод | не датировано | снимок долей | Евразийский банк | 56,48 | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | сверено: цитата | У государства 31,68%. Дата долей не указана |
| `H034` | «Казцинк»: свинец и цинк Востока | 1995 | управление | Metalou, Казахстан | — | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | сверено: цитата | Усть-Каменогорск и Зыряновск |
| `H035` | «Казцинк»: свинец и цинк Востока | не датировано | управление | Ridder-Invest, Казахстан | — | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | не подтверждено при сверке | Усть-Каменогорский и Лениногорский комбинаты переданы казахстанской компании. Отмену договора из первого прохода цитата не подтверждает |
| `H036` | «Казцинк»: свинец и цинк Востока | 1997-01 | покупка контроля | Glencore и Asturiana de Zinc | 62,4 | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | Через Kazastur Zinc |
| `H037` | «Казцинк»: свинец и цинк Востока | 1997 | покупка контроля | Glencore и Asturiana de Zinc | 62,4 | — | 400 | 133 | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | сверено: цитата | И погасить долги на $133 млн; в 1999 году доля выросла до 72,32% |
| `H038` | «Казцинк»: свинец и цинк Востока | не датировано | снимок долей | Glencore | 62 | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | сверено: цитата | У государства 28%. Расходится с 72,32% |
| `H039` | Усть-Каменогорский титано-магниевый | 1998 | снимок долей | Specialty Metals, Бельгия | 65 | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | У государства 15,5%. Дата покупки не названа |
| `H040` | Усть-Каменогорский титано-магниевый | не датировано | снимок долей | Specialty Metals, Бельгия | 64 | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | сверено: цитата | У государства 15,5%. Дата долей не указана |
| `H041` | Жайремский ГОК | 1995 | управление | Nakosta, Швейцария | — | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | сверено: цитата | Пять лет |
| `H042` | Жайремский ГОК | 1996 | покупка доли | Nakosta, Швейцария | — | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | не подтверждено при сверке | Покупку доли Nakosta цитата не подтверждает: в ней только пятилетнее управление с 1995 года |
| `H043` | Жайремский ГОК | 2007 | снимок долей | основатели ENRC | — | — | — | — | [ENRC PLC](https://wpstorage7ceb827ed5.blob.core.windows.net/wpblob7ceb827ed5/formidable/17/AnnualReport2007.pdf) | не перепроверено | В составе ферросплавного подразделения; как перешёл, не прочитано |
| `H044` | Лисаковский ГОК | не датировано | снимок долей | Ispat | 100 | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | сверено: цитата | Дата долей не указана |
| `H045` | Карагайлинские рудники | 1995 | управление | Postovalov, Казахстан | — | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | сверено: цитата | Рудники закрыты; с 2001 года у «Казахмыса» |
| `H046` | Карагайлинские рудники | 2001 | покупка контроля | Казахмыс | — | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | не подтверждено при сверке | Переход к «Казахмысу» в 2001 году цитата не подтверждает |
| `H047` | Шымкентский свинцовый завод | 1997 | управление | RR Kazakhstan Trade | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | Договор назван ненадёжным |
| `H048` | Ачисай | 1997 | управление | River International | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | Договор назван ненадёжным |
| `H049` | Акчатау | 1997 | управление | Novo-Trading, Швейцария | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | Договор назван ненадёжным |
| `H050` | Васильковское месторождение | 2000 | покупка контроля | группа Леваева | — | — | — | — | [A. E. Peck, Routledge](https://epdf.pub/economic-development-in-kazakhstan-the-role-of-large-enterprises-and-foreign-inv.html) | не перепроверено | Продано в середине 2000 года |
| `H051` | Васильковское месторождение | не датировано | снимок долей | Государство | 90 | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | сверено: цитата | Опубликовано в 2002 году: 90% у государства, доверительное управление. Противоречит Peck |
| `H052` | Каратау, фосфориты | не датировано | управление | Texuna, Гонконг | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | Год в документе не указан |
| `H053` | Южнефтегаз | 1996-08-26 | покупка контроля | Hurricane Hydrocarbons | — | 120 | 280 | — | [PetroKazakhstan Inc. / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1013746/000104746904020261/a2138461zex-1_2.htm) | прочитано в оригинале | Дата договора; закрыто 12.12.1996. Все простые акции |
| `H054` | Южнефтегаз | 1996-11 | покупка контроля | Hurricane Hydrocarbons | — | 120 | 280 | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Цена и обещания совпали с отчётом компании |
| `H055` | Южнефтегаз | 2003-12-31 | снимок долей | PetroKazakhstan, прежде Hurricane | 93,9 | — | — | — | [PetroKazakhstan Inc. / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1013746/000104746904020261/a2138461zex-1_2.htm) | прочитано в оригинале | Доля голосующих акций |
| `H056` | Шымкентский НПЗ | 1996-06 | тендер присуждён | Vitol | 85 | — | — | — | [МЭА / ОЭСР](https://www.oecd.org/content/dam/oecd/en/publications/reports/1998/05/caspian-oil-and-gas_g1gh19d6/9789264180970-en.pdf) | не перепроверено | Победа на тендере, не сделка: предложено $60 млн за 85% и $150 млн вложений. Покупателем стала Kazvit |
| `H057` | Шымкентский НПЗ | 1996-07 | покупка контроля | Kazvit, связана с Казкоммерцбанком | — | — | 150 | — | [KASE / ИРБИС](https://kase.kz/en/information/news/show/129047/) | прочитано в оригинале | Гибралтарская компания, все простые акции; вложения до 31.12.2001 |
| `H058` | Шымкентский НПЗ | 1996-07 | покупка контроля | Kazvit, связана с Казкоммерцбанком | — | — | — | — | [PetroKazakhstan Inc. / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1013746/000104746904020261/a2138461zex-1_2.htm) | прочитано в оригинале | Связь с банком указана прямо |
| `H059` | Шымкентский НПЗ | 1998-01 | покупка контроля | Central Asian Industrial Holdings | — | — | — | — | [PetroKazakhstan Inc. / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1013746/000104746904020261/a2138461zex-1_2.htm) | прочитано в оригинале | Вместе с обязательствами перед государством |
| `H060` | Шымкентский НПЗ | 2000-03-31 | покупка контроля | Hurricane Hydrocarbons | 88,4 | 118 | — | — | [PetroKazakhstan Inc. / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1013746/000104746904020261/a2138461zex-1_2.htm) | прочитано в оригинале | $45,1 млн деньгами, остальное акциями и правами на них |
| `H061` | Шымкентский НПЗ | 2002-12 | снимок долей | Central Asian Industrial Holdings | 19 | — | — | — | [PetroKazakhstan Inc. / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1013746/000104746904020261/a2138461zex-1_2.htm) | прочитано в оригинале | Доля в самой Hurricane: 29,4% → 19%; в марте 2004 года — 7,4% |
| `H062` | Мангистаумунайгаз | 1997-04 | покупка контроля | Central Asia Petroleum, Индонезия | 70 | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка |  |
| `H063` | Мангистаумунайгаз | 1997 | покупка контроля | не назван | 60 | — | — | — | [МВФ](https://www.elibrary.imf.org/view/journals/002/1998/084/article-A001-en.xml) | не перепроверено | Расходится с 70% |
| `H064` | Мангистаумунайгаз | 1998-04 | снимок долей | Medco Energy, Индонезия | 60 | — | — | — | [Euromoney](https://www.euromoney.com/article/27bjsstsqxhkmh1335gm4/kazakhstan-builds-its-local-markets/) | не перепроверено | Другой владелец назван прямо |
| `H065` | Мангистаумунайгаз | 1997 | покупка контроля | Central Asia Petroleum, Индонезия | — | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Контрольный пакет, цена не названа |
| `H066` | Актобемунайгаз | 1997 | покупка контроля | CNPC, Китай | 65 | 325 | 4 000 | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Лето 1997 года; вложения — в месторождение и трубопровод |
| `H067` | Актобемунайгаз | 1998-04 | снимок долей | иностранные владельцы | 60 | — | — | — | [Jamestown Foundation](https://jamestown.org/program/kazakhstan-takes-first-steps-toward-blue-chips-sale/) | не перепроверено | Расходится с 65% |
| `H068` | Узеньмунайгаз | 1997-07 | тендер присуждён | CNPC, Китай | — | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | не подтверждено при сверке | Победа на тендере, не сделка. Цена $52 млн из первого прохода в процитированной части не найдена; книга пишет только о преимуществе CNPC на тендерах |
| `H069` | Узеньмунайгаз | 1997 | покупка доли | CNPC, Китай | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | Названо продажей; посольство пишет, что договора нет |
| `H070` | Каражанбасмунай | 1997 | покупка контроля | Triton-Vuko, Индонезия | — | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Весна 1997 года; цена не раскрыта |
| `H071` | Тенгизшевройл | 1993 | совместное предприятие | Chevron | — | — | 20 000 | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Соглашение на 40 лет |
| `H072` | Тенгизшевройл | 1996 | покупка доли | Mobil | 25 | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата |  |
| `H073` | Тенгизшевройл | 1997-03 | покупка доли | ЛУКОЙЛ | 5 | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата |  |
| `H074` | Каракудукмунай | 1995-01-03 | совместное предприятие | Мунайгаз, «Жаркын», Central Asian Oil | — | — | — | — | [Chaparral Resources / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/0000019252/000102189097000116/0001021890-97-000116.txt) | не перепроверено | Учредители; в их числе казахстанское товарищество |
| `H075` | Каракудукмунай | 1997-07-24 | вернулось государству | Казахойл | 40 | — | — | — | [Chaparral Resources / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/0000019252/000100009698000244/0001000096-98-000244.txt) | не перепроверено | По правительственным указам № 410 и № 1287 |
| `H076` | Атырауский НПЗ | 1999-05 | вернулось государству | Казахойл | 45 | 10 | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Продавец не назван |
| `H077` | Атырауский НПЗ | 2001-03 | снимок долей | Казахойл | 86 | — | — | — | [KASE / ИРБИС](https://kase.kz/en/information/news/show/129047/) | прочитано в оригинале | По данным эмитента Шымкентского НПЗ |
| `H078` | Павлодарский НПЗ | 1996 | концессия или аренда | CCL Oil, США | — | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Концессия на пять лет, не продажа |
| `H079` | Павлодарский НПЗ | 2000-11 | покупка контроля | Мангистаумунайгаз | 51 | — | — | — | [KASE / ИРБИС](https://kase.kz/en/information/news/show/129047/) | прочитано в оригинале | Передан контрольный пакет |
| `H080` | Разрез «Богатырь» | 1996-10 | покупка контроля | Access Industries, США | — | 40 | 550 | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Цена «больше $40 млн» вместе с пакетом «Степного» |
| `H081` | Разрез «Степной» | 1996-10 | покупка доли | Access Industries, США | 66 | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Цена общая с «Богатырём» |
| `H082` | Разрез «Степной» | 1996 | покупка доли | Access Industries, США | 70 | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | Расходится с 66% |
| `H083` | Разрез «Степной» | 1996 | покупка доли | Japan Chrome: Trans World и группа Шодиева, по 50% | 30 | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка |  |
| `H084` | Разрез «Восточный» | 1996 | покупка контроля | Japan Chrome: Trans World и группа Шодиева, по 50% | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка |  |
| `H085` | Разрез «Северный» | 1996 | покупка контроля | РАО «ЕЭС», Россия | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | Год общий для продаж разрезов |
| `H086` | Шубарколь | 1996 | концессия или аренда | Global Mineral Resources, США | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | Аренда; год начала приблизителен |
| `H087` | Шубарколь | 1998 | договор отменён | Государство | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка |  |
| `H088` | Майкубен | 1996 | покупка доли | HTD, Германия | 50 | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | Год общий для продаж разрезов |
| `H089` | Борлы | 1997-05 | покупка контроля | Samsung | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | сверено: повторная выписка | Затем в составе «Казахмыса» |
| `H090` | 15 шахт Караганды | 1996 | покупка контроля | Ispat | — | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | сверено: цитата |  |
| `H091` | Экибастузская ГРЭС-1 | 1996-08 | покупка контроля | AES, США | — | — | 500 | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Цена не раскрыта; позже начат арбитраж |
| `H092` | Алматыэнерго | 1996-10 | концессия или аренда | Tractebel, Бельгия | — | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Та же книга в другом месте пишет, что Tractebel купила электро- и теплосети Алматы |
| `H093` | Казахтелеком | 1997-05 | покупка доли | Daewoo, Корея | 40 | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата |  |
| `H094` | Казахтелеком | 1998-02 | покупка доли | Казкоммерцбанк | 30 | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Три четверти пакета Daewoo; доля 30% — наш расчёт |
| `H095` | Банк ТуранАлем | 1997 | финансирование | Банк ТуранАлем | — | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/891381468272046760/pdf/multi-page.pdf) | подтверждено другим документом | Перед продажей: $90 млн от правительства и около $60 млн займа Нацбанка |
| `H096` | Банк ТуранАлем | 1998-03 | покупка контроля | консорциум казахстанских инвесторов | 100 | 72 | — | — | [KASE / ИРБИС, по материалам банка](https://kase.kz/ru/information/news/show/128769/) | сверено: цитата | Закрытый аукцион; в консорциум входили компании группы «Астана-Холдинг» и другие |
| `H097` | Банк ТуранАлем | 1998-03 | покупка контроля | группа казахстанских компаний | 100 | — | — | — | [TuranAlem Finance B.V.](http://data.cbonds.info/emissions/2961/TuranalemFinanc15_Prospectus.pdf) | сверено: повторная выписка | Конкурсный аукцион |
| `H098` | Банк ТуранАлем | 1998 | покупка контроля | М. Аблязов и консорциум | — | 72 | — | — | [МЦУИС (ICSID)](https://icsid.worldbank.org/sites/default/files/parties_publications/C8394/Claimants'%20documents/CL%20-%20Exhibits/CL-0173.pdf) | сверено: повторная выписка | Со слов самого участника |
| `H099` | Народный банк | 1998-03 | покупка доли | покупатели не названы | 18 | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Книга посольства: продано 18%. Проспект банка: в 1998 году выпущено около 20% новых акций. Это могут быть разные операции |
| `H100` | Алматинская табачная фабрика | 1993 | соглашение о вложениях | Philip Morris, США | — | — | 350 | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | сверено: цитата | Подписано соглашение с табачной фабрикой и обещано $350 млн; о покупке книга не пишет |
| `H101` | Жезказганцветмет → «Казахмыс» | не датировано | снимок долей | Samsung Deutschland | 90 | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | не перепроверено | Таблица издана в 2002 году; дата данных не указана. Расходится с 40% у Samsung в 1996 году |
| `H102` | Павлодарский алюминиевый завод | 1994 | управление | Whiteswan: Trans World и группа Шодиева, по 50% | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1998/9422098.pdf) | не перепроверено | «С 1994 года под управлением Whiteswan» |
| `H103` | Павлодарский алюминиевый завод | 1998-07 | решение суда | общая собственность EBG и Trans World | 56,5 | — | — | — | [A. E. Peck, Routledge](https://epdf.pub/economic-development-in-kazakhstan-the-role-of-large-enterprises-and-foreign-inv.html) | не перепроверено | Верховный суд: 56,5% — общая собственность; долю Trans World передал предприятию в счёт убытков более $102 млн |
| `H104` | «Казхром»: Донской ГОК и ферросплавы | 1999-01 | решение суда | предприятия | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1998/9422098.pdf) | не перепроверено | Верховный суд: ущерб $200 млн, Trans World исключена из акционеров |
| `H105` | «Казхром»: Донской ГОК и ферросплавы | 1999-01-27 | решение суда | предприятия | — | — | — | — | [Nukusheva и др., Entrepreneurship and Sustainability Issues](https://www.jssidoi.org/jesi/uploads/articles/29/Nukusheva_Transnational_corporations_in_private_international_law_do_Kazakhstan_and_Russia_have_the_potential_to_take_the_lead.pdf) | не перепроверено | Хозяйственный суд, дело № 809-37-7: иск о недействительности договоров купли-продажи и кредитов. «Закабаление» предприятий суд счёл недоказанным |
| `H106` | «Казхром»: Донской ГОК и ферросплавы | 1999 | решение суда | предприятия | — | — | — | — | [Коммерсантъ](https://www.kommersant.ru/doc/213598) | не перепроверено | Пресса: TWG исключена из акционеров, предприятиям разрешено не возвращать кредиты |
| `H107` | Павлодарский алюминиевый завод | 1999-01 | решение суда | Евразийский банк | — | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | не перепроверено | Приложение C: договорённости признаны недействительными в январе 1999 года, собственность у Евразийского банка |
| `H108` | Карагандинский меткомбинат | 1998 | снимок долей | Ispat-Karmet | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1998/9422098.pdf) | не перепроверено | Привлечено $473 млн от ЕБРР и IFC — это финансирование, не смена владельца |
| `H109` | Целинный горно-химический комбинат | 1996 | управление | World Wide Minerals, Канада | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | не перепроверено | Управление с опционом на 90% |
| `H110` | Целинный горно-химический комбинат | 1997 | договор отменён | Государство | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | не перепроверено | Договор отменён, затем арбитраж |
| `H111` | Целинный горно-химический комбинат | 1999 | покупка контроля | Sabton Ltd. | — | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1998/9422098.pdf) | не перепроверено | Со ссылкой на Interfax |
| `H112` | Шымкентский НПЗ | 1999 | снимок долей | Казкоммерцбанк | — | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | не перепроверено | Посольство в 1999 году: НПЗ «принадлежит» Казкоммерцбанку. По отчёту компании в это время владела Central Asian Industrial Holdings |
| `H113` | Казахтелеком | 1998-03 | покупка доли | Казкоммерцбанк | 40 | — | — | — | [PLD Telekom / SEC EDGAR](http://sec.edgar-online.com/pld-telekom-inc/10-k-annual-report/1999/04/01/section3.aspx) | не перепроверено | Позже подтвердилось: продан весь пакет Daewoo. Сначала сообщали о 10% неназванному покупателю |
| `H114` | Казахтелеком | 1998-06 | объявленное намерение | покупатель с опытом в связи | 30 | — | — | — | [Telecompaper](https://www.telecompaper.com/news/kazaktelecom-30-stake-to-be-sold-by-bank--141513) | не перепроверено | Банк обещал продать 30% до конца 1998 года |
| `H115` | Казахтелеком | 1998-10 | снимок долей | Государство | 50 | — | — | — | [Jamestown Foundation](https://jamestown.org/kazakhtelecom-in-favorable-telecommunications-deal/) | не перепроверено | У государства 50%, у Казкоммерцбанка — остаток фразы обрезан |
| `H116` | Казкоммерцбанк | 1990-07-12 | создание | «Медеу банк» | — | — | — | — | [KASE / ИРБИС, по материалам банка](https://kase.kz/en/information/news/show/127911/) | прочитано в оригинале | Создан как коммерческий банк «Медеу» |
| `H117` | Казкоммерцбанк | 1991-10-21 | создание | Казкоммерцбанк | — | — | — | — | [KASE / ИРБИС, по материалам банка](https://kase.kz/en/information/news/show/127911/) | прочитано в оригинале | Перерегистрация |
| `H118` | Казкоммерцбанк | 1994-04 | слияние | Казкоммерцбанк | — | — | — | — | [KASE / ИРБИС, по материалам банка](https://kase.kz/en/information/news/show/127911/) | прочитано в оригинале | Банк «Астана-Холдинг» — не то же самое, что группа «Астана-Холдинг», купившая ТуранАлем |
| `H119` | Казкоммерцбанк | 1997-07-21 | покупка доли | иностранные инвесторы, депозитарные расписки | 28,27 | — | — | — | [KASE / ИРБИС, по материалам банка](https://kase.kz/en/information/news/show/127911/) | прочитано в оригинале | Частное размещение вместе с Global Securities, Турция |
| `H120` | Казкоммерцбанк | 2000-10 | снимок долей | Central Asian Investment Company, Астана | 45,74 | — | — | — | [KASE / ИРБИС, по материалам банка](https://kase.kz/en/information/news/show/127911/) | прочитано в оригинале | Ещё 32,09% у Bank of New York как номинального держателя и 17,75% у Н. Субханбердина |
| `H121` | Банк ТуранАлем | 1997-01-15 | слияние | Государство | 100 | — | — | — | [KASE / ИРБИС, по материалам банка](https://kase.kz/ru/information/news/show/128769/) | прочитано в оригинале | Алем — бывшее отделение Внешэкономбанка, Туран — Промстройбанка |
| `H122` | Банк ТуранАлем | 1998-03 | покупка контроля | «Консорциум казахстанских инвесторов» | 100 | 72 | — | — | [федеральный суд США, Нью-Йорк](https://case-law.vlex.com/vid/city-of-almaty-v-940205708) | не перепроверено | Американский суд: консорциум контролировал М. Аблязов |
| `H123` | Банк ТуранАлем | 2001-01 | снимок долей | компании группы «Астана-Холдинг» и другие | 59 | — | — | — | [KASE / ИРБИС, по материалам банка](https://kase.kz/ru/information/news/show/128769/) | прочитано в оригинале | Семь держателей более 5%; на 01.10.2000 у группы «Астана-Холдинг» 30,73% |
| `H124` | Народный банк | 1993 | создание | Государство | 100 | — | — | — | [Halyk Savings Bank / KASE](https://kase.kz/files/emitters/HSBK/hsbkf9e2_2006e.pdf) | не перепроверено | Отдельное юрлицо, целиком у государства |
| `H125` | Народный банк | 1998 | допэмиссия | покупатели не названы | 20 | — | — | — | [Halyk Savings Bank / KASE](https://kase.kz/files/emitters/HSBK/hsbkf9e2_2006e.pdf) | не перепроверено | Около 20% новых акций |
| `H126` | Народный банк | 1999-11 | снимок долей | Государство | 66,7 | — | — | — | [Halyk Savings Bank / KASE](https://kase.kz/files/emitters/HSBK/hsbkf9e2_2006e.pdf) | не перепроверено |  |
| `H127` | Народный банк | 1999-12 | покупка доли | Asia Invest, Комирбанк и АТФ Банк | 16,7 | — | — | — | [Halyk Savings Bank / KASE](https://kase.kz/files/emitters/HSBK/hsbkf9e2_2006e.pdf) | не перепроверено | Тендер; у государства осталось 50% и одна акция |
| `H128` | Народный банк | 2000-11 | допэмиссия | покупатели не названы | — | — | — | — | [Halyk Savings Bank / KASE](https://kase.kz/files/emitters/HSBK/hsbkf9e2_2006e.pdf) | не перепроверено | Доля государства размыта до 33,3% и одной акции |
| `H129` | Народный банк | 2001-11 | покупка доли | Мангистаумунайгаз, Mercury, Raimbek Bottlers, Рахимжан, Алтын Тараз | 33,33 | 41 | — | — | [Halyk Savings Bank / KASE](https://kase.kz/files/emitters/HSBK/hsbkf9e2_2006e.pdf) | не перепроверено | 340 ₸ за акцию; государство вышло полностью |
| `H130` | Народный банк | 2001-12 | покупка доли | группа компаний, в том числе Agys Ltd. и АТФ Банк | 33,33 | — | — | — | [Halyk Savings Bank / KASE](https://kase.kz/files/emitters/HSBK/hsbkf9e2_2006e.pdf) | не перепроверено | Цена перепродажи в прочитанной части не названа |
| `H131` | Народный банк | 2002 | снимок долей | Холдинговая группа «Алмекс» | 41,7 | — | — | — | [Halyk Savings Bank / KASE](https://kase.kz/files/emitters/HSBK/hsbkf9e2_2006e.pdf) | не перепроверено | Впервые купила акции в декабре 2001 года |
| `H132` | Народный банк | 2006-03 | снимок долей | Холдинговая группа «Алмекс» | 82,13 | — | — | — | [Halyk Savings Bank / KASE](https://kase.kz/files/emitters/HSBK/hsbkf9e2_2006e.pdf) | не перепроверено |  |
| `H133` | Банк ЦентрКредит | 1988-09-19 | создание | Алма-Атинский центральный кооперативный банк | — | — | — | — | [KASE / ИРБИС, по материалам банка](https://kase.kz/en/information/news/show/127586/) | прочитано в оригинале | При кооперативном объединении |
| `H134` | Банк ЦентрКредит | 1998-06-30 | слияние | Банк ЦентрКредит | — | — | — | — | [KASE / ИРБИС, по материалам банка](https://kase.kz/en/information/news/show/127586/) | прочитано в оригинале | Победа в тендере по постановлению № 1713 от 08.12.1997 |
| `H135` | Банк ЦентрКредит | 2000-10 | снимок долей | Государство | 16,54 | — | — | — | [KASE / ИРБИС, по материалам банка](https://kase.kz/en/information/news/show/127586/) | прочитано в оригинале | Департамент госимущества Минфина; у пяти частных держателей от 8,2 до 10,2% |
| `H136` | Евразийский банк | 1994-12-26 | создание | А. Машкевич, А. Ибрагимов, П. Шодиев | — | — | — | — | [Википедия](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D1%80%D0%B0%D0%B7%D0%B8%D0%B9%D1%81%D0%BA%D0%B8%D0%B9_%D0%B1%D0%B0%D0%BD%D0%BA) | не перепроверено | Дата регистрации; учредители по энциклопедии |
| `H137` | АТФ Банк | 1995-06 | создание | учредители по энциклопедии: Б. Утемуратов, Т. Кулибаев, Mees Pierson | — | — | — | — | [Википедия, копия WIKI 2](https://wiki2.org/ru/АТФБанк) | не перепроверено | Учредителей прочитанный первичный документ не называет |
| `H138` | АТФ Банк | 2007 | покупка контроля | UniCredit | — | — | — | — | [Forbes Kazakhstan](https://forbes.kz/articles/kazahstanskie_banki_kto_est_kto) | не перепроверено | С 2007 года главный акционер |
| `H139` | Нурбанк | 1992-08-03 | создание | не названы | — | — | — | — | [Forbes Kazakhstan](https://forbes.kz/articles/kazahstanskie_banki_kto_est_kto) | не перепроверено | Создан в Атырау |
| `H140` | Крамдс Банк | 1996-09 | вернулось государству | Государство | — | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/891381468272046760/pdf/multi-page.pdf) | не перепроверено | Закрыт четвёртый по величине банк |
| `H141` | Крамдс Банк | 1996-10 | вернулось государству | Государство | — | — | — | — | [МВФ](https://www.elibrary.imf.org/view/journals/002/1997/067/article-A001-en.xml) | не перепроверено | Лицензия отозвана в октябре |

## Ограничения
- Объекты попали в реестр, потому что о них писали иностранцы. Доля иностранцев завышена.
- «Не найдено» не значит, что события не было.
