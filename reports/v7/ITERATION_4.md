# Версия 7, четвёртая итерация

17.12.2026. Только Казахстан. Независимой проверки ещё не было. Веб-запросов: 20 из 20. Часть документов прочитана во фрагментах, это отмечено в `sources_v7_4`.

## Главное
- **Цены меняют картину, но ненадёжно.** Точная цена найдена у 27 из 96 сделок. По числу участникам рейтингов досталось 54% активов, по точным ценам — 50%, с оценками — 32%.
- **Управление — не собственность.** 9 из 46 событий приватизации были только передачей в управление. Проспект Kazakhmys прямо говорит это о Samsung.
- **Действующая связь с властью не выглядит защитой.** Реже выпадают те, у кого связь была в прошлом. Выходов при действующей связи 5–8, поэтому вывод предварительный.
- **Расхождение «21 из 36» устранено.** На странице и в отчётах теперь одно определение: 19 из 38 групп.

## 1. Движение капитала
### Кому достались активы: по числу и по цене
| Получатель | Продаж | По числу | С точной ценой | $ млн | Доля | С оценками | $ млн | Доля |
|---|---|---|---|---|---|---|---|---|
| участник рейтингов | 29 | 54% | 7 | 3 141 | 50% | 9 | 3 423 | 32% |
| государство | 9 | 17% | 0 | нет цен | — | 2 | 2 838 | 26% |
| иностранная компания | 8 | 15% | 2 | 2 178 | 35% | 4 | 3 638 | 34% |
| другой частный владелец | 6 | 11% | 1 | 140 | 2% | 1 | 140 | 1% |
| публичный рынок | 2 | 4% | 2 | 810 | 13% | 2 | 810 | 7% |
| получатель не установлен | 11 | — | 2 | 24 | — | 2 | 24 | — |

Неизвестная цена в сумму не входит и нулём не считается. Доли посчитаны среди известных получателей.

**Почему этим долям нельзя доверять:**

| Набор цен | Сделок | Всего, $ млн | Доля участников | 95% интервал | Без одной сделки | Доля трёх крупнейших |
|---|---|---|---|---|---|---|
| точные цены | 12 | 6 268 | 50% | 8%–93% | от 38% (без «ERG / ENRC») до 76% (без «АТФ Банк») | 71% |
| все, включая оценки | 18 | 10 848 | 32% | 6%–71% | от 23% (без «ERG / ENRC») до 42% (без «Мангистаумунайгаз») | 56% |

- Возвраты государству идут без цены. Поэтому по деньгам государство почти не видно, хотя оно получило 9 активов.
- Номинальная цена — не стоимость. Казкоммерцбанк продан по 1 ₸ за пакет, и покупатель обязался внести в него 185 млрд ₸. Такие сделки записаны отдельно.
- Цены чаще находятся у компаний с публичной отчётностью, поэтому сделки с ценой — не случайная часть выборки.

**Если допущения другие:**

| Допущение | Всего, $ млн | Доля участников |
|---|---|---|
| основной расчёт | 6 268 | 50% |
| у АТФ Банка только доли Булата и Алидара Утемуратовых на 01.01.2007 | 4 689 | 67% |
| без сделок, закрытие которых не подтверждено | 6 208 | 51% |
| приближённые курсы: тенге дороже на 10% | 6 281 | 50% |
| приближённые курсы: тенге дешевле на 10% | 6 256 | 50% |

Каждая цена сверена с долей, к которой она относится: [PRICE_AUDIT.md](PRICE_AUDIT.md).

### Между кем прошли сделки
«Прежняя элита» — списки 2012 и 2013 годов, «новичок» — впервые в списке с 2014 года.

| Канал | Сделок | С ценой | $ млн | Перешёл контроль |
|---|---|---|---|---|
| вне рейтингов → новичок | 17 | 11 | 333 | 13 |
| прежняя элита → прежняя элита | 16 | 3 | 1 884 | 7 |
| прежняя элита → новичок | 10 | 4 | 1 331 | 7 |
| вне рейтингов → прежняя элита | 10 | 4 | 556 | 5 |
| прежняя элита → иностранная компания | 6 | 2 | 2 178 | 3 |
| новичок → получатель не установлен | 6 | 2 | 24 | 1 |
| прежняя элита → государство | 5 | 0 | нет цен | 3 |
| прежняя элита → получатель не установлен | 5 | 0 | нет цен | 4 |
| прежняя элита → другой частный | 4 | 0 | нет цен | 1 |
| новичок → государство | 4 | 0 | нет цен | 1 |
| вне рейтингов → другой частный | 3 | 0 | нет цен | 2 |
| новичок → иностранная компания | 2 | 0 | нет цен | 1 |
| новичок → другой частный | 2 | 1 | 140 | 1 |
| новичок → новичок | 2 | 0 | нет цен | 1 |
| прежняя элита → публичный рынок | 2 | 2 | 810 | 0 |
| внутри семьи | 1 | 0 | нет цен | 1 |
| новичок → прежняя элита | 1 | 1 | 5 | 1 |

### Был ли покупатель в рейтинге на дату сделки
Считаются покупатели в сделках, где продавал участник рейтинга.

| Положение покупателя | Покупателей |
|---|---|
| в последнем рейтинге до сделки | 26 |
| вошёл в рейтинг после сделки | 5 |
| рейтинга ещё не было | 1 |
| неизвестно: год известен, месяц нет | 1 |

### Контроль, форма, деньги
- Контроль перешёл в 52 сделках, не перешёл в 26, стал совместным в 6, не установлен в 12. Обычно это вывод из размера доли: больше 50% считается переходом.
- Форма описана источником у 23 сделок, источник денег — у 10. Остальные записаны как «продажа, форма по прессе».
- Конечный владелец после сделки назван у 77. Названный прессой владелец — ещё не подтверждённый бенефициар.

