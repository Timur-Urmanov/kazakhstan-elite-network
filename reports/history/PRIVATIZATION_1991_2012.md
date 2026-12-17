# Приватизация 1991–2012 годов по зарубежным документам

Первый проход, 18.12.2026. Предварительно. Реестр собран без опоры на рейтинг Forbes: в него вошли все крупные объекты, которые назвали прочитанные документы.

## Главное
- **Сначала крупные предприятия чаще получали иностранцы.** Первым негосударственным держателем иностранная компания была у 24 объектов из 34, казахстанская — у 4, совместная — у 6.
- **Управление часто шло раньше собственности.** У 15 объектов из 40 всё началось с договора управления или концессии.
- **Первые держатели удерживались плохо.** Судьба известна у 17 объектов: полностью сохранили 4, частично 4, потеряли или передали 9.
- **Обещания были намного больше цены.** «Южнефтегаз»: $120 млн и ещё $280 млн вложений. Актюбинская нефтяная компания: $325 млн и $4 млрд.
- **Цены в источниках расходятся в разы.** За «Казхром» посольство США называет $65 млн, диссертация со ссылкой на Калюжнову — $582,6 млн. Пользоваться одной цифрой нельзя.

## Как уходила собственность
Год на стрелке — начало следующего периода. Подписи «управление», «доля» и «контроль» означают разное. Интерактивная версия — `docs/history/index.html`.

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
  kazchrome2["группа Шодиева, ENRC<br/>казахстанский, контроль"]
  kazchrome0 -->|1995| kazchrome1
  kazchrome1 -->|1999| kazchrome2
```

### Павлодарский алюминиевый завод
```mermaid
flowchart TD
  paz0["Государство<br/>государство, контроль"]
  paz1["Trans World + группа Шодиева<br/>совместный, контроль"]
  paz2["группа Шодиева, ENRC<br/>казахстанский, контроль"]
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

Откуда берутся переходы 1998–1999 годов у «Казхрома» и алюминия: по отчёту Всемирного банка, Верховный суд отменил договорённости Trans World, позже стороны урегулировали спор. Точная дата перехода не установлена. У «Жезказганцветмета» 2002 год, начало контроля Кима и партнёров, взят из версии 7: зарубежные документы год выкупа не показали.