### Исправлено
- **АТФ Банк**, 2013 → 2013-03-15. Дата объявления сделки уточнена до дня. [Forbes Kazakhstan](https://forbes.kz/articles/50_samyih_bogatyih_lyudey_kazahstana), [Bloomberg / Forbes Kazakhstan](https://forbes.kz/articles/bulat_utemuratov_dal_intervyu_jurnalu_bloomberg), [Forbes Kazakhstan](https://forbes.kz/finances/markets/galimjan_esenov_kupil_atf_bank/), [Forbes Kazakhstan / Reuters](https://forbes.kz/finances/markets/unicredit_mojet_prodat_atf_bank_zyatyu_esimova_za_500_mln)
- **PayBox Technologies**, 2022 → 2023-02-10. Закрытие по отчёту покупателя, Freedom Holding. [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2023_1686157090), [SEC](https://www.sec.gov/Archives/edgar/data/924805/000092480523000076/frhc-20230331.htm)
- **Ticketon Events**, 2022 → 2022-09-30. Закрытие по отчёту покупателя, Freedom Holding. [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2023_1686157090), [SEC](https://www.sec.gov/Archives/edgar/data/924805/000092480523000076/frhc-20230331.htm)
- **Лондон-Алматы**, 2022 → 2022-09-01. Закрытие по примечанию к отчётности покупателя, Freedom Holding; в описании бизнеса стоит 27 августа. [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2023_1686157090), [SEC](https://www.sec.gov/Archives/edgar/data/924805/000092480523000076/frhc-20230331.htm)
- **Российская часть Freedom Holding**, 2023 → 2023-02-28. Сделка закрыта 28 февраля 2023 года; продавец — Freedom Holding, где у Турлова около 70%. [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2023_1686157090), [SEC](https://www.sec.gov/Archives/edgar/data/924805/000092480523000076/frhc-20230331.htm)
- **Aviata и Chocotravel**, 2023-04 → 2023-04-26. Закрытие по отчёту покупателя, Freedom Holding. До сделки у Турлова было значительное влияние на обе фирмы. [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2023_1686157090), [Freedom Holding Corp. / SEC, копия на сайте эмитента](https://ir.freedomholdingcorp.com/all-sec-filings/content/0000924805-24-000041/frhc-20240331.htm), [SEC](https://www.sec.gov/Archives/edgar/data/924805/000092480523000076/frhc-20230331.htm)
- **Казахтелеком**, 2026-09 → 2026-04. Пакет выкупили в апреле 2026 года. 1 сентября Артыкбаев вышел из самой компании Telecom Systems, у которой акций уже не было. [Forbes Kazakhstan](https://forbes.kz/articles/nurlan-artykbaev-prodal-svoyu-dolyu-v-kazahtelekome-159f74), [Forbes Kazakhstan](https://forbes.kz/articles/nurlan-artykbaev-perestal-vladet-telecom-systems), [repost.news](https://repost.news/news/132431-polnaja_monopolizatcija_svjazi_kak_gosudarstvo_vykupilo_dolju_nurlana_artykbaeva_i_okonchateljno_podmjalo_pod_sebja_kazahtelekom), [National Business](https://nationalbusiness.kz/news/paket-za-48-milliardov/)
- Добавлена сделка 96: 60% Bilim Group.

### Сделки с ценой
| Дата | Актив | Цена за долю, % | $ млн | Вид | Примечание | Источники |
|---|---|---|---|---|---|---|
| 2009 | Мангистаумунайгаз | 100 | 2750,0 | оценка или расчёт | середина оценок экспертов $2,5–3 млрд; бывший банкир Аблязов, заинтересованное лицо, писал о более чем $6 млрд | [Ак Жайык](https://azh.kz/ru/news/view/4035), [Forbes Kazakhstan](https://forbes.kz/ranking/object/53), [Курсив](https://kz.kursiv.media/2009-04-23/chey-mmg-bolshe/), [Казинформ / zakon.kz](https://online.zakon.kz/Document/?doc_id=30371274) |
| 2007 | АТФ Банк | 91,8 | 2117,0 | точная цена | за 91,8% капитала: $1 661 млн за обыкновенные и $456 млн за привилегированные акции; позже полагалась доплата, связанная с прибылью 2007 года, её размер не прочитан | [Bloomberg / Forbes Kazakhstan](https://forbes.kz/articles/bulat_utemuratov_dal_intervyu_jurnalu_bloomberg), [KASE](https://kase.kz/files/emitters/ATFB/atfbf7b6_2007.pdf), [UniCredit](https://www.unicreditgroup.eu/en/press-media/press-releases-price-sensitive/2007/PressRelease0154.html), [UniCredit](https://www.unicreditgroup.eu/en/press-media/press-releases-price-sensitive/2007/PressRelease0229.html) |
| 2025 | RG Gold | — | 1200,0 | оценка или расчёт | предварительная цена всей компании; доля группы меньше | [Forbes Kazakhstan](https://forbes.kz/articles/75-bogateyshih-biznesmenov-kazahstana-2026-1b488a) |
| 2013-11 | ERG / ENRC | 26 | 1194,0 | точная цена | $875 млн деньгами и 77 млн акций Kazakhmys, за вычетом расходов | [KASE](https://kase.kz/files/emitters/GB_KZMS/gb_kzmsf9_070813.pdf), [Kazakhmys PLC / HKEX](https://www.hkexnews.hk/listedco/listconews/sehk/2014/0401/ltn201404012057.pdf) |
| 2025-12-05 | Корпорация Казахмыс | 100 | 1160,43 | точная цена | денежное возмещение по отчётности продавца; $1,2 млрд финансирования Mercuria — другая сумма, не цена; средний курс декабря 2025 года, выведен из статьи: 595,3 млрд ₸ = $1,16 млрд | [Kapital.kz](https://kapital.kz/business/153099/po-kakoj-cene-prodana-korporaciya-kazahmys.html), [Forbes Kazakhstan](https://forbes.kz/articles/75-bogateyshih-biznesmenov-kazahstana-2026-1b488a), [Ulysmedia](https://ulysmedia.kz/news/81017-stala-izvestna-realnaia-tsena-kazakhmysa-skolko-artykbaev-zaplatil-kimu-i-ogaiu/) |
| 2021-05-25 | Казфосфат | 100 | 611,2 | точная цена | за всю компанию, источник пишет «порядка» | [Forbes Kazakhstan](https://forbes.kz/articles/ot-kazfosfata-do-fitnesa-i-hleba-biznes-imperiya-ayzhan-esim-d6fe6d) |
| 2013-03-15 | АТФ Банк | 100 | 493,0 | оценка или расчёт | сумма не раскрыта; собственный капитал банка как верхняя граница, у Reuters — около $500 млн | [Forbes Kazakhstan](https://forbes.kz/articles/50_samyih_bogatyih_lyudey_kazahstana), [Bloomberg / Forbes Kazakhstan](https://forbes.kz/articles/bulat_utemuratov_dal_intervyu_jurnalu_bloomberg), [Forbes Kazakhstan](https://forbes.kz/finances/markets/galimjan_esenov_kupil_atf_bank/), [Forbes Kazakhstan / Reuters](https://forbes.kz/finances/markets/unicredit_mojet_prodat_atf_bank_zyatyu_esimova_za_500_mln) |
| 2025-11 | Halyk Bank | 7,5 | 475,4 | точная цена | — | [Forbes Kazakhstan](https://forbes.kz/articles/kak-biznesmeny-izspiska-forbes-kazakhstan-tasovali-bankovskuyu-kolodu), [Forbes Kazakhstan](https://forbes.kz/articles/75-bogateyshih-biznesmenov-kazahstana-2026-1b488a) |
| 2014-07-04 | БТА Банк | 46,5 | 465,0 | не меньше | доля Казкоммерцбанка; сколько заплатил Ракишев за такую же, не прочитано; из источника: 72,075 млрд ₸ = $465 млн | [Forbes Kazakhstan](https://forbes.kz/articles/na_spasenie_bta_gosudarstvo_potratilo_14_mlrd), [Forbes Kazakhstan](https://forbes.kz/ranking/object/48), [Kapital.kz](https://kapital.kz/finance/37286/v-bta-banke-oboznachili-tsenu-vykupa-svoikh-aktsiy.html), [Казкоммерцбанк / KASE](https://kase.kz/files/emitters/KKGB/kkgbp_2014_rus.pdf) |
| 2024-01 | Kaspi.kz | — | 334,4 | точная цена | — | [Forbes Kazakhstan](https://forbes.kz/articles/75-bogateyshih-biznesmenov-kazahstana-2025) |
| 2007 | Eurasia Gold | 100 | 260,0 | оценка или расчёт | цена всех акций по предложению 14 мая 2007 года; 0,85 канадского доллара за акцию | [Forbes Kazakhstan](https://forbes.kz/articles/50_bogateyshih_biznesmenov_kazahstana), [Kazakhmys PLC / KASE](https://kase.kz/en/information/news/show/1023459/) |
| 2026-04 | Kcell (KC Holding) | 14,87 | 202,84 | оценка или расчёт | биржевая стоимость пакета, а не цена сделки; приближённый курс 490, не сверен | [Forbes Kazakhstan](https://forbes.kz/articles/75-bogateyshih-biznesmenov-kazahstana-2026-1b488a) |
| 2023-02-28 | Российская часть Freedom Holding | 100 | 140,0 | точная цена | 88,5 млн — принятый покупателем долг, 51,5 млн — деньги; прежние 33 и 107 млн — оценка по осеннему курсу | [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2023_1686157090), [SEC](https://www.sec.gov/Archives/edgar/data/924805/000092480523000076/frhc-20230331.htm) |
| 2024 | TNS+ | 49 | 137,5 | точная цена | — | [Forbes Kazakhstan](https://forbes.kz/articles/75-bogateyshih-biznesmenov-kazahstana-2025) |
| 2026-04 | Казахтелеком | 9,2 | 87,76 | оценка или расчёт | середина расчёта 41–45 млрд ₸ по средней цене выкупа; приближённый курс 490, не сверен | [Forbes Kazakhstan](https://forbes.kz/articles/nurlan-artykbaev-prodal-svoyu-dolyu-v-kazahtelekome-159f74), [Forbes Kazakhstan](https://forbes.kz/articles/nurlan-artykbaev-perestal-vladet-telecom-systems), [repost.news](https://repost.news/news/132431-polnaja_monopolizatcija_svjazi_kak_gosudarstvo_vykupilo_dolju_nurlana_artykbaeva_i_okonchateljno_podmjalo_pod_sebja_kazahtelekom), [National Business](https://nationalbusiness.kz/news/paket-za-48-milliardov/) |
| 2025-12 | Home Credit Bank | 26,8 | 87,08 | не меньше | только первые 26,8% банка; цена остальных 73,2% не раскрыта; приближённый курс 530, не сверен | [Forbes Kazakhstan](https://forbes.kz/articles/kak-biznesmeny-izspiska-forbes-kazakhstan-tasovali-bankovskuyu-kolodu) |
| 2024-12 | Казахтелеком | 9,19 | 82,25 | точная цена | 983 350 акций; рассрочка; приближённый курс 520, не сверен | [Forbes Kazakhstan](https://forbes.kz/articles/zaskolko-vladelets-qazaq-stroy-nurlan-artykbaev-kupil-dolyu-vkazahtelekome-115ccf), [Курсив](https://kz.kursiv.media/2025-08-08/zhnb-kompaniya-kazahstanskogo-millionera-uvelichila-svoyu-dolyu-v-kazahtelekome/) |
| 2025-07 | Jusan / Alatau City Bank | 20,11 | 79,0 | не меньше | известна только цена последних 20,11%, 40,9 млрд ₸ | [Forbes Kazakhstan](https://forbes.kz/articles/kak-biznesmeny-izspiska-forbes-kazakhstan-tasovali-bankovskuyu-kolodu), [Kapital.kz](https://kapital.kz/finance/138720/vyacheslav-kim-zavershil-priobretenie-alatau-city-bank.html), [Forbes Kazakhstan](https://forbes.kz/articles/75-bogateyshih-biznesmenov-kazahstana-2026-1b488a) |
| 2025-10 | Tenge Bank, Узбекистан | 49 | 60,76 | точная цена | — | [Forbes Kazakhstan](https://forbes.kz/articles/kak-biznesmeny-izspiska-forbes-kazakhstan-tasovali-bankovskuyu-kolodu) |
| 2020-12-28 | Bank Kassa Nova | 100 | 52,9 | точная цена | — | [Курсив](https://kz.kursiv.media/2020-12-21/fridom-finans-poluchila-razreshenie-na-pokupku-banka-kassa-nova/), [SEC](https://www.sec.gov/Archives/edgar/data/924805/000165495420013978/frhc-20201231.htm) |
| 2022-03 | Галаз и Компания | 99,9 | 47,3 | точная цена | 20,5 млрд ₸ | [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2023_1686157090) |
| 2025-02 | Aitas KZ | 14,34 | 37,06 | точная цена | опционы 2019 года; приближённый курс 510, не сверен | [Forbes Kazakhstan](https://forbes.kz/articles/75-bogateyshih-biznesmenov-kazahstana-2025) |
| 2024-04 | Halyk Bank Кыргызстан | — | 35,03 | точная цена | аудиторский отчёт за 2024 год; приближённый курс 447, не сверен | [Forbes Kazakhstan](https://forbes.kz/articles/75-bogateyshih-biznesmenov-kazahstana-2025) |
| 2023-04-26 | Aviata и Chocotravel | 100 | 33,3 | точная цена | 31,318 млн за Aviata и около 2,0 млн за Internet-Tourism; до закрытия называли 32,3 млн | [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2023_1686157090), [Freedom Holding Corp. / SEC, копия на сайте эмитента](https://ir.freedomholdingcorp.com/all-sec-filings/content/0000924805-24-000041/frhc-20240331.htm), [SEC](https://www.sec.gov/Archives/edgar/data/924805/000092480523000076/frhc-20230331.htm) |
| 2025-04-30 | ASTEL | 100 | 22,64 | точная цена | 11,46 млрд ₸ | [Forbes Kazakhstan](https://forbes.kz/articles/freedom-telecom-peredal-sputnikovogo-operatora-v-druguyu-kompaniyu-006d1d), [Freedom Holding Corp. / SEC, копия на сайте эмитента](https://ir.freedomholdingcorp.com/all-sec-filings/content/0000924805-26-000012/frhc-20260331.htm) |
| 2026-09-09 | Bilim Group | 60 | 19,82 | точная цена | — | [Digital Business](https://digitalbusiness.kz/2026-08-06/freedom-holding-corp-stal-osnovnim-vladeltsem-bilim-group/), [Forbes Kazakhstan](https://forbes.kz/articles/vkakuyu-summu-oboshlas-turlovu-dolya-vbilim-group), [Freedom Holding Corp. / SEC](https://www.sec.gov/Archives/edgar/data/0000924805/000092480526000063/frhc-20260930.htm), [24.kz](https://24.kz/ru/news/social/809301-vosem-chasov-na-vosstanovlenie-kak-bilimclass-freedom-holding-timura-turlova-perezhil-nochnuyu-kiberataku) |
| 2022-09-01 | Лондон-Алматы | 100 | 16,34 | точная цена | — | [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2023_1686157090), [SEC](https://www.sec.gov/Archives/edgar/data/924805/000092480523000076/frhc-20230331.htm) |
| 2021-06 | ГК «Бенкала» | 43,27 | 14,97 | точная цена | — | [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2022_1654464619) |
| 2023-02-10 | PayBox Technologies | — | 11,66 | точная цена | — | [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2023_1686157090), [SEC](https://www.sec.gov/Archives/edgar/data/924805/000092480523000076/frhc-20230331.htm) |
| 2021-10 | ГК «Бенкала» | 26,73 | 9,46 | точная цена | — | [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2022_1654464619) |
| 2022-04 | СП «Жетымшокы» | 60 | 5,17 | точная цена | отчёт покупателя; приближённый курс 445, не сверен | [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2023_1686157090) |
| 2025 | IL-TOV | 100 | 4,04 | точная цена | приближённый курс 520, не сверен | [Forbes Kazakhstan](https://forbes.kz/articles/75-bogateyshih-biznesmenov-kazahstana-2026-1b488a) |
| 2022-09-30 | Ticketon Events | 100 | 3,0 | точная цена | — | [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2023_1686157090), [SEC](https://www.sec.gov/Archives/edgar/data/924805/000092480523000076/frhc-20230331.htm) |
| 2022-06 | Люкс Сервис KZ | 50 | 2,95 | точная цена | отчёт покупателя; приближённый курс 440, не сверен | [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2023_1686157090) |
| 2020-12 | Участки Карабау и Балкудук | — | 1,31 | точная цена | подписные бонусы государству за право недропользования, два участка; не цена компании; приближённый курс 420, не сверен | [Forbes Kazakhstan](https://forbes.kz/articles/dela_bogatyih_-_jurnal_may_2022_1654464619) |
| 2026 | ФК «Актобе» | 100 | 0,74 | точная цена | приближённый курс 490, не сверен | [Forbes Kazakhstan](https://forbes.kz/articles/75-bogateyshih-biznesmenov-kazahstana-2026-1b488a) |

Часть тенговых цен переведена по приближённому курсу, который не сверен. На доли это почти не влияет: главные суммы названы в долларах.

## 2. Приватизация по этапам
| Объект | Дата | Этап | Кто | Доля, % | $ млн | Примечание | Источники |
|---|---|---|---|---|---|---|---|
| Жезказганцветмет, «Казахмыс» | 1995-06 | доверительное или контрактное управление | Samsung | — | — | Проспект прямо говорит: договор управления не передавал собственность | [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) |
| Жезказганцветмет, «Казахмыс» | 1996-05 | первичная приватизация | Samsung | 40 | 49 | — | [Mining Technology](https://www.mining-technology.com/features/feature2095/), [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Жезказганцветмет, «Казахмыс» | 1997 | последующая продажа | Samsung: Балхаш, Жезкент, Восточный Казахстан | — | — | Дополнительные комбинаты вошли в компанию | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Жезказганцветмет, «Казахмыс» | 2000-06 | доверительное или контрактное управление | Вл. Ким | — | — | Управление госпакетом 35% | [Ratel.kz](https://ratel.kz/outlook/kak_privatizirovali_kazahstan_chast_2), [KAZ Minerals](https://www.kazminerals.com/about-us/who-we-are/group-history/) |
| Жезказганцветмет, «Казахмыс» | 2002 | продажа отдельного пакета | Вл. Ким и партнёры | 35 | 262 | Пресса; первичный документ не прочитан | [Ratel.kz](https://ratel.kz/outlook/kak_privatizirovali_kazahstan_chast_2) |
| Жезказганцветмет, «Казахмыс» | 2002–2005 | получение конечного контроля | Вл. Ким и партнёры | — | — | Как ушёл пакет Samsung, источники излагают по-разному | [Ratel.kz](https://ratel.kz/outlook/kak_privatizirovali_kazahstan_chast_2), [KAZ Minerals](https://www.kazminerals.com/about-us/who-we-are/group-history/) |
| Жезказганцветмет, «Казахмыс» | 2025-12-29 | получение конечного контроля | Артыкбаев | 99,9 | 1 200 | — | [Ulysmedia](https://ulysmedia.kz/news/81017-stala-izvestna-realnaia-tsena-kazakhmysa-skolko-artykbaev-zaplatil-kimu-i-ogaiu/) |
| Карагандинский меткомбинат | 1995 | доверительное или контрактное управление | Eisenberg Group | — | — | Договор не состоялся | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Карагандинский меткомбинат | 1995-11 | доверительное или контрактное управление | Ispat | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Карагандинский меткомбинат | 1995-11 | первичная приватизация | Ispat | — | 225 | Обещаны ещё $450 млн вложений. USGS относит покупку к более позднему опциону | [Mining Technology](https://www.mining-technology.com/features/feature2095/), [KDI School, диссертация](https://archives.kdischool.ac.kr/bitstream/11125/30037/1/Foreign%20direct%20investment%20in%20Kazakhstan.pdf) |
| Карагандинский меткомбинат | 2023 | получение конечного контроля | Лаврентьев | 100 | — | Через государственную компанию | [Exclusive.kz](https://exclusive.kz/peredel-sobstvennosti-2-0-menjajutsja-li-v-kazahstane-realnye-hozjaeva-aktivov/), [Forbes Kazakhstan](https://forbes.kz/articles/75-bogateyshih-biznesmenov-kazahstana-2025), [Forbes Kazakhstan](https://forbes.kz/articles/v_qarmet_pokazali_novyiy_logotip) |
| Соколовско-Сарбайский ГОК | 1995 | доверительное или контрактное управление | Ivedon International | — | — | Прежде было записано как продажа | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Соколовско-Сарбайский ГОК | 1997 | отмена или возврат государству | 39% отозваны у «Айведона» | 39 | — | — | [CentralMedia24](https://centralmedia24.kz/privatizacziya-90-h-kak-prodavali-kazahstan-i-chto-stalo-s-aktivami-spustya-30-let/) |
| Соколовско-Сарбайский ГОК | после 1997 | получение конечного контроля | группа Машкевича, Ибрагимова и Шодиева | — | — | — | [CentralMedia24](https://centralmedia24.kz/privatizacziya-90-h-kak-prodavali-kazahstan-i-chto-stalo-s-aktivami-spustya-30-let/) |
| Донской ГОК и ферросплавные заводы, «Казхром» | 1996 | первичная приватизация | Казхром; контрольный пакет у Japan Chrome Corp. | 90 | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Донской ГОК и ферросплавные заводы, «Казхром» | 1990-е | получение конечного контроля | группа Машкевича, Ибрагимова и Шодиева | — | — | Год перехода не назван | [CentralMedia24](https://centralmedia24.kz/privatizacziya-90-h-kak-prodavali-kazahstan-i-chto-stalo-s-aktivami-spustya-30-let/) |
| Павлодарский алюминиевый завод | 1994 | доверительное или контрактное управление | White Swan | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Павлодарский алюминиевый завод | 1996 | первичная приватизация | White Swan | — | — | Контрольный пакет «Алюминия Казахстана» | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf), [Ulysmedia](https://ulysmedia.kz/analitika/16317-rynok-naoborot-pochemu-privatizatsiia-ne-sdelala-kazakhstan-bogatym/) |
| Мангистаумунайгаз | 1997-04 | первичная приватизация | Central Asia Petroleum | 70 | — | USGS — 70%, МВФ — 60% | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf), [МВФ](https://www.elibrary.imf.org/view/journals/002/1998/084/article-A001-en.xml) |
| Мангистаумунайгаз | 1998 | получение конечного контроля | Сарсеновы среди владельцев | — | — | Доля не названа | [Forbes Kazakhstan](https://forbes.kz/ranking/object/53) |
| Мангистаумунайгаз | 2009-11 | отмена или возврат государству | КазМунайГаз и CNPC | 100 | — | Покупка государственной компанией, не изъятие | [Казинформ / zakon.kz](https://online.zakon.kz/Document/?doc_id=30371274) |
| Экибастузская ГРЭС-1 | 1996-06 | первичная приватизация | AES | — | — | 100 млн ₸ при оценке 23,8 млрд ₸ | [Ulysmedia](https://ulysmedia.kz/analitika/16317-rynok-naoborot-pochemu-privatizatsiia-ne-sdelala-kazakhstan-bogatym/) |
| Экибастузская ГРЭС-1 | до 2009 | получение конечного контроля | Kazakhmys | 100 | — | Год покупки у AES в прочитанном тексте не назван | [Wikipedia](https://en.wikipedia.org/wiki/Ekibastuz_GRES-1) |
| Экибастузская ГРЭС-1 | 2010-02-26 | продажа отдельного пакета | Самрук-Казына | 50 | 681 | — | [Wikipedia](https://en.wikipedia.org/wiki/Ekibastuz_GRES-1) |
| Экибастузская ГРЭС-1 | 2014 | отмена или возврат государству | Самрук-Казына | 50 | 1 250 | Договор 2013 года; сумма — по отчёту | [Kazakhmys PLC / HKEX](https://www.hkexnews.hk/listedco/listconews/sehk/2014/0401/ltn201404012057.pdf) |
| Павлодарский НПЗ | 1997 | доверительное или контрактное управление | CCL Oil | 87 | — | Концессия на пять лет | [КазТАГ](https://kaztag.kz/ru/interview/samolety-nazarbaeva-uran-delo-dzhakisheva-raskryty-skhemy-oligarkhov-klebanova-i-kana) |
| Павлодарский НПЗ | 2000 | отмена или возврат государству | государство | — | — | — | [КазТАГ](https://kaztag.kz/ru/interview/samolety-nazarbaeva-uran-delo-dzhakisheva-raskryty-skhemy-oligarkhov-klebanova-i-kana) |
| Павлодарские ТЭЦ-2 и ТЭЦ-3 | 1997 | первичная приватизация | CCL Oil Refinery, будущий ЦАТЭК | 100 | — | — | [КазТАГ](https://kaztag.kz/ru/interview/samolety-nazarbaeva-uran-delo-dzhakisheva-raskryty-skhemy-oligarkhov-klebanova-i-kana), [Википедия](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D0%B2%D0%BB%D0%BE%D0%B4%D0%B0%D1%80%D1%81%D0%BA%D0%B0%D1%8F_%D0%A2%D0%AD%D0%A6-3) |
| Целинный горно-химический комбинат | 1996 | доверительное или контрактное управление | World Wide Minerals | — | — | С опционом на 90% | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Целинный горно-химический комбинат | 1997 | отмена или возврат государству | государство | — | — | Договор отменён, спор в суде | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Шубарколь, угольный разрез | 1996 | доверительное или контрактное управление | Global Mineral Resources | — | — | Аренда | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Шубарколь, угольный разрез | 1998 | отмена или возврат государству | государство | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Казцинк | 1997-01 | первичная приватизация | Glencore и Asturiana de Zinc | 62,4 | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Южнефтегаз | 1996 | первичная приватизация | Hurricane Hydrocarbons | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf), [CentralMedia24](https://centralmedia24.kz/privatizacziya-90-h-kak-prodavali-kazahstan-i-chto-stalo-s-aktivami-spustya-30-let/) |
| Актобемунайгаз | 1997 | первичная приватизация | CNPC | — | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Разрез «Богатырь» | 1996 | первичная приватизация | Access Industries | — | — | Дата в источнике не указана | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Лисаковский ГОК | 1996 | первичная приватизация | «Есиль», казахстанская группа | 51 | — | В источнике опечатка в годе | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Атасуруда | 1997 | первичная приватизация | ELROVO | 80 | — | — | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Акбакайский ГОК | 1996-10-08 | первичная приватизация | решение о продаже госпакета; покупатель не назван | — | — | Отменено постановлением № 1429 от 09.10.1997 | [Әділет](https://adilet.zan.kz/rus/docs/P960001241_) |
| Кентауский трансформаторный завод | 1994 | первичная приватизация | коллектив и менеджмент | 62 | — | — | [Forbes Kazakhstan](https://forbes.kz/process/economy/transformatsiya_sumerek) |
| Кентауский трансформаторный завод | 1997-11 | получение конечного контроля | Кожабаев | — | — | — | [Forbes Kazakhstan](https://forbes.kz/process/economy/transformatsiya_sumerek), [Forbes Kazakhstan](https://forbes.kz/articles/pered_rassvetom) |
| БТА Банк | 1998-03 | первичная приватизация | «Астана-Холдинг» | 100 | 72 | — | [Ведомости](https://www.vedomosti.ru/newspaper/articles/2010/04/22/trebovali-perepisat-na-predstavitelej-semi-nazarbaeva-polovinu-turanalema), [KASE](https://kase.kz/ru/information/news/show/93695/) |
| БТА Банк | 2009 | отмена или возврат государству | Самрук-Казына | 75,1 | — | Вход государства в капитал | [prg.kz](https://prg.kz/document/?doc_id=30428177) |
| БТА Банк | 2014-07-04 | получение конечного контроля | Казкоммерцбанк и Ракишев | 93 | — | — | [Казкоммерцбанк / KASE](https://kase.kz/files/emitters/KKGB/kkgbp_2014_rus.pdf) |
| Halyk Bank | 2001-11 | продажа отдельного пакета | консорциум с «Мангистаумунайгазом» | 33,33 | 41 | — | [Reuters / KASE](https://kase.kz/ru/information/news/show/99545) |
| Halyk Bank | к 2004 | получение конечного контроля | группа Кулибаева | — | — | — | [KASE](https://kase.kz/files/emitters/HSBK/hsbkf7b4_2004.pdf) |

### От иностранных инвесторов к казахстанским владельцам
| Объект | Иностранец | Когда получил | Казахстанский контроль | Когда | Известно | Чего нет | Источники |
|---|---|---|---|---|---|---|---|
| Жезказганцветмет, «Казахмыс» | Samsung | 1995–1997 | Вл. Ким и партнёры | 2000–2002 | управление 35% с 2000 года и их покупка за $262 млн | условия выхода Samsung | [Ratel.kz](https://ratel.kz/outlook/kak_privatizirovali_kazahstan_chast_2), [Kazakhmys PLC / HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2011/0621/00847_1099895/e115.pdf) |
| ССГПО, Казхром, алюминий | Trans World Group и связанные компании | 1994–1997 | группа Машкевича, Ибрагимова и Шодиева | после 1997 | отзыв 39% ССГПО у «Айведона» | цена и документ перехода; с 2007 года доли раскрывались при размещении ENRC | [CentralMedia24](https://centralmedia24.kz/privatizacziya-90-h-kak-prodavali-kazahstan-i-chto-stalo-s-aktivami-spustya-30-let/), [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |
| Карагандинский меткомбинат | Ispat, ArcelorMittal | 1995 | Лаврентьев | 2023 | передача через государственную компанию с отсрочкой платежа | условия передачи от государственного фонда инвестору; почему выбран покупатель | [Exclusive.kz](https://exclusive.kz/peredel-sobstvennosti-2-0-menjajutsja-li-v-kazahstane-realnye-hozjaeva-aktivov/), [Forbes Kazakhstan](https://forbes.kz/articles/v_qarmet_pokazali_novyiy_logotip) |
| Экибастузская ГРЭС-1 | AES | 1996 | Kazakhmys, затем государство | до 2009, затем 2010–2014 | государство заплатило $681 млн за первую половину | цена покупки у AES | [Wikipedia](https://en.wikipedia.org/wiki/Ekibastuz_GRES-1), [Kazakhmys PLC / HKEX](https://www.hkexnews.hk/listedco/listconews/sehk/2014/0401/ltn201404012057.pdf) |
| Мангистаумунайгаз | Central Asia Petroleum | 1997 | КазМунайГаз вместе с CNPC | 2009 | сделка двух государственных компаний | цена; кто стоял за Central Asia Petroleum, документом не подтверждено | [Казинформ / zakon.kz](https://online.zakon.kz/Document/?doc_id=30371274), [Курсив](https://kz.kursiv.media/2009-04-23/chey-mmg-bolshe/) |
| Павлодарские ТЭЦ и НПЗ | CCL Oil | 1997 | Клебанов, С. Кан, Амирханов; НПЗ — государство | 2000 | местные участники работали в проекте с начала | кому принадлежала CCL Oil | [КазТАГ](https://kaztag.kz/ru/interview/samolety-nazarbaeva-uran-delo-dzhakisheva-raskryty-skhemy-oligarkhov-klebanova-i-kana), [Республика](https://respublika.kz.media/archives/26878) |
| Шубарколь | Global Mineral Resources | 1996 | государство, затем частные владельцы | 1998 и позже | договор отменён | кто получил разрез после 1998 года | [Геологическая служба США](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1997/9422097.pdf) |

- Управляющий потом стал покупателем у 3 объектов из 7, где было управление: Жезказганцветмет, «Казахмыс»; Карагандинский меткомбинат; Павлодарский алюминиевый завод. Управление могло давать преимущество при покупке, но по этим случаям это не доказать.
- У иностранных владельцев в прочитанных источниках остались: Казцинк, Актобемунайгаз, Южнефтегаз, Разрез «Богатырь». Нынешние доли не проверялись.
- Общего механизма не видно. Есть выкуп менеджерами, отзыв договора, покупка государством и передача через государственную компанию.
- Источники расходятся о доле «Мангистаумунайгаза»: 70% у USGS и 60% у МВФ.

Найдены и правительственные постановления: о продаже пакета Акбакайского ГОКа, о «Казахойле», о секторных программах. Поимённый перечень предприятий по индивидуальным проектам (№ 499 от 23.04.1996) найден, но не открылся.

## 3. Финансирование государственных программ
Новый слой — таблицы `programme_funding` и `programme_links`. В признак связи с властью он не входит: оплата программы не доказывает ни доступа, ни преференций. Пока в нём одна действующая программа и одно необязывающее намерение, оба у Freedom Holding. Искали только этот случай, поэтому слой не показывает, насколько такая практика распространена.

Разбор — в [CASE_FREEDOM_OPENAI.md](CASE_FREEDOM_OPENAI.md).

## 4. Действующая связь с властью
Прежний признак только накапливался. Новый различает три состояния: связь действует, связь закончилась, связи не нашли. Помощь, заказы и сделки с государством действуют три года.

Срок известен не всегда, поэтому расчётов два. В нижней оценке связь длится до последнего подтверждения, в верхней — до сих пор, если нет даты окончания.

| Расчёт | Учтён размер | Выходы: действует | прошла | не нашли | Отношение шансов: действует | прошла |
|---|---|---|---|---|---|---|
| нижняя оценка срока | нет | 5 из 66 | 14 из 239 | 48 из 344 | 0,51 (p = 0,181) | 0,38 (p = 0,009) |
| нижняя оценка срока | да | 5 из 66 | 14 из 239 | 48 из 344 | 1,25 (p = 0,598) | 0,73 (p = 0,394) |
| верхняя оценка срока | нет | 8 из 72 | 11 из 233 | 48 из 344 | 0,77 (p = 0,585) | 0,31 (p = 0,002) |
| верхняя оценка срока | да | 8 из 72 | 11 из 233 | 48 из 344 | 1,98 (p = 0,094) | 0,58 (p = 0,153) |
| нижняя, без помощи государства | нет | 5 из 53 | 14 из 231 | 48 из 365 | 0,69 (p = 0,478) | 0,43 (p = 0,022) |
| нижняя, без помощи государства | да | 5 из 53 | 14 из 231 | 48 из 365 | 1,46 (p = 0,365) | 0,83 (p = 0,622) |
| верхняя, без помощи государства | нет | 8 из 59 | 11 из 225 | 48 из 365 | 1,04 (p = 0,943) | 0,34 (p = 0,005) |
| верхняя, без помощи государства | да | 8 из 59 | 11 из 225 | 48 из 365 | 2,33 (p = 0,041) | 0,66 (p = 0,273) |
| нижняя, без помощи и заказов | нет | 5 из 43 | 14 из 223 | 48 из 383 | 0,92 (p = 0,875) | 0,47 (p = 0,043) |
| нижняя, без помощи и заказов | да | 5 из 43 | 14 из 223 | 48 из 383 | 1,83 (p = 0,157) | 0,86 (p = 0,689) |

- **Без помощи государства вывод тот же.** Программа 2017 года спасала проблемные банки, и она не объясняет результат.
- **Защитной выглядит прошлая связь, а не действующая.** После учёта размера и это различие ненадёжно. Возможные причины: накопленный размер, ранняя позиция, большая известность. Выбрать между ними данные не позволяют.
- **Действующая связь опирается на единицы случаев.** Три из пяти выходов — Каппарова, Каниев и Пак в 2021 году, то есть одна группа Lancaster. Значимое p в отдельном варианте поэтому ничего не доказывает: расчётов 20, они зависят друг от друга.

### Что было после потери связи
| Участник | Год | Что закончилось | Окончание подтверждено | Размер до | после | через 2 года | Выход за 3 года |
|---|---|---|---|---|---|---|---|
| Вл. Ким | 2015 | Вл. Ким — Kazakhmys PLC | да | 2,935 | 2,996 | 3,576 | нет |
| Новачук | 2015 | Новачук — Kazakhmys PLC | да | 1,386 | 0,606 | 1,04 | нет |
| Каниев | 2016 | связь через родню или партнёра | нет | 0,42 | 0,524 | 0,73 | нет |
| Пак | 2016 | связь через родню или партнёра | нет | 0,405 | 0,516 | 0,73 | нет |
| Вяч. Ким | 2020 | Вяч. Ким — Allur; Вяч. Ким — Magnum | да | 1,528 | 2,09 | 3,628 | нет |
| Д. Кулибаева | 2020 | связь через родню или партнёра | нет | 3,539 | 3,603 | 3,826 | нет |
| Т. Кулибаев | 2020 | связь через родню или партнёра | нет | 3,539 | 3,603 | 3,826 | нет |
| Есенов | 2021 | Есенов — А. Есім; Есенов — АТФ Банк | да | 1,283 | 1,639 | 1,609 | нет |
| Н. Алиев | 2021 | связь через родню или партнёра | нет | 1,225 | 0,891 | 1,052 | нет |

Найдено 9 потерь, у 4 конец своей связи подтверждён. За следующие три года не выпал никто. Это не доказывает, что потеря безвредна: выпавшие сразу сюда не попадают, а случаев слишком мало. Часть «потерь» — обычная продажа компании или реорганизация, а не утрата доступа.

### Три даты одной связи
В `link_dates` записаны отдельно начало, окончание и первая публикация. Окончание известно у 187 из 315 связей. У связей с известным началом медианная задержка до первой прочитанной публикации — 11 лет, у четверти — 21 и больше. Поэтому момент, когда связь нашли, нельзя принимать за момент, когда она возникла.

## 5. Контроль качества
### HTML, отчёты и JSON
Число 21 из 36 было верным для старого определения: группы собраны вручную по сведениям 2026 года, сравниваются первые 50 групп, составленных из 75 строк. Новое определение берёт связи, доказанные к 2013 году, и первые 50 строк. Теперь страница, краткий отчёт и таблица используют его. Тест сверяет данные внутри страницы с JSON.

| Год | Групп осталось | Доля | Капитал |
|---|---|---|---|
| 2013 | 38 из 38 | 100% | 100% |
| 2014 | 34 из 38 | 89% | 95% |
| 2015 | 33 из 38 | 87% | 93% |
| 2016 | 32 из 38 | 84% | 91% |
| 2017 | 30 из 38 | 79% | 88% |
| 2018 | 28 из 38 | 74% | 88% |
| 2019 | 27 из 38 | 71% | 88% |
| 2020 | 25 из 38 | 66% | 84% |
| 2021 | 22 из 38 | 58% | 71% |
| 2022 | 21 из 38 | 55% | 74% |
| 2023 | 23 из 38 | 61% | 78% |
| 2024 | 21 из 38 | 55% | 75% |
| 2025 | 20 из 38 | 53% | 72% |
| 2026 | 19 из 38 | 50% | 73% |

### Однофамильцы
Проверено 32 групп однофамильцев. Смешения биографий в данных не найдено. Три пары оставлены раздельными, потому что тождество не доказано: Сагдиева, Тугельбаев, Мухамбетов.

| Фамилия | Кто | Решение | Основание |
|---|---|---|---|
| Исабаев | Бауыржан Исабаев, совладелец BI Group; Бейбит Исабаев, аким области Жетысу | разные люди; родство не установлено | имена различаются |
| Омаров | Асхат Омаров, совладелец BI Group; Сапархан Омаров, министр; С. Омаров, продавец доли SapaInvestment | разные люди; родство не установлено | имена различаются |
| Нуржанов | Даулет Нуржанов из рейтинга; Булат Нуржанов, чиновник | разные люди | имена различаются |
| Абулгазин | Данияр Абулгазин, чиновник до 2012 года и участник рейтинга | один человек; в рейтинге он записан вместе с семьёй | биография |
| Карибжанов | Айдан Карибжанов: КазМунайГаз, Казкоммерц Секьюритиз, Visor | один человек | биография |
| Смагулов | Нурлан Смагулов: советник премьер-министра и основатель Astana Motors | один человек | сайт его компании; независимого подтверждения нет |
| Мынбаев | Алмас Мынбаев из рейтинга; Сауат Мынбаев, министр | разные люди | имена в источниках различаются |
| Ахметов | Талгат Ахметов из рейтинга; Даниал Ахметов, премьер-министр и аким; Серик Ахметов, премьер-министр | разные люди | имена различаются |
| Балгимбаев | Толеген Балгимбаев из рейтинга; Нурлан Балгимбаев, премьер-министр | разные люди; родство не установлено | имена различаются |
| Кожамжаров | Дулат Кожамжаров из рейтинга; Кайрат Кожамжаров, чиновник | разные люди; родство не установлено | имена различаются |
| Назарбаев | Нурбол Назарбаев из рейтинга; Нурсултан, Болат и Дарига Назарбаевы | Нурбол отдельно; родство не установлено | источника о родстве нет |
| Оспанов | Бауржан Оспанов, в списках до 2024 года; Ерлан Оспанов, в списке 2026 года | разные люди | имена различаются |
| Сулейменов | Ерлан Сулейменов из рейтинга; двое чиновников с инициалом Т. | разные люди | имена различаются |
| Сарсенов | Рашит Сарсенов и семья; Марат Сарсенов; Софья Сарсенова | Софья — сестра Рашита; Марат отдельно, родство не установлено | Forbes называет Софью сестрой |
| Ким | Вячеслав, Владимир, Владислав, Эдуард, Игорь Ким | пять разных людей; родство не установлено | имена различаются |
| Кан | Сергей Кан; Константин Кан, продавец доли в институте; Жанна Кан | разные люди; родство Сергея и Константина источник не называет | имена различаются |
| Цхай | Юрий Цхай, сенатор; Яков Цхай | разные люди | имена и должности различаются |
| Школьник | Игорь Школьник из рейтинга; Владимир Школьник, министр и глава «Казатомпрома» | разные люди; источник о родстве не найден | имена различаются |
| Султанов | Нурбол Султан из рейтинга; Бахыт Султанов, министр финансов | разные люди | имена различаются |
| Сагдиева | Раушан Сагдиева из рейтинга 2024 года; Сагдиева из руководства Народного банка | вероятно, один человек; не объединены | документа с полным именем нет |
| Тугельбаев | Сагат Тугельбаев, аким 1992–1994 годов; Сагат Тугельбаев из рейтинга 2024 года | совпадают имя и фамилия; не объединены | источник тождество не подтверждает |
| Мухамбетов | Архимед Мухамбетов, аким; Мухамбетов, сотрудник банков | не объединены | полное имя второго не прочитано |
| Байтасов | Аскар Байтасов; Арманжан Байтасов | разные люди; родство не установлено | имена и бизнесы различаются |
| Досаев | Ерболат Досаев, министр и участник списка 2013 года; Досаева | Ерболат — один человек в обеих ролях | биография на Kapital.kz |
| Татишев | Ержан Татишев; Еркин Татишев | братья, разные люди | прежний реестр родства |
| Утемуратов | Булат; Алидар; Ануар Утемуратовы | отец и сыновья, разные люди | в сделке Burger King второй продавец — Ануар, а не Алидар |
| Есимов | Ахметжан Есимов, аким; Айжан Есім | отец и дочь, разные люди | прежний реестр родства |
| Клебанов | Александр Клебанов; Яков Клебанов | отец и сын | Forbes |
| Каппаров | Нурлан Каппаров; Гаухар Каппарова | супруги; в рядах по годам строка семьи продолжает строку Нурлана | Forbes |
| Кулибаев | Тимур Кулибаев; Динара Кулибаева; Аскар Кулибаев, чиновник | разные люди | имена различаются |
| Махмудов | Фаррух и Сухраб Махмудовы | разные люди, родня | Forbes |
| Сатыбалды | Кайрат Сатыбалды; Дархан Сатыбалды, чиновник | разные люди; родство не установлено | имена различаются |

### Сверка с оригиналами
По оригинальным документам, во фрагментах, сверены: продажа 26% ENRC за $1 194 млн (годовой отчёт Kazakhmys), цена 91,8% АТФ Банка (сообщения UniCredit, в пересказе инструмента), цена 46,5% БТА Банка (годовой отчёт Казкоммерцбанка), договор управления Samsung (проспект Kazakhmys), необязывающий характер договорённости об ИИ-хабе (отчёт Freedom для SEC). Целиком документы не прочитаны.

### Покрытие
| Таблица | Что известно | Записей | По числу | По капиталу |
|---|---|---|---|---|
| сделки | точная цена | 27 из 96 | 28% | 46% |
| сделки | точная цена, нижняя граница или оценка | 36 из 96 | 38% | 57% |
| сделки | размер доли | 76 из 96 | 79% | 79% |
| сделки | переход контроля | 84 из 96 | 88% | 93% |
| сделки | прежний владелец назван | 71 из 96 | 74% | 79% |
| сделки | новый владелец назван | 77 из 96 | 80% | 87% |
| сделки | источник денег | 10 из 96 | 10% | 19% |
| сделки | форма сделки описана источником | 23 из 96 | 24% | 22% |
| сделки | первичный документ или отчётность | 15 из 96 | 16% | 24% |
| происхождение, по наибольшей оценке | первые деньги | 16 из 127 | 13% | 42% |
| происхождение, список 2026 года | первые деньги | 15 из 75 | 20% | 53% |
| происхождение, по наибольшей оценке | первое дело | 38 из 127 | 30% | 32% |
| происхождение, список 2026 года | первое дело | 29 из 75 | 39% | 38% |
| происхождение, по наибольшей оценке | год начала | 24 из 127 | 19% | 11% |
| происхождение, список 2026 года | год начала | 17 из 75 | 23% | 11% |
| происхождение, по наибольшей оценке | первый крупный актив | 30 из 127 | 24% | 64% |
| происхождение, список 2026 года | первый крупный актив | 30 из 75 | 40% | 82% |
| происхождение, по наибольшей оценке | хоть что-то о начале | 86 из 127 | 68% | 90% |
| происхождение, список 2026 года | хоть что-то о начале | 64 из 75 | 85% | 97% |
| происхождение, по наибольшей оценке | первичный документ | 0 из 127 | 0% | 0% |
| происхождение, список 2026 года | первичный документ | 0 из 75 | 0% | 0% |
| выбывшие | причина выхода названа | 3 из 51 | 6% | 30% |
| связи: должности | дата начала | 89 из 91 | 98% | 98% |
| связи: должности | дата окончания | 84 из 91 | 92% | 98% |
| связи: должности | год первой публикации | 69 из 91 | 76% | 36% |
| связи: владение | дата начала | 59 из 149 | 40% | 46% |
| связи: владение | дата окончания | 48 из 149 | 32% | 27% |
| связи: владение | год первой публикации | 144 из 149 | 97% | 96% |
| связи: управление | дата начала | 25 из 40 | 62% | 94% |
| связи: управление | дата окончания | 26 из 40 | 65% | 74% |
| связи: управление | год первой публикации | 34 из 40 | 85% | 95% |

Вес по капиталу — наибольшая оценка участников, для списка 2026 года — оценка 2026 года. Для сделок это размер сторон, а не цена. По капиталу покрытие почти всегда выше: о крупных известно больше.

## 6. Чего не удалось прочитать
| Источник | Зачем нужен |
|---|---|
| Обзор МВФ 98/84, таблица 18 | число и выручка приватизации 1994–1997 годов; сайт не отдал документ |
| Постановление № 499 от 23.04.1996 | поимённый перечень предприятий по индивидуальным проектам; на «Әділет» страница есть, но без JavaScript текст не отдаётся; перенесено в v8 |
| Проспект ENRC 2007 года | когда и у кого основатели получили ССГПО, Казхром и алюминий |
| Отчёт Freedom за 30.09.2026 целиком | прежняя доля в Bilim Group, продавцы и порядок оплаты; прочитано около 80% текста через инструмент |
| Тексты меморандума от 06.11.2025 и основного договора | сумма, срок, прекращение |
| Обзор МВФ 00/29, глава о приватизации | страница не открылась, перенесено в v8 |
| Годовой отчёт Казкоммерцбанка за 2014 год целиком | цена доли Ракишева в БТА Банке |