## Противоречия
| Объект | О чём | Значения | Источники |
|---|---|---|---|
| Жезказганцветмет → «Казахмыс» | цена | 49 / 351,1 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) |
| «Казхром»: Донской ГОК и ферросплавы | цена | 65 / 582,6 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) |
| «Казхром»: Донской ГОК и ферросплавы | обещанные вложения | 400 / 398 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) |
| Мангистаумунайгаз | доля | 70 / 60 | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) / [МВФ](https://www.elibrary.imf.org/view/journals/002/1998/084/article-A001-en.xml) |
| Мангистаумунайгаз | доля | 70 / 60 | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) / [Euromoney](https://www.euromoney.com/article/27bjsstsqxhkmh1335gm4/kazakhstan-builds-its-local-markets/) |
| Актобемунайгаз | доля | 65 / 60 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Jamestown Foundation](https://jamestown.org/program/kazakhstan-takes-first-steps-toward-blue-chips-sale/) |
| Разрез «Степной» | доля | 66 / 70 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Шымкентский НПЗ | покупатель | Vitol (тендер присуждён) / Kazvit, связана с Казкоммерцбанком (покупка контроля) | [МЭА / ОЭСР](https://www.oecd.org/content/dam/oecd/en/publications/reports/1998/05/caspian-oil-and-gas_g1gh19d6/9789264180970-en.pdf) / [PetroKazakhstan Inc. / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1013746/000104746904020261/a2138461zex-1_2.htm) |
| Мангистаумунайгаз | владелец | Central Asia Petroleum, Индонезия (покупка контроля) / Medco Energy, Индонезия (снимок долей) | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) / [Euromoney](https://www.euromoney.com/article/27bjsstsqxhkmh1335gm4/kazakhstan-builds-its-local-markets/) |
| Узеньмунайгаз | состоялась ли продажа | CNPC, Китай (тендер присуждён) / CNPC, Китай (покупка доли) | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) / [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Васильковское месторождение | владелец | группа Леваева (покупка контроля) / Государство (снимок долей) | [A. E. Peck, Routledge](https://epdf.pub/economic-development-in-kazakhstan-the-role-of-large-enterprises-and-foreign-inv.html) / [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) |

- «Жезказганцветмет»: $351,1 млн почти равны $49 млн цены и $300 млн обещаний. Вероятно, во второй цифре они сложены. Это предположение.
- Шымкентский НПЗ: МЭА называет победителем Vitol, документы компании — Kazvit, связанную с Казкоммерцбанком. Возможно, у Vitol и Kazvit было общее дело, но прочитанные документы этого не говорят.

## Все утверждения
Доли в процентах, деньги в млн долларов. «Снимок долей» — кто владел на дату документа, а не сделка.

| Объект | Дата | Что произошло | Кто получил | Доля | Цена | Обещано вложить | Источник | Примечание |
|---|---|---|---|--:|--:|--:|---|---|
| Жезказганцветмет → «Казахмыс» | 1995-06 | управление | Samsung | — | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | Договор доверительного управления; собственность не передавал. Давал преимущество при приватизации |
| Жезказганцветмет → «Казахмыс» | 1996-01 | покупка доли | покупатели не названы | 5 | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | Аукцион |
| Жезказганцветмет → «Казахмыс» | 1996-05 | покупка доли | Samsung | 40 | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | Аукцион |
| Жезказганцветмет → «Казахмыс» | 1996-05 | покупка доли | Samsung | — | 49 | 300 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Цена и обещания по данным посольства |
| Жезказганцветмет → «Казахмыс» | 1996 | покупка доли | Samsung Deutschland | 40 | 351,1 | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | Названо «всего»; похоже на цену вместе с обещаниями |
| Жезказганцветмет → «Казахмыс» | 2001-11 | покупка доли | сама компания, большая часть | 10,35 | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | Аукцион; купленные акции погашены при преобразовании |
| Жезказганцветмет → «Казахмыс» | 2002-12 | покупка доли | сама компания, большая часть | 24,65 | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | Аукцион; доля государства стала нулевой |
| Жезказганцветмет → «Казахмыс» | не датировано | покупка контроля | Владимир Ким, Олег Новачук, Ю. К. Ча | 97 | — | — | [KAZ Minerals](https://www.kazminerals.com/about-us/who-we-are/group-history/) | Выкуп менеджерами; год в прочитанной части не виден |
| Жезказганцветмет → «Казахмыс» | 2010-10-04 | вернулось государству | Самрук-Казына | 11 | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | Пакет Kazakhmys PLC; у государства стало 26% |
| Жезказганцветмет → «Казахмыс» | 2011-06 | снимок долей | Владимир Ким | 27,9 | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | Через Cuprum Holding и Perry Partners |
| Жезказганцветмет → «Казахмыс» | 2011-06 | снимок долей | Олег Новачук | 6,52 | — | — | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) | Через Harper Finance и Kinton Trade |
| Балхашский медный комбинат | 1995 | управление | CAM Finance | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | Договор отменён примерно через год |
| Балхашский медный комбинат | 1996 | тендер присуждён | Glencore, Phelps Dodge и Казкоммерцбанк | 83 | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | Консорциум на тендере; сделка до конца не доведена |
| Балхашский медный комбинат | 1997-04 | покупка контроля | Samsung | — | — | 700 | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | Сумма вложений — из диссертации Лунда |
| Карагандинский меткомбинат | 1995 | управление | Eisenberg Group | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | Договор не состоялся |
| Карагандинский меткомбинат | 1995-11 | управление | Ispat | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | С правом выкупа, которым компания потом воспользовалась |
| Карагандинский меткомбинат | 1995-11 | покупка контроля | Ispat | — | 225 | 450 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Посольство датирует покупку той же датой |
| Карагандинский меткомбинат | не датировано | снимок долей | Ispat | 100 | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | Опубликовано в 2002 году, дата долей не указана |
| «Казхром»: Донской ГОК и ферросплавы | 1995-10 | покупка контроля | Trans World и партнёры | — | 65 | 400 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Посольство называет только Trans World |
| «Казхром»: Донской ГОК и ферросплавы | 1996 | покупка контроля | Japan Chrome: Trans World и группа Шодиева, по 50% | 57,5 | 582,6 | 398 | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | Ещё $66,8 млн в бюджет. Порядок цен не сходится с данными посольства |
| «Казхром»: Донской ГОК и ферросплавы | не датировано | договор отменён | группа Шодиева | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | Верховный суд Казахстана отменил договорённости Trans World; спор потом урегулирован |
| «Казхром»: Донской ГОК и ферросплавы | не датировано | снимок долей | Евразийский банк | 57,14 | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | У государства 31,37%. Дата долей не указана |
| «Казхром»: Донской ГОК и ферросплавы | 2007 | снимок долей | основатели ENRC | — | — | — | [ENRC PLC](https://wpstorage7ceb827ed5.blob.core.windows.net/wpblob7ceb827ed5/formidable/17/AnnualReport2007.pdf) | Актив в группе к размещению в Лондоне |
| «Казхром»: Донской ГОК и ферросплавы | 1998 | договор отменён | группа Шодиева | — | — | — | [Высокий суд Британских Виргинских Островов](https://vg.vlex.com/vid/tykaz-chrome-corporation-ltd-793214925) | Суд БВО пишет, что казахстанский суд вынес окончательное решение в пользу группы Шодиева, хотя суд БВО велел прекратить тот процесс. Год — между приказом июня 1998 и решением мая 1999 года |
| «Казхром»: Донской ГОК и ферросплавы | 1994 | финансирование | Japan Chrome, Ivedon и Whiteswan, по 50% у Trans World и группы Шодиева | — | — | — | [Высокий суд Британских Виргинских Островов](https://vg.vlex.com/vid/tykaz-chrome-corporation-ltd-793214925) | Договорённость августа 1994 года; деньги на покупки — займы Trans World. Заводы в решении поимённо не названы, связь — через эти компании |
| Соколовско-Сарбайский ГОК | 1995 | управление | Ivedon: Trans World и группа Шодиева, по 50% | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | Пять лет управления |
| Соколовско-Сарбайский ГОК | не датировано | договор отменён | группа Шодиева | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | То же решение Верховного суда |
| Соколовско-Сарбайский ГОК | не датировано | снимок долей | Евразийский банк | 50,5 | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | У государства 39,5%. Дата долей не указана |
| Соколовско-Сарбайский ГОК | 1996 | покупка контроля | основатели ENRC | — | — | — | [ENRC PLC](https://wpstorage7ceb827ed5.blob.core.windows.net/wpblob7ceb827ed5/formidable/17/AnnualReport2007.pdf) | Компания сама датирует приобретение 1996 годом |
| Павлодарский алюминиевый завод | 1994 | управление | Whiteswan: Trans World и группа Шодиева, по 50% | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |  |
| Павлодарский алюминиевый завод | 1995 | покупка контроля | Whiteswan: Trans World и группа Шодиева, по 50% | 52,75 | 22,1 | 123 | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | Куплено управляющим без тендера, по данным диссертации; год приблизительный |
| Павлодарский алюминиевый завод | не датировано | договор отменён | группа Шодиева | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | То же решение Верховного суда |
| Павлодарский алюминиевый завод | не датировано | снимок долей | Евразийский банк | 56,48 | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | У государства 31,68%. Дата долей не указана |
| «Казцинк»: свинец и цинк Востока | 1995 | управление | Metalou, Казахстан | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | Усть-Каменогорск и Зыряновск |
| «Казцинк»: свинец и цинк Востока | 1996 | договор отменён | Государство | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | Усть-Каменогорский и Лениногорский комбинаты |
| «Казцинк»: свинец и цинк Востока | 1997-01 | покупка контроля | Glencore и Asturiana de Zinc | 62,4 | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | Через Kazastur Zinc |
| «Казцинк»: свинец и цинк Востока | 1997 | покупка контроля | Glencore и Asturiana de Zinc | 62,4 | — | 400 | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | И погасить $133 млн долгов; в 1999 году доля выросла до 72,32% |
| «Казцинк»: свинец и цинк Востока | не датировано | снимок долей | Glencore | 62 | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | У государства 28%. Расходится с 72,32% |
| Усть-Каменогорский титано-магниевый | 1998 | снимок долей | Specialty Metals, Бельгия | 65 | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | У государства 15,5%. Дата покупки не названа |
| Усть-Каменогорский титано-магниевый | не датировано | снимок долей | Specialty Metals, Бельгия | 64 | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | У государства 15,5%. Дата долей не указана |
| Жайремский ГОК | 1995 | управление | Nakosta, Швейцария | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | Пять лет |
| Жайремский ГОК | 1996 | покупка доли | Nakosta, Швейцария | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | Размер доли не назван |
| Жайремский ГОК | 2007 | снимок долей | основатели ENRC | — | — | — | [ENRC PLC](https://wpstorage7ceb827ed5.blob.core.windows.net/wpblob7ceb827ed5/formidable/17/AnnualReport2007.pdf) | В составе ферросплавного подразделения; как перешёл, не прочитано |
| Лисаковский ГОК | не датировано | снимок долей | Ispat | 100 | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | Дата долей не указана |
| Карагайлинские рудники | 1995 | управление | Postovalov, Казахстан | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) | Рудники закрыты; с 2001 года у «Казахмыса» |
| Карагайлинские рудники | 2001 | покупка контроля | Казахмыс | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) |  |
| Шымкентский свинцовый завод | 1997 | управление | RR Kazakhstan Trade | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | Договор назван ненадёжным |
| Ачисай | 1997 | управление | River International | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | Договор назван ненадёжным |
| Акчатау | 1997 | управление | Novo-Trading, Швейцария | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | Договор назван ненадёжным |
| Васильковское месторождение | 2000 | покупка контроля | группа Леваева | — | — | — | [A. E. Peck, Routledge](https://epdf.pub/economic-development-in-kazakhstan-the-role-of-large-enterprises-and-foreign-inv.html) | Продано в середине 2000 года |
| Васильковское месторождение | не датировано | снимок долей | Государство | 90 | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/402311468775805892/pdf/multi0page.pdf) | Опубликовано в 2002 году: 90% у государства, доверительное управление. Противоречит Peck |
| Каратау, фосфориты | 1998 | управление | Texuna, Гонконг | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | Заводы стояли; год по обзору 1999 года приблизителен |
| Южнефтегаз | 1996-08-26 | покупка контроля | Hurricane Hydrocarbons | — | 120 | 280 | [PetroKazakhstan Inc. / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1013746/000104746904020261/a2138461zex-1_2.htm) | Дата договора; закрыто 12.12.1996. Все простые акции |
| Южнефтегаз | 1996-11 | покупка контроля | Hurricane Hydrocarbons | — | 120 | 280 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Цена и обещания совпали с отчётом компании |
| Южнефтегаз | 2003-12-31 | снимок долей | PetroKazakhstan, прежде Hurricane | 93,9 | — | — | [PetroKazakhstan Inc. / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1013746/000104746904020261/a2138461zex-1_2.htm) | Доля голосующих акций |
| Шымкентский НПЗ | 1996-06 | тендер присуждён | Vitol | 85 | 60 | 150 | [МЭА / ОЭСР](https://www.oecd.org/content/dam/oecd/en/publications/reports/1998/05/caspian-oil-and-gas_g1gh19d6/9789264180970-en.pdf) | Названа торговая компания Vitol |
| Шымкентский НПЗ | 1996-07 | покупка контроля | Kazvit, связана с Казкоммерцбанком | — | — | 150 | [KASE / ИРБИС](https://kase.kz/en/information/news/show/129047/) | Гибралтарская компания, все простые акции; вложения до 31.12.2001 |
| Шымкентский НПЗ | 1996-07 | покупка контроля | Kazvit, связана с Казкоммерцбанком | — | — | — | [PetroKazakhstan Inc. / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1013746/000104746904020261/a2138461zex-1_2.htm) | Связь с банком указана прямо |
| Шымкентский НПЗ | 1998-01 | покупка контроля | Central Asian Industrial Holdings | — | — | — | [PetroKazakhstan Inc. / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1013746/000104746904020261/a2138461zex-1_2.htm) | Вместе с обязательствами перед государством |
| Шымкентский НПЗ | 2000-03-31 | покупка контроля | Hurricane Hydrocarbons | 88,4 | 118 | — | [PetroKazakhstan Inc. / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1013746/000104746904020261/a2138461zex-1_2.htm) | $45,1 млн деньгами, остальное акциями и правами на них |
| Шымкентский НПЗ | 2002-12 | снимок долей | Central Asian Industrial Holdings | 19 | — | — | [PetroKazakhstan Inc. / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1013746/000104746904020261/a2138461zex-1_2.htm) | Доля в самой Hurricane: 29,4% → 19%; в марте 2004 года — 7,4% |
| Мангистаумунайгаз | 1997-04 | покупка контроля | Central Asia Petroleum, Индонезия | 70 | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |  |
| Мангистаумунайгаз | 1997 | покупка контроля | не назван | 60 | — | — | [МВФ](https://www.elibrary.imf.org/view/journals/002/1998/084/article-A001-en.xml) | Расходится с 70% |
| Мангистаумунайгаз | 1998-04 | снимок долей | Medco Energy, Индонезия | 60 | — | — | [Euromoney](https://www.euromoney.com/article/27bjsstsqxhkmh1335gm4/kazakhstan-builds-its-local-markets/) | Другой владелец назван прямо |
| Мангистаумунайгаз | 1997 | покупка контроля | Central Asia Petroleum, Индонезия | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Контрольный пакет, цена не названа |
| Актобемунайгаз | 1997 | покупка контроля | CNPC, Китай | 65 | 325 | 4 000 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Лето 1997 года; вложения — в месторождение и трубопровод |
| Актобемунайгаз | 1998-04 | снимок долей | иностранные владельцы | 60 | — | — | [Jamestown Foundation](https://jamestown.org/program/kazakhstan-takes-first-steps-toward-blue-chips-sale/) | Расходится с 65% |
| Узеньмунайгаз | 1997-07 | тендер присуждён | CNPC, Китай | — | 52 | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | К июлю 1999 года договор не подписан |
| Узеньмунайгаз | 1997 | покупка доли | CNPC, Китай | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | Названо продажей; посольство пишет, что договора нет |
| Каражанбасмунай | 1997 | покупка контроля | Triton-Vuko, Индонезия | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Весна 1997 года; цена не раскрыта |
| Тенгизшевройл | 1993 | совместное предприятие | Chevron | — | — | 20 000 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Соглашение на 40 лет |
| Тенгизшевройл | 1996 | покупка доли | Mobil | 25 | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) |  |
| Тенгизшевройл | 1997-03 | покупка доли | ЛУКОЙЛ | 5 | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) |  |
| Каракудукмунай | 1995-01-03 | совместное предприятие | Мунайгаз, «Жаркын», Central Asian Oil | — | — | — | [Chaparral Resources / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/0000019252/000102189097000116/0001021890-97-000116.txt) | Учредители; в их числе казахстанское товарищество |
| Каракудукмунай | 1997-07-24 | вернулось государству | Казахойл | 40 | — | — | [Chaparral Resources / SEC EDGAR](https://www.sec.gov/Archives/edgar/data/0000019252/000100009698000244/0001000096-98-000244.txt) | По правительственным указам № 410 и № 1287 |
| Атырауский НПЗ | 1999-05 | вернулось государству | Казахойл | 45 | 10 | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Продавец не назван |
| Атырауский НПЗ | 2001-03 | снимок долей | Казахойл | 86 | — | — | [KASE / ИРБИС](https://kase.kz/en/information/news/show/129047/) | По данным эмитента Шымкентского НПЗ |
| Павлодарский НПЗ | 1996 | концессия или аренда | CCL Oil, США | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Концессия на пять лет, не продажа |
| Павлодарский НПЗ | 2000-11 | покупка контроля | Мангистаумунайгаз | 51 | — | — | [KASE / ИРБИС](https://kase.kz/en/information/news/show/129047/) | Передан контрольный пакет |
| Разрез «Богатырь» | 1996-10 | покупка контроля | Access Industries, США | — | 40 | 550 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Цена «больше $40 млн» вместе с пакетом «Степного» |
| Разрез «Степной» | 1996-10 | покупка доли | Access Industries, США | 66 | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Цена общая с «Богатырём» |
| Разрез «Степной» | 1996 | покупка доли | Access Industries, США | 70 | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | Расходится с 66% |
| Разрез «Степной» | 1996 | покупка доли | Japan Chrome: Trans World и группа Шодиева, по 50% | 30 | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |  |
| Разрез «Восточный» | 1996 | покупка контроля | Japan Chrome: Trans World и группа Шодиева, по 50% | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |  |
| Разрез «Северный» | 1996 | покупка контроля | РАО «ЕЭС», Россия | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | Год общий для продаж разрезов |
| Шубарколь | 1996 | концессия или аренда | Global Mineral Resources, США | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | Аренда; год начала приблизителен |
| Шубарколь | 1998 | договор отменён | Государство | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |  |
| Майкубен | 1996 | покупка доли | HTD, Германия | 50 | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | Год общий для продаж разрезов |
| Борлы | 1997-05 | покупка контроля | Samsung | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) | Затем в составе «Казахмыса» |
| 15 шахт Караганды | 1996 | покупка контроля | Ispat | — | — | — | [Лундский университет](https://scispace.com/pdf/internationalization-of-production-in-kazakhstan-and-its-199ve93fi0.pdf) |  |
| Экибастузская ГРЭС-1 | 1996-08 | покупка контроля | AES, США | — | — | 500 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Цена не раскрыта; позже начат арбитраж |
| Алматыэнерго | 1996-10 | концессия или аренда | Tractebel, Бельгия | — | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Право управления |
| Казахтелеком | 1997-05 | покупка доли | Daewoo, Корея | 40 | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) |  |
| Казахтелеком | 1998-02 | покупка доли | Казкоммерцбанк | 30 | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Три четверти пакета Daewoo; доля 30% — наш расчёт |
| Банк ТуранАлем | 1997 | финансирование | Банк ТуранАлем | — | — | — | [Всемирный банк](https://documents1.worldbank.org/curated/en/891381468272046760/pdf/multi-page.pdf) | Перед продажей: $90 млн от правительства и около $60 млн займа Нацбанка |
| Банк ТуранАлем | 1998-03 | покупка контроля | консорциум казахстанских инвесторов | 100 | 72 | — | [KASE / ИРБИС](https://kase.kz/ru/information/news/show/128769/) | Закрытый аукцион; в консорциуме группа «Астана-Холдинг» |
| Банк ТуранАлем | 1998-03 | покупка контроля | группа казахстанских компаний | 100 | — | — | [TuranAlem Finance B.V.](http://data.cbonds.info/emissions/2961/TuranalemFinanc15_Prospectus.pdf) | Конкурсный аукцион |
| Банк ТуранАлем | 1998 | покупка контроля | М. Аблязов и консорциум | — | 72 | — | [МЦУИС (ICSID)](https://icsid.worldbank.org/sites/default/files/parties_publications/C8394/Claimants'%20documents/CL%20-%20Exhibits/CL-0173.pdf) | Со слов самого участника |
| Народный банк | 1998-03 | покупка доли | покупатели не названы | 18 | — | — | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Контроль остался у государства |
| Алматинская табачная фабрика | 1993 | покупка контроля | Philip Morris, США | — | — | 350 | [Посольство США / Госдепартамент](https://1997-2001.state.gov/about_state/business/com_guides/2000/europe/kazakh_CCG2000.pdf) | Соглашение о вложениях; цена не названа |

## Ограничения
- Объекты попали в реестр, потому что о них написали иностранцы. Мелкие и чисто казахстанские продажи там почти не видны, поэтому доля иностранцев завышена.
- Участники конкурсов, источники денег и выполнение обещаний известны лишь по нескольким объектам.
- «Не найдено» не означает, что события не было.
