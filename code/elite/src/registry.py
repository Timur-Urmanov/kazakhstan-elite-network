"""Реестр узлов, рёбер и источников. Единственное место, где вводятся факты."""
CUTOFF = "2026-12-17"
# --- источники: id -> (название, издатель, дата, тип, url, страница)
# тип: primary первичный документ | secondary вторичный | testimony свидетельство участника | unverified
SRC = {
"F26":("75 богатейших бизнесменов Казахстана — 2026","Forbes Kazakhstan","2026-05-08","secondary","https://forbes.kz/articles/75-bogateyshih-biznesmenov-kazahstana-2026-1b488a",""),
"FW":("Первый рейтинг богатейших женщин Казахстана","Forbes Kazakhstan","2026-04-09","secondary","https://forbes.kz/articles/pervyy-reyting-bogateyshih-zhenshin-kazahstana-semeynye-ipartnerskie-aktivy",""),
"F13":("50 самых богатых людей Казахстана","Forbes Kazakhstan","2013-04-29","secondary","https://forbes.kz/articles/50_samyih_bogatyih_lyudey_kazahstana",""),
"F15":("50 богатейших бизнесменов Казахстана — 2015","Forbes Kazakhstan","2015","secondary","https://forbes.kz/articles/v_rabote_50_bogateyshih_biznesmenov_kazahstana",""),
"F20":("50 богатейших бизнесменов Казахстана","Forbes Kazakhstan","2020-11-13","secondary","https://forbes.kz/articles/50_bogateyshih_biznesmenov_kazahstana_1525434752",""),
"F21":("50 богатейших бизнесменов Казахстана — 2021","Forbes Kazakhstan","2021","secondary","https://forbes.kz/articles/50_bogateyshih_biznesmenov_kazahstana_-_2021",""),
"FFAM":("Чем занимаются дети и другие члены семей бизнесменов","Forbes Kazakhstan","2026","secondary","https://forbes.kz/articles/chem-zanimayutsya-deti-idrugie-chleny-semey-biznesmenov-izspiska-forbes-kazakhstan",""),
"FVK":("Чем занимается самый богатый бизнесмен Казахстана","Forbes Kazakhstan","2025-01-27","secondary","https://forbes.kz/articles/chem-zanimaetsya-samyy-bogatyy-biznesmen-kazahstana",""),
"FDK":("Профиль: Динара Кулибаева","Forbes Kazakhstan","2026","secondary","https://forbes.kz/ranking/object/55",""),
"FDN":("Профиль: Дарига Назарбаева","Forbes Kazakhstan","2026","secondary","https://forbes.kz/ranking/object/111",""),
"FSAR":("Профиль: семья Сарсеновых","Forbes Kazakhstan","2026","secondary","https://forbes.kz/ranking/object/53",""),
"FIBR":("Профиль: семья Ибрагимовых","Forbes Kazakhstan","2026","secondary","https://forbes.kz/ranking/object/1066",""),
"FLAV":("Профиль: Андрей Лаврентьев","Forbes Kazakhstan","2026","secondary","https://forbes.kz/ranking/object/639",""),
"FALL":("Профиль: АО «Группа компаний Аллюр»","Forbes Kazakhstan","2019","secondary","https://forbes.kz/ranking/object/907",""),
"FNUR":("Профиль: Айгуль Нуриева","Forbes Kazakhstan","2016","secondary","https://forbes.kz/ranking/object/63",""),
"FRAK":("Профиль: Кенес Ракишев","Forbes Kazakhstan","2026","secondary","https://forbes.kz/ranking/object/56",""),
"FNOV":("Профиль: Олег Новачук","Forbes Kazakhstan","2026","secondary","https://forbes.kz/ranking/object/70",""),
"FSUB":("Профиль: Нуржан Субханбердин","Forbes Kazakhstan","2015","secondary","https://forbes.kz/ranking/object/48",""),
"FDOS":("Профиль: Ерболат Досаев","Forbes Kazakhstan","2021","secondary","https://forbes.kz/ranking/object/68",""),
"FRAH":("Профиль: Айдын Рахимбаев","Forbes Kazakhstan","2026","secondary","https://forbes.kz/ranking/object/62",""),
"FABD":("Профиль: Мурат Абдрахманов","Forbes Kazakhstan","2022","secondary","https://forbes.kz/ranking/object/88",""),
"FESI":("От «Казфосфата» до фитнеса и хлеба: бизнес-империя Айжан Есiм","Forbes Kazakhstan","","secondary","https://forbes.kz/articles/ot-kazfosfata-do-fitnesa-i-hleba-biznes-imperiya-ayzhan-esim-d6fe6d",""),
"FKKB":("Что означают последние события в Казкоммерцбанке","Forbes Kazakhstan","2015-05","secondary","https://forbes.kz/process/appointments/chto_oznachayut_poslednie_sobyitiya_v_kazkommertsbanke",""),
"FBNK":("Ренкинг банков Казахстана 2015","Forbes Kazakhstan","2015","secondary","https://forbes.kz/articles/renking_bankov_kazahstana_2015_2016",""),
"FHLK":("Почему Тимур Кулибаев возглавил рейтинг влиятельных","Forbes Kazakhstan","2017","secondary","https://forbes.kz/articles/razvitie_pospirali_1511438902",""),
"FRBK":("Почему состояние Кулибаевых выросло на $2,2 млрд","Forbes Kazakhstan","2018","secondary","https://forbes.kz/articles/lideryi_rosta_kulibaevyi_1526820904",""),
"FATF":("Bloomberg Markets: прорыв Булата Утемуратова","Bloomberg / Forbes Kazakhstan","2013","testimony","https://forbes.kz/articles/bulat_utemuratov_dal_intervyu_jurnalu_bloomberg",""),
"FSCH":("Высшая школа","Forbes Kazakhstan","2016","secondary","https://forbes.kz/process/education/vyisshaya_shkola",""),
"FBI":("Как три друга создавали крупнейший строительный холдинг","Forbes Kazakhstan","2017-06","testimony","https://forbes.kz/articles/ironman_iztselinograda_1498384548",""),
"FBI2":("Как Айдын Рахимбаев заработал на недвижимости","Forbes Kazakhstan","","secondary","https://forbes.kz/articles/kak-aydyn-rahimbaev-zarabotal-na-nedvizhimosti-44575b",""),
"FHEL":("Повелитель бензина","Forbes Kazakhstan","2011-11","secondary","https://forbes.kz/process/probing/povelitel_benzina",""),
"FALS":("Изменения в совете директоров AllurGroup","Казинформ / Forbes Kazakhstan","2016-06-09","secondary","https://forbes.kz/news/newsid_113500",""),
"KH04":("Инвестиционный меморандум АО «Народный Банк Казахстана»","KASE","2004-04","primary","https://kase.kz/files/emitters/HSBK/hsbkf7b4_2004.pdf","с. 11–21"),
"KH01":("Смена руководства Народного банка после продажи 33,33%","Reuters / KASE","2002-01-08","secondary","https://kase.kz/ru/information/news/show/99545",""),
"KKT":("ОАО «Казахтелеком»: капитал, акции и акционеры","KASE","2001","primary","https://kase.kz/ru/information/news/show/94455/",""),
"KNB":("Информационно-финансовый отчёт АО «Нурбанк»","KASE","2011-06-28","primary","https://kase.kz/files/emitters/NRBN/nrbnr2_asn_280611.pdf",""),
"KKZ06":("Проспект Kazakhmys PLC","KASE","2005/2006","primary","https://kase.kz/files/emitters/GB_KZMS/kzmsf9_2006e.pdf",""),
"KKZ13":("Циркуляр Kazakhmys PLC","KASE","2013-08","primary","https://kase.kz/files/emitters/GB_KZMS/gb_kzmsf9_070813.pdf",""),
"HK11":("Документ о листинге Kazakhmys PLC","HKEX","2011-06-21","primary","https://www.hkexnews.hk/listedco/listconews/sehk/2011/0621/ltn20110621013.pdf","раздел об акционерах"),
"KIPO":("Kazakhmys earned from IPO over $1 bn","KASE","2005-10","secondary","https://kase.kz/en/news/show/181310/",""),
"KPAV":("Инвестиционный меморандум АО «Павлодарэнерго»","KASE","2007","primary","https://kase.kz/files/emitters/PDEN/pdenf7_b1_2007.pdf",""),
"CAP18":("В АО «ЦАТЭК» обновлён состав акционеров","ЦАТЭК","2018-08","primary","https://capec.kz/ru/press-center/press-relizy/v-ao-catek-obnovlen-sostav-akcionerov1.html",""),
"KSPI19":("Kaspi.kz Registration Document","Kaspi.kz","2019-09-16","primary","https://lexismarkettracker.lexisnexis.com/documents/0033/33284/159656/MT_JCS%20Kaspi.Kz_registration%20document_16%20September%202019.pdf","раздел об акционерах"),
"KSPI18":("Выписка из реестра Kaspi.kz на 01.10.2018","KASE","2018-10-15","primary","https://kase.kz/en/information/news/show/1384573/",""),
"KZMH":("Group history; Vladimir Kim","KAZ Minerals","","primary","https://www.kazminerals.com/about-us/who-we-are/group-history/",""),
"KAPKZ":("Kazakhmys Copper покидает KASE","Kapital.kz","2026-08","secondary","https://kapital.kz/finance/151583/kazakhmys-copper-pokidaet-kase.html",""),
"KAPKC":("По какой цене продана Корпорация Казахмыс","Kapital.kz","2026-09","secondary","https://kapital.kz/business/153099/po-kakoj-cene-prodana-korporaciya-kazahmys.html",""),
"KAPERG":("Шахмурат Муталип приобрёл 39,3% в ERG","Kapital.kz","2026-05","secondary","https://kapital.kz/business/148439/shahmurat-mutalip-priobrel-393percent-v-erg.html",""),
"KAPSK":("Подробности сделки по вхождению «Самрук-Қазыны» в ERG","Kapital.kz","2026-09","secondary","https://kapital.kz/finance/153062/raskryty-podrobnosti-sdelki-po-vhozhdeniyu-camruk-kazyny-v-akcionery-erg.html",""),
"KAPAL":("Изменён состав совета директоров AllurGroup","Kapital.kz","2016-06-08","secondary","https://kapital.kz/business/50967/izmenen-sostav-soveta-direktorov-kompanii-allurgroup.html",""),
"KAPAC":("Вячеслав Ким завершил приобретение Alatau City Bank","Kapital.kz","2025-07","secondary","https://kapital.kz/finance/138720/vyacheslav-kim-zavershil-priobretenie-alatau-city-bank.html",""),
"KAPUT":("Досье: Булат Утемуратов","Kapital.kz","","secondary","https://kapital.kz/dossier/utemuratov-bulat",""),
"KAPDN":("Досье: Дарига Назарбаева","Kapital.kz","","secondary","https://kapital.kz/dossier/nazarbaeva-dariga",""),
"KAPDO":("Досье: Ерболат Досаев","Kapital.kz","","secondary","https://kapital.kz/dossier/dosaev-erbolat",""),
"KURLG":("Lancaster Group: совладельцы и отчётность","Курсив","2026-07-13","secondary","https://kz.kursiv.media/2026-07-13/zhnb-lancaster-group-gruppy-predprinimatelei-poluchila-61-mlrd-tenge-pribyli/",""),
"KURTO":("Tin One Mining: бенефициары","Курсив","2024-06-26","secondary","https://kz.kursiv.media/2024-06-26/zhzh-tinonemining/",""),
"KURKT":("Доля Артыкбаева в «Казахтелекоме»","Курсив","2025-08-08","secondary","https://kz.kursiv.media/2025-08-08/zhnb-kompaniya-kazahstanskogo-millionera-uvelichila-svoyu-dolyu-v-kazahtelekome/",""),
"NBKT":("Выкуп пакета «Казахтелекома» у Артыкбаева","repost.news","2026-09","secondary","https://repost.news/news/132431-polnaja_monopolizatcija_svjazi_kak_gosudarstvo_vykupilo_dolju_nurlana_artykbaeva_i_okonchateljno_podmjalo_pod_sebja_kazahtelekom",""),
"CNSAT":("Родственник Назарбаева купил часть оператора","CNews","2016-12-02","secondary","https://www.cnews.ru/news/top/2016-12-02_rodstvennik_nazarbaeva_kupil_chast_glavnogo_operatora",""),
"AZSAT":("Власти водворили в ИВС Кайрата Сатыбалды","Азаттык","2022-03","secondary","https://rus.azattyk.org/a/31751602.html",""),
"FERSAT":("Возврат активов Сатыбалды государству","Фергана","2022","secondary","https://fergana.agency/news/132404/",""),
"BES":("Старшие дочери Назарбаева в первой тройке","BES.media","2026-04-10","secondary","https://bes.media/news/forbes-women-kazakhstan-opublikoval-spisok-bogateyshih-zhenshin-strani/",""),
"BESLG":("Руководство «Жалтырбулака» и доля супруги Досаева","BES.media","2025-05","secondary","https://bes.media/news/smenilos-rukovodstvo-v-kompanii-zhaltirbulak-s-doley-suprugi-erbolata-dosaeva/",""),
"BESAST":("В одной из компаний Турлова изменилось руководство","BES.media","2026-09","secondary","https://bes.media/news/v-kompanii-turlova-smenilos-rukovodstvo/",""),
"FAST":("Freedom Telecom передал спутникового оператора","Forbes Kazakhstan","2025-12","secondary","https://forbes.kz/articles/freedom-telecom-peredal-sputnikovogo-operatora-v-druguyu-kompaniyu-006d1d",""),
"OBO":("Булат Утемуратов: биография","Обозреватель","","secondary","https://www.obozrevatel.com/person/bulat-utemuratov.htm",""),
"CZC":("Бизнес-империя семьи Цхай","czhr.kz","2023-12","secondary","https://www.czhr.kz/post/%D0%B1%D0%B8%D0%B7%D0%BD%D0%B5%D1%81-%D0%B8%D0%BC%D0%BF%D0%B5%D1%80%D0%B8%D1%8F-%D1%81%D0%B5%D0%BC%D1%8C%D0%B8-%D1%86%D1%85%D0%B0%D0%B9",""),
"CZL":("Бизнес-империя «Ланкастеров»","czhr.info","2025","secondary","https://www.czhr.info/post/%D0%B1%D0%B8%D0%B7%D0%BD%D0%B5%D1%81-%D0%B8%D0%BC%D0%BF%D0%B5%D1%80%D0%B8%D1%8F-%D0%BB%D0%B0%D0%BD%D0%BA%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%BE%D0%B2",""),
"WSAR":("Сарсенов, Рашид Темирбулатович","Википедия","","secondary","https://ru.wikipedia.org/wiki/%D0%A1%D0%B0%D1%80%D1%81%D0%B5%D0%BD%D0%BE%D0%B2,_%D0%A0%D0%B0%D1%88%D0%B8%D0%B4_%D0%A2%D0%B5%D0%BC%D0%B8%D1%80%D0%B1%D1%83%D0%BB%D0%B0%D1%82%D0%BE%D0%B2%D0%B8%D1%87",""),
"VSAR":("Бизнес-империя семьи Сарсеновых","vanya-sport.kz","2023-12","secondary","https://www.vanya-sport.kz/post/%D0%B1%D0%B8%D0%B7%D0%BD%D0%B5%D1%81-%D0%B8%D0%BC%D0%BF%D0%B5%D1%80%D0%B8%D1%8F-%D1%81%D0%B5%D0%BC%D1%8C%D0%B8-%D1%81%D0%B0%D1%80%D1%81%D0%B5%D0%BD%D0%BE%D0%B2%D1%8B%D1%85",""),
"DNUR":("Нурбанк","dic.academic.ru","","secondary","https://dic.academic.ru/dic.nsf/ruwiki/1322222",""),
"OILR":("Казахстанская нефть за годы независимости","Нефть России","","secondary","http://www.oilru.com/news/424919",""),
"VED10":("Интервью Мухтара Аблязова","Ведомости","2010-04-22","testimony","https://www.vedomosti.ru/newspaper/articles/2010/04/22/trebovali-perepisat-na-predstavitelej-semi-nazarbaeva-polovinu-turanalema",""),
"TIM18":("Кто крышевал Аблязова и Токмади","Время","2018-03-14","secondary","https://time.kz/articles/risk/2018/03/14/kto-krisheval-abljazova-i-tokmadi",""),
"BNEWS":("Дело Токмади: точка или продолжение следует","BNews.kz","2018-03","secondary","https://bnews.kz/ru/analysis/reviews/delo_tokmadi_tochka_ili_prodolzhenie_sleduet",""),
"WTAT":("Татишев, Ержан Нурельдаемович","Википедия","","secondary","https://ru.wikipedia.org/wiki/%D0%A2%D0%B0%D1%82%D0%B8%D1%88%D0%B5%D0%B2,_%D0%95%D1%80%D0%B6%D0%B0%D0%BD_%D0%9D%D1%83%D1%80%D0%B5%D0%BB%D1%8C%D0%B4%D0%B0%D0%B5%D0%BC%D0%BE%D0%B2%D0%B8%D1%87",""),
"INTAT":("Брат Ержана Татишева обратился к Токаеву","inbusiness.kz","2025-10","testimony","https://inbusiness.kz/ru/last/brat-ubitogo-bankira-erzhana-tatisheva-obratilsya-k-tokaevu",""),
"KNUSM":("Смагулов Нурлан Эркебуланович","КазНУ","2024-04","secondary","https://farabi.university/news/87214",""),
"ASTGR":("Management: Nurlan Smagulov","Astana Group","","testimony","https://astana.group/en/about/rukovodstvo/9/",""),
"AIRM":("Карим Масимов: биография и уголовное дело","Airpress","2026-10","secondary","https://airpress.kz/politics/karim-masimov-biografiya-ugolovnoe-delo/",""),
"AIRK":("Казкоммерцбанк: кому принадлежал","Airpress","2026-11","secondary","https://airpress.kz/economics/kazkommercbank/",""),
"OCC":("Тайные миллиардеры Казахстана","OCCRP","2017-11","secondary","https://www.occrp.org/ru/paradisepapers/kazakhstans-secret-billionaires",""),
"CZM":("Бизнес-империя Мынбаевых","czhr.kz","2025-03","secondary","https://www.czhr.kz/post/%D0%B1%D0%B8%D0%B7%D0%BD%D0%B5%D1%81-%D0%B8%D0%BC%D0%BF%D0%B5%D1%80%D0%B8%D1%8F-%D0%BC%D1%8B%D0%BD%D0%B1%D0%B0%D0%B5%D0%B2%D1%8B%D1%85",""),
"WENRC":("Eurasian Natural Resources Corporation","Wikipedia","","secondary","https://en.wikipedia.org/wiki/Eurasian_Natural_Resources_Corporation",""),
"WKAZ":("KAZ Minerals","Wikipedia","","secondary","https://en.wikipedia.org/wiki/KAZ_Minerals",""),
"EXKZ":("Люди гибнут за металл","Exclusive.kz","2010-05","secondary","https://exclusive.kz/expertiza/antresoli/10244/",""),
"VLDO":("Ерболат Досаев: технократ родом из бизнеса","Власть","2022-02","secondary","https://vlast.kz/politika/48449-erbolat-dosaev-tehnokrat-rodom-iz-biznesa.html",""),
"INDO":("Кто такой Ерболат Досаев","informburo.kz","","secondary","https://informburo.kz/stati/kto-takoi-erbolat-dosaev",""),
"LANS":("Открытие кампуса РФМШ","Lancaster Group","2025","primary","https://lancasterholding.com/en/news/otkrytie-kampusa-rfmsh-posetili-uchrediteli-lancaster-group",""),
"RATK":("Умер Нурлан Каппаров: трудовой стаж","ratel.kz","2015-03","secondary","https://ratel.kz/raw/umer_nurlan_kapparov",""),
"INABU":("Данияр Абулгазин: трудовой стаж","Казинформ","","secondary","https://www.inform.kz/person/daniiar-rustemovich-abulgazin-1753363763",""),
"PRABU":("Абулгазин Данияр: персональная справка","prg.kz","","secondary","https://prg.kz/document/?doc_id=30098700",""),
"IBABU":("Досье: Данияр Абулгазин","inbusiness.kz","","secondary","https://inbusiness.kz/ru/appointment/dose-abulgazin-daniyar-rustemovich",""),
"WKUL":("Кулибаев, Тимур Аскарович","Википедия","","secondary","https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D0%BB%D0%B8%D0%B1%D0%B0%D0%B5%D0%B2,_%D0%A2%D0%B8%D0%BC%D1%83%D1%80_%D0%90%D1%81%D0%BA%D0%B0%D1%80%D0%BE%D0%B2%D0%B8%D1%87",""),
"OLKUL":("Кулибаев Тимур Аскарович","НОК Казахстана","","primary","https://olympic.kz/ru/page/44-kulibaev-timur-askarovich",""),
"TNKAR":("Карибжанов Айдан","Tengrinews","","secondary","https://tengrinews.kz/tag/%D0%BA%D0%B0%D1%80%D0%B8%D0%B1%D0%B6%D0%B0%D0%BD%D0%BE%D0%B2-%D0%B0%D0%B9%D0%B4%D0%B0%D0%BD/",""),
"DBVK":("Как Вячеслав Ким стал богатейшим","Digital Business","2026-09-05","secondary","https://digitalbusiness.kz/2026-09-05/kak-vyacheslav-kim-stal-bogateyshim-biznesmenom-kazahstana/amp/",""),
"DBABD":("Как Мурат Абдрахманов заработал на стартапах","Digital Business","2025-10-12","secondary","https://digitalbusiness.kz/2025-10-12/kak-murat-abdrahmanov-zarabotal-millioni-dollarov-na-startapah/",""),
"PODAB":("Физматчане №10: Мурат Абдрахманов","подкаст","2022-06-03","testimony","https://index.podcasting.center/10-mwrat-abdrahmanov-pro-svyaz-obrazovaniya-i-biznesa-vazhnost-obwcheniya-i-trendy-v-biznese",""),
"APG":("РФМШ с рождения — лучшая","Акмолинская правда","2014-06-02","secondary","https://apgazeta.kz/2014/06/02/rfmsh-s-rozhdeniya-luchshaya/",""),
"BIL":("РФМШ — 50 лет","BilimdiNews","2022-10","secondary","https://bilimdinews.kz/?p=218082",""),
"BBK":("Как зародилась идея","Фонд Берика и Баян Каниевых","2026","testimony","https://www.bbkfoundation.kz/novosti",""),
"PERVK":("Вячеслав Ким: биография","persono.kz","2026-10","secondary","https://persono.kz/biography/vyacheslav-kim-biografiya/",""),
"SPT":("Цхай Юрий Андреевич","Спорт-страна","2024","secondary","http://sport-strana.ru/chaj-jurij-andreevich/",""),
"TENS":("Айдан Сулейменова отказалась от гражданства РФ","Tengrinews","2024-07-12","secondary","https://tengrinews.kz/kazakhstan_news/bogateyshaya-jenschina-rante-kazahstana-otkazalas-541117/",""),
"WTER":("Tereshchenko Cabinet","Wikipedia","","secondary","https://en.wikipedia.org/wiki/Tereshchenko_Cabinet",""),
"WNAZ":("Nursultan Nazarbayev","Wikipedia","","secondary","https://en.wikipedia.org/wiki/Nursultan_Nazarbayev",""),
"IFRAK":("Казкоммерцбанк переходит к Ракишеву, зятю министра обороны","informburo.kz","2015","secondary","https://informburo.kz/stati/kazkommercbank-perehodit-v-ruki-zyatya-ministra-oborony-rk-kenesa-rakisheva-10084.html",""),
"TENK":("КБТУ вернули государству","Tengrinews","2025-02-27","secondary","https://tengrinews.kz/kazakhstan_news/kbtu-vernuli-gosudarstvu-564124/",""),
"ULYI":("Крупный нефтегазовый контракт без конкурса","Ulysmedia","2026-06","secondary","https://ulysmedia.kz/news/75706-kontrakt-v-podarok-kazakhstanskii-biznesmen-poluchil-krupnyi-zakaz-bez-konkursa/",""),
"KZT":("Дочка BI Group обошла Integra за контракт на 84 млрд","КазТАГ","2026-06-13","secondary","https://kaztag.kz/ru/news/dochka-bi-group-oboshla-integra-construction-kz-v-borbe-za-goskontrakt-na-84-mlrd-tenge",""),
"KURGB":("Сколько стоила госпомощь банкам","Курсив","2019-07-09","secondary","https://kz.kursiv.media/2019-07-09/skolko-stoila-gospomosch-bankam-kazakhstanskim-nalogoplatelschikam/",""),
"NTGB":("Сколько банков разорилось в Казахстане","NewTimes.kz","2021","secondary","https://newtimes.kz/obshchestvo/126841-lopnuli-kak-mylnyi-puzyr-skolko-bankov-razorilos-v-kazakhstane",""),
"PRG09":("Участие «Самрук-Қазыны» в капитале банков","prg.kz","2009","secondary","https://prg.kz/document/?doc_id=30428177",""),
"FQAR":("В Qarmet показали новый логотип","Forbes Kazakhstan","2023-12","secondary","https://forbes.kz/articles/v_qarmet_pokazali_novyiy_logotip",""),
"LAD":("Земли вдоль побережья незаконно распродавались","lada.kz","2024-07","unverified","https://www.lada.kz/society/society/125636-zemli-vdol-poberezhia-nezakonno-rasprodavalis-v-mangistau.html",""),
"KUR09":("Чей ММГ больше","Курсив","2009-04-23","secondary","https://kz.kursiv.media/2009-04-23/chey-mmg-bolshe/",""),
"DIA07":("Рейдерство в нашей стране","dialog.kz","2007-07-28","unverified","https://dialog.kz/articles/ekonomika/2007-07-28/reyderstvo-v-nashey-strane-fakt-pochti-uzakonennyy",""),
"KZTAM":("Интервью Еркына Амирханова","КазТАГ","2025-10","testimony","https://kaztag.kz/ru/interview/samolety-nazarbaeva-uran-delo-dzhakisheva-raskryty-skhemy-oligarkhov-klebanova-i-kana",""),
"AZHN":("TeliaSonera и люди экс-премьера","Ак Жайык","2013","unverified","https://azh.kz/ru/news/view/13190",""),
"ORDAB":("Земли Сарсеновых в Кендерли возвращены государству","Orda.kz","2024-07","secondary","https://orda.kz/u-oligarha-sarsenova-otobrali-zemli-v-mangistau-stoimostju-v-milliardy-tenge-389097/",""),
}
# --- узлы вне рейтинга: подпись -> (тип, пояснение)
EXTRA = {}
def _n(t, s):
    for x in s.split(";"):
        a, _, b = x.strip().partition("|"); EXTRA[a.strip()] = (t, b.strip())
_n("person","Н. Назарбаев|первый президент, 1991–2019; Болат Назарбаев|брат президента; Сатыбалды|племянник президента; Масимов|экс-премьер; Нуриева|бывший акционер; Субханбердин|сооснователь Казкома, №6 в 2013; Алшинбаев|сооснователь Казкома, №8 в 2013; Жусупова|сооснователь Казкома, №48 в 2013; С. Мынбаев|экс-министр; Н. Каппаров|предприниматель и министр, 1970–2015; Е. Досаев|предприниматель и госслужащий; Каниев|Lancaster Group; Пак|Lancaster Group; Амирханов|бывший совладелец ЦАТЭК; Ержан Татишев|банкир, 1967–2004; Аблязов|бывший глава совета БТА; Абдрахманов|основатель ASTEL; А. Есимов|экс-министр и аким; Тасмагамбетов|экс-премьер; Т. Сулейменов|первый министр иностранных дел; Софья Сарсенова|бывший владелец Нурбанка; Ломтадзе|глава Kaspi.kz; Машкевич|сооснователь ERG, 1954–2025; Шодиев|сооснователь ERG")
_n("company","АТФ Банк; Halyk Bank; Казкоммерцбанк; Meridian Capital; Банк Каспийский / Kaspi; БТА Банк; Астана-Холдинг; Нурбанк; Bank RBK; Банк ЦентрКредит; Евразийский банк; Jusan / Alatau City Bank; Мангистаумунайгаз; Kazakhmys PLC; Корпорация Казахмыс; KAZ Minerals; ERG / ENRC; Казахтелеком; Kcell (KC Holding); Казфосфат; Каспийская ПФГ; Акцепт; Lancaster Group; Allur; Magnum; Unit Telecom; ASTEL; Chocofamily; BI Group; ЦАТЭК; Kusto Group; КазАзот; Матен Петролеум; Алтыналмас; Mercury Properties; ADD Invest; Viled; Car City; Каражыра; Shubarkol Premium; KazPetroDrilling; Citix; Business FM; Саутс-Ойл; SCAT; Энергоинвест; Алель Агро; Orbis Kazakhstan; Европа плюс Казахстан; Меломан-Марвин; Отель Думан; КБТУ; Quantum STEM; ПНХЗ")
_n("state","КазТрансОйл; Казахойл; КазМунайГаз; Самрук-Қазына; Минфин; Минэнерго; Казатомпром; Аппарат премьера; Администрация президента; Сенат; Нацбанк; Акимат Алматы; МИД; Продкорпорация; БРК и Baiterek; КТЖ; КазАвтоЖол; СЭЗ Атырау; QIC")
_n("school","РФМШ; ЦИСИ; Биофак КазГУ")
_n("association","Фонд выпускников РФМШ; Попечительский совет РФМШ; IQanat")
# --- рёбра
EDGES = []
def e(a,b,layer,start,fact,src,rel,end=None,es="unknown",last=None,sb="first_evidence",prec="год",date="",note="",role="",undated=False):
    EDGES.append(dict(source=a,target=b,layer=layer,start=start,start_basis=sb,precision=prec,event_date=date,end=end,end_status=es if end is None else "confirmed",last_confirmed=last or end or start,fact=fact,sources=src.split(),reliability=rel,role=role,undated=undated,note=note))
EV="event"
# родство и браки
e("Т. Кулибаев","Д. Кулибаева","marriage",1991,"Супруги",  "F26 FDK","B",last=2026,note="Год брака до 1991 в источниках реестра не указан")
e("Н. Назарбаев","Д. Кулибаева","kin",1991,"Отец и дочь","BES FATF","B",last=2026,sb=EV)
e("Н. Назарбаев","Д. Назарбаева","kin",1991,"Отец и дочь","BES KAPDN","B",last=2026,sb=EV)
e("Н. Назарбаев","Болат Назарбаев","kin",1991,"Братья","KIPO EXKZ","B",last=2026,sb=EV)
e("Н. Назарбаев","Сатыбалды","kin",1991,"Дядя и племянник","CNSAT AZSAT","B",last=2026,sb=EV)
e("Д. Назарбаева","Н. Алиев","kin",1991,"Мать и сын","F26 F13","B",last=2026,sb=EV)
e("Б. Утемуратов","А. Утемуратов","kin",1991,"Отец и сын","OBO","C",last=2026,sb=EV,note="Forbes родство не указывает")
e("Ю. Цхай","Я. Цхай","kin",1991,"Братья","CZC","C",last=2026,sb=EV)
e("Сарсеновы","Карина Сарсенова","kin",1991,"Отец и дочь","FW WSAR","B",last=2026,sb=EV)
e("Сарсеновы","Анжела Сарсенова","marriage",2022,"Супруги","VSAR","C",last=2026,note="Forbes описывает переход активов, но брак прямо не называет")
e("Сарсеновы","Софья Сарсенова","kin",1991,"Брат и сестра","DNUR","C",last=2026,sb=EV)
e("Ф. Махмудов","С. Махмудов","kin",1991,"Братья","F26","B",last=2026,sb=EV)
e("Татишев","Ержан Татишев","kin",1991,"Братья","INTAT WTAT","B",last=2026,sb=EV)
e("Есенов","А. Есім","marriage",2007,"Брак, позже развод","FESI","B",end=2020,sb=EV,note="Год развода приблизительный")
e("А. Есім","А. Есимов","kin",1991,"Дочь и отец","FESI","B",last=2026,sb=EV)
e("Ракишев","Тасмагамбетов","marriage",2015,"Зять и тесть","IFRAK","B",last=2026)
e("Абулгазины","Т. Сулейменов","kin",1991,"Отец Айдан Сулейменовой","TENS","B",last=2026,sb=EV,note="Ребро относится к одному члену семьи")
e("Каппарова","Н. Каппаров","marriage",2005,"Супруги до смерти Н. Каппарова в 2015 году","BESLG","B",end=2015)
e("Досаева","Е. Досаев","marriage",2023,"Супруги","KURLG BESLG","B",last=2026)
# банки
e("Б. Утемуратов","АТФ Банк","own",1995,"Основатель; официально раскрыт как владелец в 2006-м, продал UniCredit в 2007-м","FATF","B",end=2007,sb=EV,note="Доля до 2006 года раскрыта только со слов участника")
e("Т. Кулибаев","АТФ Банк","mgmt",1995,"Первый председатель совета директоров","FATF","B",last=1995,sb=EV,note="Дата ухода неизвестна")
e("Масимов","АТФ Банк","mgmt",1995,"Первый руководитель банка","FATF AIRM","B",end=1996,sb=EV)
e("Есенов","АТФ Банк","own",2013,"Покупка банка у UniCredit","FATF F13 F20","B",end=2020,sb=EV)
e("Масимов","Halyk Bank","mgmt",1997,"Председатель правления","AIRM","B",end=2000,sb=EV)
e("Сагдиева","Halyk Bank","mgmt",2000,"Заместитель председателя правления","KH04","A",last=2004,sb=EV,prec="месяц",date="2000-05")
e("Мангистаумунайгаз","Halyk Bank","priv",2001,"Консорциум во главе с компанией купил госпакет 33,33% за $41 млн","KH01","A",end=2003,sb=EV,prec="день",date="2001-11-20",note="К апрелю 2004 года среди акционеров от 5% не значится. По czhr.kz пакет перепродан уже в декабре 2001-го")
e("Т. Кулибаев","Halyk Bank","own",2004,"Лицо, контролирующее 50% «Фирмы АЛМЭКС», владельца 32,77% банка","KH04 FDK","A",last=2026,prec="день",date="2004-04-01",note="Вероятно, раньше: первое документальное подтверждение")
e("Д. Кулибаева","Halyk Bank","own",2013,"Совладелица «АЛМЭКС», 68,2% банка","F13 FDK","B",last=2026)
e("Я. Цхай","Halyk Bank","own",2020,"2,79% банка","F20","B",last=2020)
e("Halyk Bank","Казкоммерцбанк","own",2017,"Покупка 96,81%, затем присоединение","FHLK AIRK","B",end=2018,sb=EV,prec="месяц",date="2017-07")
e("Каспийская ПФГ","Halyk Bank","own",2004,"Названа аффилированной с банком","KH04","A",last=2004,note="с. 11–12 меморандума")
e("Абулгазины","Каспийская ПФГ","mgmt",2002,"Данияр Абулгазин — заместитель, затем гендиректор","PRABU INABU","B",end=2008,sb=EV,prec="месяц",date="2002-06",note="С перерывом в 2004–2007 годах")
for p in ("Субханбердин","Жусупова"): e(p,"Казкоммерцбанк","own",1991,"Сооснователь банка","FKKB","B",end=2016 if p=="Субханбердин" else None,last=2013 if p!="Субханбердин" else None,sb=EV)
e("Алшинбаев","Казкоммерцбанк","own",1991,"Сооснователь через Central Asian Industrial","FKKB F13","B",last=2013,sb=EV)
e("Ержан Татишев","Казкоммерцбанк","mgmt",1996,"Первый заместитель председателя правления","WTAT","C",end=1997,sb=EV,prec="месяц",date="1996-03")
e("Карибжанов","Казкоммерцбанк","mgmt",1995,"Руководитель инвестиционных структур банка","TNKAR","B",end=2001,sb=EV)
e("Нуриева","Казкоммерцбанк","own",2013,"28,76% через Alnair Capital Holding","F13 FBNK FNUR","B",last=2015)
e("Ракишев","Казкоммерцбанк","own",2015,"28,67%, затем контроль","FBNK AIRK","B",end=2017,sb=EV)
e("Казкоммерцбанк","Казахтелеком","own",1998,"Аффилированная с банком структура купила 946 649 акций у Daewoo","KKT","A",last=1998,sb=EV,prec="день",date="1998-01-26")
for p in ("Субханбердин","Алшинбаев","Жусупова","С. Мынбаев"): e(p,"Meridian Capital","own",2002,"Акционер по документам Appleby","OCC CZM","B",last=2011 if p=="С. Мынбаев" else 2006,sb=EV,note="Мынбаев в 2017 году заявил, что вышел; компания отрицала его участие" if p=="С. Мынбаев" else "")
e("Ю. Цхай","Банк Каспийский / Kaspi","own",2002,"Председатель совета; долю выкупил Baring Vostok","SPT","C",end=2006,sb=EV,prec="месяц",date="2002-12")
e("Вяч. Ким","Банк Каспийский / Kaspi","own",2002,"6,2% напрямую; позже крупнейший частный акционер","FVK","B",last=2026,sb="first_evidence")
e("Сатыбалды","Банк Каспийский / Kaspi","own",2015,"8,94% косвенно на конец 2015-го, затем до 30%","KSPI19 FVK","A",end=2018,sb=EV,prec="день",date="2018-10-01",note="Дата относится к выходу из капитала")
e("Ломтадзе","Банк Каспийский / Kaspi","own",2018,"7,88% на 01.10.2018","KSPI18","A",last=2021)
e("Ержан Татишев","Астана-Холдинг","own",1993,"Сооснователь","VED10 BNEWS TIM18","B",last=1999,sb=EV,note="Источники расходятся: 1991–1993")
e("Аблязов","Астана-Холдинг","own",1993,"Сооснователь; по одной версии 52%","VED10 BNEWS TIM18","B",last=1999,sb=EV)
e("Смагулов","Астана-Холдинг","own",1993,"Сооснователь; по одной версии 24%","VED10 BNEWS TIM18","B",last=1993,sb=EV,note="Смагулов позже подчёркивал, что его нынешние активы принадлежат только ему")
e("Гарбер","Астана-Холдинг","mgmt",1999,"Назван среди топ-менеджеров, получивших предприятия холдинга","TIM18","C",last=1999)
e("Астана-Холдинг","БТА Банк","priv",1998,"Структура холдинга выиграла тендер на госбанк за $72 млн","VED10 TIM18 BNEWS","B",last=1999,sb=EV,prec="месяц",date="1998-03")
e("Ержан Татишев","БТА Банк","mgmt",1997,"Председатель правления","WTAT BNEWS","B",end=2004,sb=EV)
e("Аблязов","БТА Банк","mgmt",2005,"Председатель совета директоров","VED10","B",end=2009,sb=EV)
e("Ракишев","БТА Банк","own",2014,"46,5% у «Самрук-Қазыны», позже контроль","FSUB F26","B",last=2026,sb=EV,prec="день",date="2014-07-04")
e("Казкоммерцбанк","БТА Банк","own",2014,"46,5% у «Самрук-Қазыны», в 2015-м 94,83%","FSUB FBNK","B",last=2015,sb=EV,prec="день",date="2014-07-04")
for p in ("Д. Назарбаева","Н. Алиев"): e(p,"Нурбанк","own",2007,"Крупный участник банка","KNB","A",end=2010,sb=EV,prec="день",date="2010-05-14",note="Дата относится к выходу")
e("Софья Сарсенова","Нурбанк","own",2010,"69,3% после покупки у Назарбаевой и Алиева","KNB","A",end=2016,sb=EV,prec="день",date="2010-05-14")
e("Сарсеновы","Нурбанк","own",2016,"84,45%, конечный бенефициар","FSAR F26","B",last=2026,sb=EV,prec="месяц",date="2016-04")
for p in ("Идрисов","Аблазимов"): e(p,"Bank RBK","own",2014,"Акционер"+(" с 9,9%" if p=="Идрисов" else ""),"F15","B",end=2017,sb=EV,note="В ноябре 2017-го единственным участником стал Владимир Ким")
e("Вл. Ким","Bank RBK","own",2017,"Стал владельцем через «КСС Финанс»","FRBK FW","B",last=2026,sb=EV,prec="месяц",date="2017-11")
e("Акентьева","Bank RBK","mgmt",2018,"Глава правления, 6,49%","FW","B",last=2026,sb=EV)
e("Байсеитов","Банк ЦентрКредит","own",2013,"Крупнейший акционер","F13 F26","B",last=2026)
e("В. Ли","Банк ЦентрКредит","own",2026,"11,92% голосующих акций","F26","B",last=2026)
e("Ибрагимовы","Евразийский банк","own",2013,"Треть финансовой компании — владельца банка","F13 FIBR","B",last=2026)
e("Есенов","Jusan / Alatau City Bank","own",2023,"Почти 100% после мирового соглашения","FVK KAPAC","B",end=2025,sb=EV,prec="месяц",date="2023-08")
e("Вяч. Ким","Jusan / Alatau City Bank","own",2025,"Покупка 100% у Есенова","KAPAC F26","B",last=2026,sb=EV,prec="месяц",date="2025-07")
# сырьё и телеком
e("Сарсеновы","Мангистаумунайгаз","mgmt",1998,"Председатель наблюдательного совета; компания-покупатель Central Asia Petroleum","WSAR FHEL FSAR","B",end=2009,sb=EV,prec="месяц",date="1998-05",note="Госпакет Central Asia Petroleum получила в мае 1997 года")
e("Вл. Ким","Kazakhmys PLC","mgmt",1995,"Управляющий директор «Жезказганцветмета», затем председатель","KZMH KKZ06","A",end=2014,sb=EV)
e("Вл. Ким","Kazakhmys PLC","own",2005,"Крупнейший акционер при размещении; в 2011-м 27,9%","KKZ06 HK11 KKZ13","A",end=2014)
e("Новачук","Kazakhmys PLC","own",2005,"Акционер и финансовый директор; в 2011-м 6,52%","KKZ06 HK11","A",end=2014)
e("Огай","Kazakhmys PLC","own",2011,"0,72%, директор","HK11 KKZ13","A",end=2014)
e("Болат Назарбаев","Kazakhmys PLC","mgmt",2004,"Вошёл в совет директоров","KIPO EXKZ","B",last=2008,sb=EV,note="Дата ухода неизвестна")
e("Вл. Ким","Корпорация Казахмыс","own",2014,"Контроль после разделения группы, 70%","WKAZ KAPKZ","B",end=2025,sb=EV,prec="месяц",date="2014-10")
e("Огай","Корпорация Казахмыс","own",2020,"30%","F20 KAPKZ","B",end=2025)
e("Артыкбаев","Корпорация Казахмыс","own",2025,"Покупка 99,9% у структуры Кима и Огая","KAPKC F26","B",last=2026,sb=EV,prec="день",date="2025-12-05")
for p in ("Вл. Ким","Новачук"): e(p,"KAZ Minerals","own",2014,"Совладелец; полный выкуп в 2021-м","WKAZ FNOV KZMH","B",last=2026,sb=EV,prec="месяц",date="2014-10")
e("Ибрагимовы","ERG / ENRC","own",1994,"Основатель группы Алиджан Ибрагимов, затем наследники","WENRC FIBR","B",last=2026,sb=EV)
e("Машкевич","ERG / ENRC","own",1994,"Сооснователь","WENRC","B",end=2026,sb=EV)
e("Шодиев","ERG / ENRC","own",1994,"Сооснователь","WENRC KAPERG","B",end=2026,sb=EV)
e("Kazakhmys PLC","ERG / ENRC","own",2008,"Пакет акций ENRC, продан в ноябре 2013-го","EXKZ WKAZ KKZ13","B",end=2013)
e("Муталип","ERG / ENRC","own",2026,"39,3%","KAPERG","B",last=2026,sb=EV,prec="месяц",date="2026-05")
e("Нуриева","Казахтелеком","own",2012,"Около 25–28% через Bodam","FNUR F13","B",end=2016,note="Владелица Bodam с 2005 года; пакет в реестре подтверждён с 2012–2013")
e("Сатыбалды","Казахтелеком","own",2016,"3,4%, позже до 28,8%","CNSAT AZSAT FERSAT","B",end=2022,sb=EV,prec="месяц",date="2016-11")
e("Клебанов","Казахтелеком","deal",2018,"Компания Клебанова передала бумаги люксембургской структуре Сатыбалды","AZSAT","B",end=2018,sb=EV)
e("Есенов","Казахтелеком","own",2023,"9,19% через Jusan","KURKT","B",end=2024,sb=EV)
e("Артыкбаев","Казахтелеком","own",2024,"Купил 9,19% у банка Есенова за 42,77 млрд ₸","KURKT NBKT","B",end=2026,sb=EV,prec="месяц",date="2024-12")
e("Есенов","Kcell (KC Holding)","own",2023,"14,87% Kcell","F26","B",end=2025)
e("Вяч. Ким","Kcell (KC Holding)","own",2025,"Покупка KC Holding у Есенова","F26","B",end=2026,sb=EV,prec="месяц",date="2025-10")
e("Артыкбаев","Kcell (KC Holding)","own",2026,"Покупка KC Holding","F26","B",last=2026,sb=EV,prec="месяц",date="2026-04")
e("Есенов","Казфосфат","own",2007,"Входил в группу инвесторов, позже основной владелец","FESI","B",end=2021,sb=EV)
e("А. Есім","Казфосфат","own",2017,"50% Kazphosphate Limited","FESI","B",end=2021)
e("Вл. Ким","Казфосфат","own",2021,"Покупка за $611,2 млн","FESI","B",last=2021,sb=EV,prec="день",date="2021-05-25",note="Forbes сообщал о последующей перепродаже; дату реестр не подтверждает")
e("Н. Алиев","Unit Telecom","own",2020,"Контроль «Транстелекома»","F20 F26","B",end=2025)
e("Есенов","Unit Telecom","own",2025,"51% через Jusan Mobile","F26","B",last=2026,sb=EV,prec="месяц",date="2025-08")
e("Абдрахманов","ASTEL","own",1993,"Основатель","BESAST FABD","B",end=2025,sb=EV)
e("Турлов","ASTEL","own",2025,"Freedom Telecom купил 100% за 11,46 млрд ₸","FAST BESAST","B",last=2026,sb=EV,prec="день",date="2025-04-30")
e("Абдрахманов","Chocofamily","own",2022,"Инвестор, член совета директоров","FABD PODAB","B",last=2022)
e("Рахимбаев","Chocofamily","own",2020,"10%","F20","B",last=2020)
# холдинги
for p in ("Н. Каппаров","Е. Досаев"): e(p,"Акцепт","mgmt",1991 if p=="Н. Каппаров" else 1994,"Президент" if p=="Н. Каппаров" else "Заместитель директора, затем гендиректор","RATK VLDO","B",end=1997,sb=EV)
e("Каниев","Акцепт","mgmt",1997,"Назван среди создателей корпорации","INDO","B",last=1997,note="Роль и даты не раскрыты")
e("Пак","Акцепт","mgmt",1997,"Назван среди создателей корпорации","INDO","B",last=1997)
for p in ("Н. Каппаров","Каниев","Пак"): e(p,"Lancaster Group","own",2003,"Сооснователь","INDO KURTO F13","B",end=2015 if p=="Н. Каппаров" else None,last=2026 if p!="Н. Каппаров" else None,sb=EV)
e("Е. Досаев","Lancaster Group","own",2006,"Равный партнёр, 25%","FDOS F13","B",last=2021,sb=EV,note="Сайт группы говорит о четырёх основателях с 2003 года; на время госслужбы доля в управлении")
e("Каппарова","Lancaster Group","own",2015,"Доля семьи Каппаровых","KURLG KURTO FW","B",last=2026)
e("Досаева","Lancaster Group","own",2023,"Совладелица","KURLG KURTO FW","B",last=2026)
e("Лаврентьев","Allur","own",2013,"15%, затем рост до контроля","FLAV FALL","B",last=2026,note="Википедия называет его сооснователем с 2003 года")
e("Ю. Цхай","Allur","own",2014,"52,22%; в 2023-м продал 16,52%","FALL FLAV","B",last=2023,note="Сохранил 25% Space Leader, акционера Allur")
for p in ("Сатыбалды","Вяч. Ким"): e(p,"Allur","mgmt",2016,"Независимый директор","FALS KAPAL FVK","B",end=2019,sb=EV,prec="день",date="2016-05-27",role="independent")
e("Ракишев","Magnum","own",2017,"Продал 30% Вячеславу Киму","FVK","B",end=2017,prec="месяц",date="2017-05")
e("Вяч. Ким","Magnum","own",2017,"35%","FVK","B",end=2019,sb=EV,prec="месяц",date="2017-05")
e("Вяч. Ким","Magnum","mgmt",2019,"Председатель наблюдательного совета, опцион на выкуп","FVK","B",last=2023,sb=EV)
e("Гарбер","Magnum","own",2017,"Основатель сети, вышел в начале 2020-го","F20 FVK","B",end=2020)
for p,y in (("Рахимбаев",1995),("Исабаев",1995),("Омаров",2003)): e(p,"BI Group","own",y,"Основатель и партнёр" if y==1995 else "Приглашён партнёром в 2003 году","FBI F26","B",last=2026,sb=EV)
for p in ("Клебанов","С. Кан"): e(p,"ЦАТЭК","own",2007,"33,33%, затем 50%","KPAV CAP18 F26","A",last=2026,note="Компания создана в 1997 году")
e("Амирханов","ЦАТЭК","own",2007,"33,33%","KPAV CAP18","A",end=2018)
for p in ("Татишев","Копбаев","Нуржанов"): e(p,"Kusto Group","own",2020,"Партнёр","F20 F26","B",last=2026)
for p in ("Т. Кулибаев","Идрисов","Аблазимов"): e(p,"КазАзот","own",2020,"Партнёры по активу","F20","B",last=2020)
for p in ("Идрисов","Аблазимов"): e(p,"Матен Петролеум","own",2013,"60%" if p=="Идрисов" else "30%","F13 F15","B",last=2015)
e("Т. Кулибаев","Алтыналмас","own",2013,"Владение активом","F13","B",last=2013)
e("Джуманбаев","Алтыналмас","own",2020,"30%, затем 22,63%","F20 F26","B",last=2026)
for p in ("Т. Кулибаев","Д. Кулибаева"): e(p,"Mercury Properties","own",2020,"Контроль","F20 FW","B",last=2026)
e("Я. Цхай","Mercury Properties","own",2020,"5%","F20","B",last=2020)
for p in ("Т. Кулибаев","Абулгазины"): e(p,"ADD Invest","own",2018,"Совместное владение торговыми центрами","F26 F20 TENS","B",last=2026)
for p in ("Т. Кулибаев","Абулгазины","Алена Сулейменова"): e(p,"Viled","own",2026,"Совместное владение","FW","B",last=2026,note="Начало неизвестно")
for p in ("Т. Кулибаев","Сагдиева"): e(p,"Car City","own",2026,"Партнёры","FW","B",last=2026,note="Начало неизвестно")
for p in ("Огай","Джуманбаев"): e(p,"Каражыра","own",2020,"Совладелец","F20 F26","B",last=2026)
for p in ("Ибрагимовы","Ракишев"): e(p,"Shubarkol Premium","own",2024,"50%","F26","B",end=2025 if p=="Ракишев" else None,last=2026 if p!="Ракишев" else None,sb=EV)
for p in ("Ракишев","Я. Цхай"): e(p,"KazPetroDrilling","deal",2012,"Продажа контроля компании Цхая","FRAK","B",end=2012,sb=EV)
for p in ("Турлов","Арм. Байтасов"): e(p,"Citix","own",2026,"Совладельцы","F26","B",last=2026,note="Начало неизвестно")
for p in ("Лаврентьев","Арм. Байтасов"): e(p,"Business FM","own",2021,"Сооснователи","FLAV","B",last=2023)
for p in ("Сейтжановы","Каныбековы"): e(p,"Саутс-Ойл","own",2020,"57,16%" if p=="Сейтжановы" else "39,17%","F20 FFAM","B",last=2026)
for p in ("Денисов","Сытник"): e(p,"SCAT","own",2026,"57%" if p=="Денисов" else "43%","F26","B",last=2026)
for p in ("Сидельковский","Салимов"): e(p,"Энергоинвест","own",2026,"Партнёры","F26","B",last=2026)
for p in ("Есенов","Сейсембаевы"): e(p,"Алель Агро","own",2026,"Партнёры","F26 FW","B",last=2026)
for p in ("Ф. Махмудов","С. Махмудов"): e(p,"Orbis Kazakhstan","own",2026,"Совладелец","F26","B",last=2026)
for p in ("Д. Назарбаева","Н. Алиев"): e(p,"Европа плюс Казахстан","own",2013,"Совладельцы","F13 F26","B",last=2026)
for p in ("Итемгенов","Дериглазов"): e(p,"Меломан-Марвин","deal",2025,"Покупка компании у братьев Дериглазовых","F26","B",end=2025,sb=EV)
e("Рахимбаев","Quantum STEM","own",2025,"Партнёр образовательного проекта","FBI2","B",last=2025,undated=True)
e("Каниев","Quantum STEM","own",2025,"Партнёр образовательного проекта","FBI2 KURLG","B",last=2025,undated=True)
e("Н. Каппаров","ПНХЗ","mgmt",2000,"Председатель совета директоров завода","RATK","B",end=2001,sb=EV)
e("Сарсеновы","ПНХЗ","own",2009,"Продажа завода «КазМунайГазу»","FSAR","B",end=2009,undated=True,note="Начало владения источником не датировано")
e("Алтыналмас","Муталип","deal",2026,"Покупка пакета объявлена","F26","B",last=2026,undated=True,note="На дату рейтинга сделка не закрыта, в расчёт не входит",role="excluded")
# приватизация
e("Д. Назарбаева","Отель Думан","priv",2014,"Приватизация; вернулся государству в 2024-м","FDN","B",end=2024,sb=EV)
e("Д. Кулибаева","КБТУ","priv",2018,"Покупка у «КазМунайГаза» фондом NNEF; передан государству в 2025-м","FDK TENK","B",end=2025,sb=EV)
e("КазМунайГаз","КБТУ","priv",2018,"Продавец","FDK","B",end=2018,sb=EV)
# госдолжности и работа в госкомпаниях
def off(p,o,a,b,fact,src,rel="B",last=None,date=""): e(p,o,"office",a,fact,src,rel,end=b,last=last,sb=EV,date=date)
off("Н. Назарбаев","Администрация президента",1991,2019,"Президент","WNAZ")
off("Т. Кулибаев","КазТрансОйл",1999,2001,"Президент компании","WKUL",date="1999-03")
off("Т. Кулибаев","КазМунайГаз",2002,2005,"Первый вице-президент","WKUL",date="2002-02")
off("Т. Кулибаев","Самрук-Қазына",2008,2011,"Заместитель, затем глава фонда","FATF",date="2008-10")
off("Н. Каппаров","КазТрансОйл",1997,1998,"Президент компании","RATK",date="1997-07")
e("Н. Каппаров","КазТрансОйл","office",2000,"Член совета директоров","RATK","B",end=2001,sb=EV)
off("Н. Каппаров","Казахойл",1998,1999,"Президент компании","RATK",date="1998-04")
off("Н. Каппаров","Минэнерго",1999,2001,"Вице-министр","RATK")
off("Н. Каппаров","Казатомпром",2001,2001,"Председатель совета директоров","RATK")
off("Абулгазины","Минфин",1995,2000,"Данияр Абулгазин: вице-министр, глава Комитета госимущества и приватизации в 1999–2000","INABU")
off("Абулгазины","КазМунайГаз",2004,2007,"Управляющий директор","INABU",date="2004-01")
off("Абулгазины","Самрук-Қазына",2010,2012,"Управляющий директор","IBABU")
off("Е. Досаев","Аппарат премьера",1998,1998,"Советник премьер-министра","INDO",date="1998-03")
off("Е. Досаев","Минфин",2003,2004,"Министр","KAPDO"); off("Е. Досаев","Нацбанк",2019,2022,"Председатель","KAPDO"); off("Е. Досаев","Акимат Алматы",2022,2025,"Аким","KAPDO")
off("Е. Досаев","Администрация президента",2025,2026,"Заместитель руководителя","KAPDO")
off("Карибжанов","КазМунайГаз",2004,2005,"Управляющий директор","TNKAR")
off("Смагулов","Аппарат премьера",1996,2000,"Советник премьер-министра","ASTGR"); off("Смагулов","Продкорпорация",1996,2002,"Работа в государственной корпорации","ASTGR")
off("Б. Утемуратов","Администрация президента",1999,2008,"Помощник президента, секретарь Совбеза, управляющий делами","KAPUT")
off("Масимов","Аппарат премьера",2007,2012,"Премьер-министр","AIRM"); e("Масимов","Аппарат премьера","office",2014,"Премьер-министр","AIRM","B",end=2016,sb=EV)
off("Д. Назарбаева","Аппарат премьера",2015,2016,"Вице-премьер","KAPDN"); off("Д. Назарбаева","Сенат",2016,2020,"Сенатор, с 2019 года спикер","KAPDN")
off("Ю. Цхай","Сенат",2007,2013,"Сенатор","SPT")
off("Т. Сулейменов","МИД",1991,1994,"Министр","WTER"); off("Тасмагамбетов","Аппарат премьера",2002,2003,"Премьер-министр","WNAZ")
off("Аблязов","Минэнерго",1998,1999,"Министр энергетики, индустрии и торговли","BNEWS")
e("А. Есимов","Самрук-Қазына","office",2021,"Бывший глава фонда, аким и министр","FESI","B",last=2021,undated=True,note="Годы в источнике не указаны")
# господдержка и госзаказ
def st(a,b,layer,y,fact,src,rel="B",date=""): e(a,b,layer,y,fact,src,rel,end=y,sb=EV,date=date)
st("Halyk Bank","Самрук-Қазына","aid",2009,"Капитал: 27 млрд ₸ в простые и 33 млрд ₸ в привилегированные акции","PRG09")
st("БТА Банк","Самрук-Қазына","aid",2009,"212,1 млрд ₸ за 75,1%","PRG09"); st("Казкоммерцбанк","Самрук-Қазына","aid",2009,"36–44 млрд ₸, источники расходятся","PRG09 AIRK")
for b_,s_ in (("Евразийский банк","150 млрд ₸"),("АТФ Банк","100 или 150 млрд ₸, источники расходятся"),("Банк ЦентрКредит","60 млрд ₸"),("Bank RBK","243,7 млрд ₸")): st(b_,"Нацбанк","aid",2017,"Программа финансовой устойчивости: "+s_,"KURGB NTGB")
st("Нурбанк","Нацбанк","aid",2020,"46,8 млрд ₸ до 2035 года","NTGB")
e("Allur","БРК и Baiterek","aid",2016,"Госинституты — акционеры","KAPAL FLAV","B",last=2018)
st("Лаврентьев","QIC","aid",2023,"Qarmet получен через государственную компанию с отсрочкой платежей $450 млн","FQAR")
st("Рахимбаев","КазАвтоЖол","procure",2015,"BI Group получила 20% заказов","FBI2")
st("Рахимбаев","СЭЗ Атырау","procure",2026,"Контракт на 84,3 млрд ₸","KZT",date="2026-06-13")
e("Муталип","КТЖ","procure",2024,"Integra: госконтракты на 2,8 трлн ₸ за 2024–2025 годы","ULYI","B",end=2025,sb=EV,note="Сумма по данным СМИ, выгрузка реестра не проверялась")
# учёба, дружба, объединения
e("Т. Кулибаев","РФМШ","edu",1991,"Выпуск 1983 года","OLKUL FSCH","A",last=2026,sb=EV,role="cohort:1983")
e("Вяч. Ким","РФМШ","edu",1991,"Выпуск 1986 года","DBVK FSCH","B",last=2026,sb=EV,role="cohort:1986")
e("Абулгазины","РФМШ","edu",1991,"Данияр Абулгазин: выпускник, год не подтверждён","FSCH APG","B",last=2026,sb=EV,role="cohort:?",note="1986 год из присланной гипотезы подтвердить не удалось")
e("Масимов","РФМШ","edu",1991,"Выпускник, год не подтверждён","FSCH APG","B",last=2026,sb=EV,role="cohort:?")
for p in ("Н. Каппаров","Е. Досаев","Каниев"): e(p,"РФМШ","edu",1991,"Выпуск 1987 года","LANS RATK FSCH" if p!="Н. Каппаров" else "FSCH VLDO","B",last=2026,sb=EV,role="cohort:1987")
e("Абдрахманов","РФМШ","edu",1991,"Поступил в 1978 году","DBABD PODAB APG","B",last=2026,sb=EV,role="cohort:до 1982")
for a_,b_ in (("Н. Каппаров","Е. Досаев"),("Н. Каппаров","Каниев"),("Е. Досаев","Каниев")): e(a_,b_,"classmate",1991,"Названы одноклассниками","VLDO INDO","B",last=2022,sb=EV,note="Списки классов не найдены; утверждение вторичных источников")
for a_,b_ in (("Н. Каппаров","Пак"),("Е. Досаев","Пак"),("Каниев","Пак")): e(a_,b_,"friend",1991,"Названы школьными друзьями","INDO KURTO","B",last=2024,sb=EV)
for a_,b_ in (("Рахимбаев","Исабаев"),("Рахимбаев","Омаров"),("Исабаев","Омаров")): e(a_,b_,"classmate",1991,"Одна специальность, подружились на первом курсе","FBI","B",last=2017,sb=EV,note="Со слов участника; поступление в 1990 году")
for p in ("Рахимбаев","Исабаев","Омаров"): e(p,"ЦИСИ","edu",1991,"Студент, специальность «инженер-механик»","FBI","B",last=2026,sb=EV)
for p in ("Смагулов","Ержан Татишев"): e(p,"Биофак КазГУ","edu",1991,"Первые шаги в бизнесе на факультете","KNUSM","B",last=2026,sb=EV)
e("Смагулов","Ержан Татишев","friend",1991,"Совместное начало бизнеса на биофаке","KNUSM","B",end=2004,sb=EV)
for p in ("Н. Каппаров","Каниев","Е. Досаев"): e(p,"Фонд выпускников РФМШ","alumni",1999,"Создатель фонда","BIL BBK CZL","B",last=2025 if p!="Н. Каппаров" else 2015,end=2015 if p=="Н. Каппаров" else None,sb=EV)
e("Масимов","Попечительский совет РФМШ","alumni",2014,"Председатель","FSCH","B",last=2016,sb=EV)
e("Т. Кулибаев","Попечительский совет РФМШ","alumni",2014,"Член совета","OLKUL","A",last=2014,sb=EV)
e("Абулгазины","Попечительский совет РФМШ","alumni",2016,"Данияр Абулгазин — член совета","IBABU","B",last=2021)
e("Вяч. Ким","Попечительский совет РФМШ","alumni",2016,"Помощь школе, член совета","FSCH PERVK","B",last=2026)
e("Каниев","Попечительский совет РФМШ","alumni",2016,"Участник, затем глава совета директоров школы","FSCH BBK","B",last=2026)
for p in ("Рахимбаев","Арм. Байтасов"): e(p,"IQanat","alumni",2026,"Сооснователь образовательного проекта","FRAH","B",last=2026,undated=True)
for p in ("Лаврентьев","Каппарова"): e(p,"IQanat","alumni",2026,"Участник проекта","FLAV" if p=="Лаврентьев" else "FW","C",last=2026,undated=True)
# --- гипотезы вне графа
HYP = [
("Кулибаев и Бейсембетов — одноклассники (РФМШ, 1983)","Одна критическая публикация 2007 года. Список класса не найден.","DIA07","не включено"),
("Абулгазин и Вячеслав Ким — один выпуск РФМШ (1986)","Оба родились в 1969 году, оба выпускники. Год Абулгазина источниками не подтверждён.","FSCH","не включено как один выпуск"),
("Кулибаев был крупным акционером «Мангистаумунайгаза» в 2007 году","Утверждают СМИ. KASE в 2009 году называла владельцем 99% Central Asia Petroleum.","LAD KUR09","противоречие, не включено"),
("«Мангистаумунайгаз» в 1990-е принадлежал Рахату Алиеву","«Считался владельцем» — без документа.","KUR09","не включено"),
("Казкоммерцбанк финансировал создание ЦАТЭК","Слова бывшего совладельца, находящегося в конфликте с партнёрами.","KZTAM","не включено"),
("Анонимное утверждение об акционере банка","Анонимный источник СМИ.","AZHN","не включено"),
("Случай частного лица","Непроверенные сведения о частном лице.","","исключено из исследования"),
]

# ===================== ЭТАП 2 (17.12.2026): новые документы, исправления, явные даты =====================
SRC.update({
"INF13":("13 октября. Календарь Казинформа: даты, события, имена","Казинформ","2013-10-13","secondary","https://www.inform.kz/amp/13-oktyabrya-kalendar-kazinforma-daty-sobytiya-imena_a2596986","запись «Абулгазин Данияр Рустэмович»"),
"FKAN":("Сел за парту: почему миллионер Берик Каниев занимается школами","Forbes Kazakhstan","2026-03-12","testimony","https://forbes.kz/articles/sel-zapartu-pochemu-millioner-berik-kaniev-zanimaetsya-shkolami",""),
"BBKN":("Новости фонда: перепечатка «Сел за парту»","Forbes Kazakhstan (перепечатка на сайте фонда Каниевых)","2026-03-12","testimony","https://www.bbkfoundation.kz/novosti","та же статья, не независимый источник"),
"BBK29":("В Алматы открылся новый кампус РФМШ","Фонд Берика и Баян Каниевых","2026-08-29","testimony","https://www.bbkfoundation.kz/kk/news/v-almaty-otkrylsya-novyy-kampus-rfmsh","сведений о фонде 1999 года на странице нет"),
"KBTA07":("Годовой отчёт АО «Банк ТуранАлем» за 2007 год","KASE","2008","primary","https://kase.kz/files/emitters/BTAS/btasp_2007.pdf","с. 3, 6"),
"KBTA01":("ОАО «Банк ТуранАлем»: краткая характеристика","KASE","2001-02-20","primary","https://kase.kz/ru/information/news/show/93695/",""),
"KATF07":("Инвестиционный меморандум АО «АТФБанк»","KASE","2007","primary","https://kase.kz/files/emitters/ATFB/atfbf7b6_2007.pdf","с. 5–6, 21–22, 34"),
"KKKB06":("Проспект выпуска акций АО «Казкоммерцбанк»","KASE","2006","primary","https://kase.kz/files/emitters/KKGB/kkgbf9_2006.pdf","разделы 12 и 16"),
"KCAIC07":("Об изменении косвенной доли Субханбердина Н.С.","АО «Казкоммерцбанк» / zakon.kz","2007-08","primary","https://online.zakon.kz/Document/?doc_id=30114548",""),
"KCAIC11":("Изменение доли ЦАИК в Казкоммерцбанке","KASE","2011-02-07","primary","https://kase.kz/files/emitters/KKGB/kkgb_reliz_070211.pdf",""),
"KCSB04":("Отчёт АО «Банк «Каспийский» за 2003 год","KASE","2004","primary","https://kase.kz/files/emitters/CSBN/csbnp_2003.pdf","с. 2–3"),
"KCSB11":("Инвестиционный меморандум АО «Kaspi Bank»","KASE","2011","primary","https://kase.kz/files/emitters/CSBN/csbnf7b10-11_2011.pdf",""),
"KEUB15":("Инвестиционный меморандум АО «Евразийский банк»","KASE","2015","primary","https://kase.kz/files/emitters/EUBN/eubnf7b15_b16_2015.pdf","раздел 5"),
"KMMG99":("Итоги годового собрания акционеров ОАО «Мангистаумунайгаз»","KASE","1999","primary","https://kase.kz/ru/news/show/84496/",""),
"FGZ18":("Государственный заказник: 30 крупнейших получателей заказов 2017 года","Forbes Kazakhstan","2018-04-10","secondary","https://forbes.kz/articles/gosudarstvennyiy_zakaznik_2","выборка Forbes по goszakup.gov.kz и порталу «Самрук-Казыны»"),
})
_n("person","Волож|сооснователь Яндекса; Жунусов|выпускник РФМШ, роль неизвестна; Еренчинов|выпускник РФМШ; Ахсамбиев|выпускник РФМШ; Бисембаев|вкладчик эндаумента РФМШ")
_n("company","ЦАИК|Центрально-Азиатская инвестиционная компания")
_n("state","Астана LRT")
_n("association","Эндаумент РФМШ")
def fix(a,b,layer,start=None,**k):
    m=[x for x in EDGES if x["source"]==a and x["target"]==b and x["layer"]==layer and (start is None or x["start"]==start)]
    assert len(m)==1,(a,b,layer,len(m)); m[0].update(k); return m[0]
# E225: год выпуска подтверждён
fix("Абулгазины","РФМШ","edu",fact="Данияр Абулгазин: выпуск 1986 года",sources=["INF13","FSCH","APG"],role="cohort:1986",note="Казинформ, 13.10.2013. Сведений о классе нет")
# фонд 1999 года: событие, а не непрерывное членство
for p in ("Н. Каппаров","Каниев"): fix(p,"Фонд выпускников РФМШ","alumni",fact="Создатель фонда",sources=["FKAN","BBKN","BIL"],end=None,last_confirmed=1999,end_status="unknown",note="Свидетельство Каниева: создали вдвоём")
fix("Каниев","Фонд выпускников РФМШ","alumni",last_confirmed=2025,sources=["FKAN","BBKN","BIL","CZL"])
fix("Е. Досаев","Фонд выпускников РФМШ","alumni",fact="Приглашён создателями фонда; в других источниках назван сооснователем",sources=["FKAN","BIL","CZL"],note="Источники расходятся о роли")
for p in ("Вяч. Ким","Абулгазины","Абдрахманов","Волож","Жунусов","Еренчинов","Ахсамбиев"): e(p,"Фонд выпускников РФМШ","alumni",1999,"Назван среди примерно 15 выпускников, к которым обратились создатели фонда","FKAN BBKN","B",last=1999,sb=EV,note="Свидетельство участника. Личный взнос не указан. Собрано около $2 млн")
for p in ("Каниев","Т. Кулибаев","Абулгазины","Вяч. Ким","Волож","Е. Досаев","Ахсамбиев","Бисембаев"): e(p,"Эндаумент РФМШ","alumni",2017,"Вкладчик целевого капитала","FKAN BBKN","B",last=2017,sb=EV,note="Свидетельство участника. Суммы не указаны")
for p in ("Волож","Жунусов","Еренчинов","Ахсамбиев"): e(p,"РФМШ","edu",1991,"Назван выпускником, год не указан","FKAN","B",last=2026,sb=EV,role="cohort:?")
e("Каниев","Рахимбаев","classmate",2019,"Учились на программе OPM в Гарварде, там возникла идея Quantum","FKAN","B",last=2019,sb=EV)
# АТФ Банк
fix("Б. Утемуратов","АТФ Банк","own",sources=["FATF","KATF07"],reliability="A",fact="Основатель; 13,69% на 01.01.2007; продажа UniCredit в 2007-м",note="Доля до 2006 года раскрыта только со слов участника")
e("А. Утемуратов","АТФ Банк","own",2007,"9,6% на 01.01.2007","KATF07","A",end=2007,prec="день",date="2007-01-01",note="Акционерами были оба сына, Алидар (9,61%) и Ануар (9,60%), поэтому связь верна для любого из них")
e("Смагулов","АТФ Банк","mgmt",2006,"Член совета директоров, доли нет","KATF07","A",last=2007,sb=EV,prec="день",date="2006-08-21",role="independent")
# Казкоммерцбанк
fix("Жусупова","Казкоммерцбанк","own",last_confirmed=1991,end=2005,end_status="confirmed",note="На 01.10.2005 прямых акций не было (проспект 2006 года). Непрерывное владение с 1991 года опровергнуто")
fix("Алшинбаев","Казкоммерцбанк","own",last_confirmed=1991,note="Связь 2013 года из списка Forbes не содержит доли в банке")
fix("Субханбердин","Казкоммерцбанк","own",sources=["FKKB","KKKB06"],reliability="A",fact="Сооснователь; прямая доля 1,29% на 01.10.2005, 12,62% в 2007-м")
e("Жусупова","Казкоммерцбанк","mgmt",2002,"Председатель правления","KKKB06","A",last=2011,sb=EV,prec="день",date="2002-10-01")
e("Алшинбаев","Казкоммерцбанк","mgmt",2004,"Вышел из совета директоров","KKKB06","A",end=2004,prec="день",date="2004-12-13",note="Дата относится к выходу")
e("ЦАИК","Казкоммерцбанк","own",2005,"36,96% на 01.10.2005; 31,06% в 2011-м","KKKB06 KCAIC11","A",last=2015,prec="день",date="2005-10-01")
for p,d in (("Субханбердин","55,2%, с 31.07.2007 87,2%"),("Жусупова","12,8%")): e(p,"ЦАИК","own",2007,d,"KCAIC07 KCAIC11","A",last=2015,prec="день",date="2007-07-31")
# БТА
e("Астана-Холдинг","БТА Банк","own",2000,"Структуры группы: 30,73% на 01.10.2000","KBTA01","A",last=2001,prec="день",date="2000-10-01")
e("Татишев","БТА Банк","mgmt",2008,"Еркин Татишев — член совета директоров","KBTA07","A",last=2008,prec="день",date="2008-01-01")
fix("Аблязов","БТА Банк","mgmt",sources=["VED10","KBTA07"],reliability="A")
# Каспийский, Евразийский, ММГ
e("Ю. Цхай","Банк Каспийский / Kaspi","mgmt",2002,"Председатель совета директоров","KCSB04 SPT","A",end=2006,sb=EV)
fix("Вяч. Ким","Банк Каспийский / Kaspi","own",sources=["FVK","KCSB11","KCSB04"],reliability="A",fact="Акционер с 2002 года; 5,85% на 01.04.2004; 49% холдинга-владельца в 2011-м",note="В отчёте 2004 года указан «Ким В.К.»; акционером с 2002 года назван Вячеслав Константинович в меморандуме 2011 года")
fix("Ибрагимовы","Евразийский банк","own",sources=["F13","FIBR","KEUB15"],reliability="A")
for p in ("Машкевич","Шодиев"): e(p,"Евразийский банк","own",2015,"33,33% компании — единственного акционера на 01.03.2015","KEUB15","A",last=2015,prec="день",date="2015-03-01")
fix("Сарсеновы","Мангистаумунайгаз","mgmt",sources=["KMMG99","WSAR","FHEL","FSAR"],reliability="A",note="Госпакет Central Asia Petroleum получила в мае 1997 года. Протокол 1999 года: Сарсенов — глава совета Central Asia Petroleum и член совета «Мангистаумунайгаза»")
# перерыв в работе подтверждён: один интервал разбит на два
fix("Абулгазины","Каспийская ПФГ","mgmt",end=2004,end_status="confirmed",last_confirmed=2003,note="Перерыв 2004–2007: работа в «КазМунайГазе»")
e("Абулгазины","Каспийская ПФГ","mgmt",2007,"Данияр Абулгазин — второй период работы","PRABU INABU","B",end=2008,sb=EV)
# закупки 2017 года
for p,o,f in (("Рахимбаев","Самрук-Қазына","52,1 млрд ₸ вместе с заказами Атырау и Астаны"),("Т. Кулибаев","КТЖ","36,9 млрд ₸, ремонт путей и топливо"),("Я. Цхай","КазМунайГаз","26,7 млрд ₸ вместе с партнёром, бурение для дочерних компаний"),("Беловичи","Акимат Алматы","19,23 млрд ₸, дороги"),("Лаврентьев","Астана LRT","13,9 млрд ₸ вместе с Ю. Цхаем, автобусы"),("Ю. Цхай","Астана LRT","13,9 млрд ₸ вместе с А. Лаврентьевым, автобусы")):
    e(p,o,"procure",2017,f,"FGZ18","B",end=2017,sb=EV)
fix("Муталип","КТЖ","procure",note="Сумма по данным СМИ. В 2017 году Integra принадлежала другим лицам (Forbes, 2018)")
HYP[:] = [h for h in HYP if not h[0].startswith("Абулгазин и Вячеслав Ким")]
HYP += [("Абулгазин и Вячеслав Ким — одноклассники","Один год выпуска (1986) установлен. Списков классов нет.","INF13 DBVK","год выпуска учтён, одноклассники — нет"),
("Все 15 участников фонда РФМШ — друзья между собой","Каниев называет их своими друзьями-выпускниками. Попарных свидетельств нет.","FKAN","не включено")]

# ===================== ЭТАП 3 (17.12.2026) =====================
SRC.update({
"W90":("Досье: вспомнить всех — Марченко, Келимбетов и Субханбердин","Forbes Kazakhstan","2025-02","secondary","https://forbes.kz/articles/vspomnit-vseh-gde-seychas-marchenko-kelimbetov-i-subhanberdin",""),
"WSEM":("Daulet Sembaev","Wikipedia","","secondary","https://en.wikipedia.org/wiki/Daulet_Sembaev","карточка с датами должностей"),
"WSK":("Самрук-Казына: председатели правления","Википедия","2026-12","secondary","https://ru.wikipedia.org/wiki/%D0%A1%D0%B0%D0%BC%D1%80%D1%83%D0%BA-%D0%9A%D0%B0%D0%B7%D1%8B%D0%BD%D0%B0",""),
"ULSK":("Руководство «Самрук-Қазына»","Ulysmedia","2026-11","secondary","https://ulysmedia.kz/analitika/84745-kto-upravliaet-natsionalnym-bogatstvom-kazakhstana-rukovodstvo-samruk-kazyna-ego-dokhody-i-effektivnost/",""),
"WKAP":("Казатомпром: руководители","Википедия","2026-12","secondary","https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D0%B7%D0%B0%D1%82%D0%BE%D0%BC%D0%BF%D1%80%D0%BE%D0%BC",""),
"WJAM":("Erulan Jamaubaev","Wikipedia","","secondary","https://en.wikipedia.org/wiki/Erulan_Jamaubaev",""),
"FCHU":("Ремонт во время пожара: Алмас Чукин","Forbes Kazakhstan","2023-11","testimony","https://forbes.kz/articles/remont_vo_vremya_pojara",""),
"FGEL":("Кому принадлежит ТОО «Гелиос»","Forbes Kazakhstan","2013-07","secondary","https://forbes.kz/articles/komu_prinadlejit_too_gelios",""),
"NURV":("Какие вузы окончили казахстанские олигархи","NUR.KZ","","secondary","https://www.nur.kz/society/266275-kakie-vuzy-okonchili-kazahstanskie-oligarhi/",""),
"ULKM":("Кем были управленцы «Казахмыса»","Ulysmedia","2024-10","secondary","https://ulysmedia.kz/analitika/39979-tramplin-v-forbes-kem-byli-upravlentsy-kazakhmysa-do-popadaniia-v-spiski-samykh-vliiatelnykh-i-bogatykh/",""),
"EXBO":("Что скрывают о себе богатые люди в Казахстане","Exclusive.kz","","secondary","https://exclusive.kz/expertiza-obshhestvo-125351/",""),
"MATR":("В каких школах учились казахстанские чиновники","Матрица.kz / BNews","2014","secondary","https://matritca.kz/old/news/13177-v-kakih-shkolah-uchilis-kazahstanskie-chinovniki-i-znamenitosti.html","год публикации установлен по должностям в тексте"),
"P17":("Портрет элиты Казахстана: какие регионы рулят страной","365info.kz","2017-11-01","secondary","https://365info.kz/2017/11/portret-elity-kazahstana-kakie-regiony-rulyat-stranoj","около 300 политических госслужащих"),
"P17B":("Где учиться, чтобы попасть в элиту?","365info.kz","2017-01","secondary","https://365info.kz/2017/01/gde-uchitsya-chtoby-popast-v-elitu-bolashak-ne-variant",""),
"E08":("Формула успеха: 312 биографий","Exclusive.kz","2008-03-31","secondary","https://exclusive.kz/expertiza-antresoli-11138/",""),
"RH24":("Рассказываем историю РФМШ","Digital Business","2024-06-28","secondary","https://digitalbusiness.kz/2024-06-28/programmisti-iz-70-h-rasskazivaem-istoriyu-rfmsh/",""),
"WB21":("Intergenerational Mobility around the World, WPS 9707","World Bank","2021","secondary","https://documents1.worldbank.org/curated/en/817351624329601595/pdf/Intergenerational-Mobility-around-the-World.pdf","перечень опросов: Казахстан, LiTS 2016"),
"GDIM":("Global Database on Intergenerational Mobility","World Bank","2018","primary","https://datacatalog1.worldbank.org/search/dataset/0050771/Global-Database-on-Intergenerational-Mobility","образование, когорты 1940–1989"),
"LITS3":("Policy Research Working Paper 11056","World Bank","2025","secondary","https://documents1.worldbank.org/curated/en/099349002052523248/pdf/IDU-d4df55c2-5960-478e-98d8-9aa354a55769.pdf","раунды LiTS 2010, 2016, 2022–2023"),
"CUM":("The political elite in Kazakhstan since independence (1991–1998)","S. Cummings, диссертация LSE","1999","secondary","https://www.semanticscholar.org/paper/The-political-elite-in-Kazakhstan-since-(1991-1998)-Cummings/48a7febebedff96515bd8298b5b7535492731d77","аннотация"),
})
_n("person","Фельд|совладелец Meridian Capital, №10 в 2013; Розинов|«Иволга-Холдинг», №12 в 2013; Н. Бизаков|№16 в 2013, №37 в 2020; Тлеубаев|зерновой бизнес, №20 в 2013; Молдабеков|«Казэкспортастык», №22 в 2013; Бекшенов|девелопмент, №25 в 2013; Жумашов|Capital Partners, №29 в 2013; Апсалямов|металлы, №37 в 2013; Даутов|финансы, №38 в 2013; И. Школьник|Орский НПЗ, №44 в 2013; Сафин|нефть, №49 в 2013; Балушкин|«Азия Авто», №50 в 2013; Боранбаев|№10 в 2020, №14 в 2021; Владислав Ким|акционер KAZ Minerals, №23 в 2020; Я. Клебанов|№41 в 2020; Павлов|бывший министр финансов, банковский и горный менеджер; Сембаев|глава Нацбанка 1993–1996, позже в совете Казкома; Жандосов|глава Нацбанка с 1996; Абуов|президент «Фирмы АЛМЭКС»; Сыргабекова|глава Народного банка в 2004; Чукин|финансист; Святов|банкир; Мухамбетов|банкир; Исатаев|глава АТФ Банка; Игорь Ким|глава Банка Каспийский в 2004; Гинатулин|менеджер Central Asia Petroleum и ПНХЗ; Келимбетов|глава «Самрук-Казыны» 2008–2011; Шукеев|глава «Самрук-Казыны» 2011–2017; Саткалиев|глава «Самрук-Казыны» 2021–2023; Жакупов|глава «Самрук-Казыны» 2023–2026; Касымбек|глава «Самрук-Казыны» с ноября 2026; Джакишев|глава Казатомпрома; В. Школьник|глава Казатомпрома 2009–2014; Шаяхметов|глава Казатомпрома 1996–1998; Касабеков|глава Казатомпрома 2001–2002; Жамаубаев|министр финансов 2020–2024; Султанов|министр финансов; Сагадиев|экс-министр; Кожамжаров|экс-глава антикоррупционной службы")
EXTRA["Джаксыбековы"]=("person","семья, №19 в 2013"); EXTRA["Куанышевы"]=("person","семья, №24 в 2013")
_n("company","Visor; Цеснабанк; Circle Maritime; Capital Partners; Азия Авто; Иволга-Холдинг; Homebroker")
_n("school","КазГУ; Нархоз; МГУ; КазПТИ; ААСИ; Энергоинститут")
_n("association","KAZENERGY; Федерация бокса")
# --- E047, E058, E059 и такая же ошибка в E281: дата выхода стояла в поле даты начала
for _e in EDGES: _e.setdefault("end_date","")
fix("Сатыбалды","Банк Каспийский / Kaspi","own",start_basis="first_evidence",event_date="",end_date="2018-10-01",precision="день",note="Когда доля возникла, неизвестно: первое наблюдение — 8,94% на конец 2015 года")
for p in ("Д. Назарбаева","Н. Алиев"): fix(p,"Нурбанк","own",fact="Статус крупного участника с 2007 года",start_basis="event",event_date="2007",end_date="2010-05-14",precision="год",note="Точный день получения статуса в документе не указан (с. 4). Доля не раскрыта")
fix("Алшинбаев","Казкоммерцбанк","mgmt",event_date="",end_date="2004-12-13",start_basis="first_evidence",note="Дата вступления в совет неизвестна")
# --- последний год не может быть позже публикации источника
fix("Вяч. Ким","Банк Каспийский / Kaspi","own",sources=["FVK","KCSB11","KCSB04","F26"])
fix("Ломтадзе","Банк Каспийский / Kaspi","own",sources=["KSPI18","F21"],fact="7,88% на 01.10.2018; в рейтинге 2021 года №3")
fix("Софья Сарсенова","Нурбанк","own",sources=["KNB","FSAR"])
for p in ("Идрисов","Аблазимов"): fix(p,"Bank RBK","own",sources=["F15","FRBK"])
fix("Вл. Ким","Kazakhmys PLC","mgmt",sources=["KZMH","KKZ06","WKAZ"]); fix("Вл. Ким","Kazakhmys PLC","own",sources=["KKZ06","HK11","KKZ13","WKAZ"]); fix("Новачук","Kazakhmys PLC","own",sources=["KKZ06","HK11","WKAZ"]); fix("Огай","Kazakhmys PLC","own",sources=["HK11","KKZ13","WKAZ"])
for p in ("Каниев","Пак"): fix(p,"Lancaster Group","own",sources=["INDO","KURTO","F13","F21"],last_confirmed=2024)
fix("Каниев","Lancaster Group","own",sources=["INDO","KURTO","F13","F21","LANS","KURLG"],last_confirmed=2026)
fix("Мангистаумунайгаз","Halyk Bank","priv",sources=["KH01","KH04"],last_confirmed=2001,note="К 01.04.2004 среди акционеров от 5% не значится. Точная дата выхода неизвестна. По czhr.kz пакет перепродан уже в декабре 2001 года")
fix("Субханбердин","Казкоммерцбанк","own",sources=["FKKB","KKKB06","IFRAK"],last_confirmed=2015,end=None,end_status="unknown")
fix("Жусупова","Казкоммерцбанк","mgmt",sources=["KKKB06","KCAIC11","IFRAK"],last_confirmed=2015)
for p in ("Субханбердин","Жусупова"): fix(p,"ЦАИК","own",sources=["KCAIC07","KCAIC11","IFRAK"])
fix("ЦАИК","Казкоммерцбанк","own",sources=["KKKB06","KCAIC11","IFRAK"])
# --- бывшие участники рейтинга и их активы
e("Фельд","Meridian Capital","own",2002,"Акционер по документам Appleby; совладелец в рейтинге 2013 года","OCC F13","B",last=2013,sb=EV)
e("Алшинбаев","Meridian Capital","own",2013,"Назван совладельцем в рейтинге 2013 года","F13","B",last=2013)
e("Владислав Ким","KAZ Minerals","own",2020,"2,9%","F20","B",last=2020)
for p in ("Я. Клебанов","С. Кан"): e(p,"Circle Maritime","own",2020 if p=="Я. Клебанов" else 2013,"Совладелец" if p=="С. Кан" else "Главный актив","F13 F20" if p=="С. Кан" else "F20","B",last=2020)
e("Джаксыбековы","Цеснабанк","own",2013,"Семья — владелец группы «Цесна»","F13","B",last=2013)
e("Джаксыбековы","Администрация президента","office",2017,"Адильбек Джаксыбеков — руководитель администрации","P17B","B",last=2017)
e("Жумашов","Capital Partners","own",2013,"60%","F13 F20","B",last=2020); e("Балушкин","Азия Авто","own",2013,"67,9% группы","F13 F20","B",last=2020); e("Розинов","Иволга-Холдинг","own",2013,"Владелец","F13","B",last=2013); e("Даутов","Homebroker","own",2013,"Владелец","F13","B",last=2013)
# --- руководители банков и государственных компаний
e("Павлов","Halyk Bank","mgmt",2004,"Председатель совета директоров","KH04","A",last=2004,prec="день",date="2004-04-01",note="с. 17")
e("Павлов","Kazakhmys PLC","mgmt",2003,"Ранее вице-председатель совета «Казахмыса»","KH04","A",end=2004,last=2003,undated=True,role="past",note="Годы в меморандуме не прочитаны; известно только, что до апреля 2004 года")
e("Павлов","Минфин","office",2003,"Ранее министр финансов и первый зампред правительства","KH04","A",end=2004,last=2003,undated=True,role="past",note="Годы в меморандуме не прочитаны; до апреля 2004 года")
off("Сембаев","Аппарат премьера",1991,1993,"Заместитель, затем первый заместитель премьер-министра","WSEM"); off("Сембаев","Нацбанк",1993,1996,"Председатель","WSEM",date="1993-12-17")
e("Сембаев","Казкоммерцбанк","mgmt",2005,"Член совета директоров","KKKB06","A",last=2005,note="Дата вступления не прочитана")
e("Жандосов","Нацбанк","office",1996,"Председатель, сменил Сембаева","WSEM","B",last=1996,sb=EV,date="1996-01",note="Дата ухода в прочитанных источниках не указана")
e("Абуов","Halyk Bank","own",2004,"30% «Фирмы АЛМЭКС», её президент с 1999 года","KH04","A",last=2004,prec="день",date="2004-04-01")
e("Сыргабекова","Halyk Bank","mgmt",2004,"Председатель правления с января 2004 года","KH04","A",last=2004,sb=EV,prec="месяц",date="2004-01")
e("Сыргабекова","Казахойл","office",2002,"Работала в компании","KH04","A",end=2002,last=2002,undated=True,role="past",note="Годы не прочитаны; компания существовала до 2002 года")
e("Чукин","Halyk Bank","mgmt",2004,"Заместитель председателя правления","KH04 FCHU","A",last=2004); e("Чукин","Visor","mgmt",2023,"Управляющий партнёр","FCHU","B",last=2023)
e("Карибжанов","Visor","own",2001,"Основатель","TNKAR F20 F26","B",last=2026,sb=EV)
for p in ("Святов","Мухамбетов"): e(p,"АТФ Банк","career",2003,"Работал в банке до перехода в Народный банк","KH04","A",end=2004,last=2003,undated=True,role="past",note="Годы не прочитаны"); e(p,"Halyk Bank","mgmt",2004,"Заместитель председателя правления","KH04","A",last=2004)
e("Исатаев","АТФ Банк","mgmt",2003,"Председатель правления, с 15.08.2006 глава совета","KATF07","A",last=2007,sb=EV)
e("Игорь Ким","Банк Каспийский / Kaspi","mgmt",2004,"Председатель правления","KCSB04","A",last=2004)
e("Гинатулин","Мангистаумунайгаз","mgmt",1999,"Член совета директоров, исполнительный директор Central Asia Petroleum","KMMG99 FGEL","A",last=1999); e("Гинатулин","ПНХЗ","mgmt",2013,"Был гендиректором завода","FGEL","B",last=2013,undated=True,role="excluded",note="Годы не указаны, в расчёт не входит")
off("Келимбетов","Самрук-Қазына",2008,2011,"Председатель правления","WSK"); off("Шукеев","Самрук-Қазына",2011,2017,"Председатель правления","WSK ULSK"); off("Саткалиев","Самрук-Қазына",2021,2023,"Председатель правления","WSK ULSK"); off("Жакупов","Самрук-Қазына",2023,2026,"Председатель правления","WSK ULSK",date="2023-04"); off("Касымбек","Самрук-Қазына",2026,None,"Председатель правления","WSK",last=2026)
fix("А. Есимов","Самрук-Қазына","office").update(start=2017,start_basis="event",event_date="2017-12",end=2021,end_date="2021-03",end_status="confirmed",last_confirmed=2021,undated=False,sources=["WSK","ULSK","FESI"],fact="Председатель правления",note="")
off("Шаяхметов","Казатомпром",1996,1998,"Руководитель","WKAP"); off("Джакишев","Казатомпром",1998,2001,"Руководитель","WKAP"); e("Джакишев","Казатомпром","office",2002,"Руководитель, второй период","WKAP","B",end=2009,sb=EV); off("Касабеков","Казатомпром",2001,2002,"Руководитель","WKAP"); off("В. Школьник","Казатомпром",2009,2014,"Руководитель","WKAP")
e("Н. Каппаров","Казатомпром","office",2014,"Председатель правления","WKAP","B",end=2015,sb=EV)
off("Жамаубаев","Минфин",2020,2024,"Министр","WJAM",date="2020-05-18"); e("Жамаубаев","Нацбанк","office",2025,"Первый заместитель председателя","WJAM","B",last=2026,sb=EV,date="2025-02-17")
e("Султанов","Минфин","office",2014,"Министр","MATR","B",last=2014)
# --- образование
for p in ("Келимбетов","Султанов","Сагадиев","Кожамжаров"): e(p,"РФМШ","edu",1991,"Назван выпускником, год не указан","FSCH MATR" if p in("Султанов","Кожамжаров") else "FSCH","B",last=2026,sb=EV,role="cohort:?")
EDU = {"КазГУ":("Субханбердин:NURV;Д. Назарбаева:NURV;Бекшенов:NURV;Смагулов:KNUSM;Новачук:ULKM;Боранбаев:EXBO;Н. Каппаров:NURV;Сарсеновы:NURV"),"Нархоз":("Б. Утемуратов:NURV;Ракишев:NURV;Нуриева:NURV;Жамаубаев:WJAM"),"МГУ":("Т. Кулибаев:NURV;Субханбердин:NURV;Д. Назарбаева:NURV"),"КазПТИ":("Сарсеновы:NURV;Абдрахманов:PODAB"),"ААСИ":("Вл. Ким:NURV ULKM"),"Энергоинститут":("Е. Досаев:INDO NURV")}
for o,s in EDU.items():
    for x in s.split(";"):
        p,q = x.split(":"); e(p,o,"edu",1991,"Аспирантура" if (p,o) in (("Сарсеновы","КазГУ"),("Д. Назарбаева","МГУ")) else "Учёба, годы не указаны",q,"B",last=2026,sb=EV,role="cohort:?",note="Рашит Сарсенов" if p=="Сарсеновы" else "")
EDU_OTHER = [("Байсеитов","Московский финансовый институт","NURV"),("Идрисов","Усть-Каменогорский СДИ, филиал в Алма-Ате","NURV"),("Д. Кулибаева","ГИТИС; КИМЭП","NURV"),("Н. Алиев","КазНПУ им. Абая; вузы США и Австрии","NURV"),("Розинов","Костанайский сельхозинститут","NURV"),("Рахимбаев","Целиноградский ИСИ","NURV FBI"),("Исабаев","Целиноградский ИСИ","FBI"),("Омаров","Целиноградский ИСИ","FBI"),("Есенов","Евразийский институт рынка; MBA в Лондоне","NURV"),("Огай","КазГАУ","ULKM"),("Карибжанов","МГИМО","TNKAR"),("Абулгазины","Высшая школа КГБ; КазНТУ","INF13"),("Вяч. Ким","вуз не установлен; РФМШ","DBVK")]
# --- профессиональные объединения
e("Т. Кулибаев","KAZENERGY","alumni",2013,"Глава ассоциации","NURV","B",last=2013,undated=True,note="Дата статьи неизвестна")
e("Абулгазины","Федерация бокса","alumni",2009,"Данияр Абулгазин — исполнительный директор, вице-президент","INF13","B",last=2013,sb=EV)
HYP += [("Кулибаев и Абулгазин вместе руководили федерацией бокса","Для Абулгазина источник есть, для Кулибаева в прочитанных источниках подтверждения нет.","INF13","не включено"),
("Бизаков Н.С. из Народного банка — тот же Нурлан Бизаков, что в рейтинге 2013 года","Совпадают фамилия и имя, тождество документом не подтверждено.","KH04 F13","не объединено"),
("Игорь Школьник — родственник Владимира Школьника","Источник не найден.","F13 WKAP","не включено")]
# --- передача активов: продавец -> покупатель (None — неизвестен или вне реестра)
TRANSFERS = [
("Мангистаумунайгаз",None,"Central Asia Petroleum","1997-05","госпакет","OILR"),
("БТА Банк","Минфин","Астана-Холдинг","1998-03","100% консорциуму","KBTA01"),
("Halyk Bank","Минфин","Мангистаумунайгаз","2001-11-20","33,33% консорциуму","KH01"),
("Банк Каспийский / Kaspi","Ю. Цхай","Baring Vostok","2006-12","доля не раскрыта","SPT KCSB11"),
("АТФ Банк","Б. Утемуратов","UniCredit","2007","контроль","FATF"),
("АТФ Банк","А. Утемуратов","UniCredit","2007","9,6%","KATF07 FATF"),
("АТФ Банк","UniCredit","Есенов","2013","контроль","FATF F13"),
("Мангистаумунайгаз","Сарсеновы","КазМунайГаз","2009","контроль","FSAR"),
("Нурбанк","Д. Назарбаева","Софья Сарсенова","2010-05-14","вместе с Н. Алиевым, 69,3%","KNB"),
("Нурбанк","Н. Алиев","Софья Сарсенова","2010-05-14","вместе с Д. Назарбаевой, 69,3%","KNB"),
("Нурбанк","Софья Сарсенова","Сарсеновы","2016-04","84,45%","FSAR"),
("KazPetroDrilling","Ракишев","Я. Цхай","2012","контроль, покупатель — Dostar Oil Service","FRAK"),
("ERG / ENRC","Kazakhmys PLC","Ибрагимовы","2013-11","пакет ENRC, вместе с партнёрами","KKZ13"),
("БТА Банк","Самрук-Қазына","Казкоммерцбанк","2014-07-04","46,5%","FSUB"),
("БТА Банк","Самрук-Қазына","Ракишев","2014-07-04","46,5%","FSUB"),
("Казкоммерцбанк","Субханбердин","Ракишев","2015","7,22% и далее","FKKB"),
("Казкоммерцбанк","Ракишев","Halyk Bank","2017-07","контроль","AIRK"),
("Magnum","Ракишев","Вяч. Ким","2017-05","30%","FVK"),
("Bank RBK","Идрисов","Вл. Ким","2017-11","смена единственного участника","FRBK"),
("Bank RBK","Аблазимов","Вл. Ким","2017-11","смена единственного участника","FRBK"),
("Казахтелеком","Клебанов","Сатыбалды","2018","через люксембургскую структуру","AZSAT"),
("ЦАТЭК","Амирханов","Клебанов","2018-08","часть 31%","CAP18"),
("ЦАТЭК","Амирханов","С. Кан","2018-08","часть 31%","CAP18"),
("Казфосфат","Есенов","Вл. Ким","2021-05-25","контроль, $611,2 млн; по отчётности продавца — 21.05.2021, $612,874 млн, прямой покупатель KAZ Chemicals","FESI"),
("Казфосфат","А. Есім","Вл. Ким","2021-05-25","контроль, $611,2 млн; по отчётности продавца — 21.05.2021, $612,874 млн, прямой покупатель KAZ Chemicals","FESI"),
("Allur","Ю. Цхай","Лаврентьев","2023","16,52%, март; через Space Leader Corporation (75% у Лаврентьева, 25% у Ю. Цхая)","FLAV"),
("Казахтелеком","Есенов","Артыкбаев","2024-12","9,19%","KURKT"),
("ASTEL","Абдрахманов","Турлов","2025-04-30","100%, вместе с другими продавцами; купила Freedom Telecom, дочерняя фирма Freedom Holding, $22,643 млн","FAST"),
("Jusan / Alatau City Bank","Есенов","Вяч. Ким","2025-07","100%","KAPAC"),
("Unit Telecom","Н. Алиев","Есенов","2025-08","51%","F26"),
("Bank Kassa Nova","Б. Утемуратов","Турлов","2020-12-28","100%, $52,9 млн деньгами; прямой покупатель — Freedom Holding, где у Турлова около 70%","SEC8K20 KURKN"),
("Unit Telecom","Есенов","Турлов","2026-08-03","51%, вместе со вторым владельцем, у которого было 49%; цена не раскрыта","FTTK KURTK"),
("Меломан-Марвин","Дериглазов","Итемгенов","2025","компания","F26"),
("Kcell (KC Holding)","Есенов","Вяч. Ким","2025-10","14,87% Kcell","F26"),
("Корпорация Казахмыс","Вл. Ким","Артыкбаев","2025-12-05","вместе с Огаем, 99,9%","KAPKC"),
("Корпорация Казахмыс","Огай","Артыкбаев","2025-12-05","вместе с Вл. Кимом, 99,9%","KAPKC"),
("Kcell (KC Holding)","Вяч. Ким","Артыкбаев","2026-04","14,87% Kcell","F26"),
("Казахтелеком","Артыкбаев","Самрук-Қазына","2026-09","9,19%","NBKT"),
]
# --- годы рождения и создания: окно, когда узел мог иметь связи (неизвестные оставлены открытыми)
BORN = {"Вяч. Ким":1969,"Абулгазины":1969,"Субханбердин":1964,"Жусупова":1962,"Смагулов":1965,"Аблязов":1963,"Татишев":1976,"Ержан Татишев":1967,"Н. Каппаров":1970,"Каниев":1970,"Вл. Ким":1960,"Б. Утемуратов":1957,"Ракишев":1979,"Карибжанов":1971,"Амирханов":1967,"С. Кан":1968,"Клебанов":1963,"Турлов":1987}
FOUNDED = {"АТФ Банк":1995,"Казкоммерцбанк":1991,"БТА Банк":1997,"Астана-Холдинг":1991,"Lancaster Group":2003,"ЦАТЭК":1997,"KAZ Minerals":2014,"Корпорация Казахмыс":2014,"ASTEL":1993,"BI Group":1995,"Фонд выпускников РФМШ":1999,"Эндаумент РФМШ":2017,"Самрук-Қазына":2008,"КазМунайГаз":2002,"КазТрансОйл":1997,"Казахойл":1997,"Meridian Capital":2002,"Попечительский совет РФМШ":2008,"Quantum STEM":2019,"Chocofamily":2011}

# --- промежуточные свидетельства: годы внутри интервала, на которые документ прямо подтверждает связь
OBS = {("Т. Кулибаев","Halyk Bank","own"):[2013,2017],("Вяч. Ким","Банк Каспийский / Kaspi","own"):[2004,2009,2011,2013,2015,2018],("Субханбердин","Казкоммерцбанк","own"):[2005,2007,2011],("ЦАИК","Казкоммерцбанк","own"):[2007,2011,2015],
("Субханбердин","ЦАИК","own"):[2011],("Жусупова","ЦАИК","own"):[2011],("Ибрагимовы","Евразийский банк","own"):[2015],("Ю. Цхай","Банк Каспийский / Kaspi","mgmt"):[2004],("Сарсеновы","Мангистаумунайгаз","mgmt"):[1999],("Б. Утемуратов","АТФ Банк","own"):[2006,2007],
("Клебанов","ЦАТЭК","own"):[2015,2018],("С. Кан","ЦАТЭК","own"):[2015,2018],("Амирханов","ЦАТЭК","own"):[2015],("Вл. Ким","Kazakhmys PLC","own"):[2011,2013],("Новачук","Kazakhmys PLC","own"):[2011],("Аблязов","БТА Банк","mgmt"):[2008],("Идрисов","Матен Петролеум","own"):[2015]}
# проверки непрерывности: там, где документ попал внутрь предполагаемого интервала
CONTINUITY_TESTS = [
("Вяч. Ким — Kaspi, 2002–2026","подтверждена","доли указаны на 2004, 2011, 2015 и 2018 годы","KCSB04 KCSB11 KSPI19 KSPI18"),
("Субханбердин — Казкоммерцбанк, 1991–2016","подтверждена","доли указаны на 2005, 2007, 2011 и 2015 годы","KKKB06 KCAIC07 KCAIC11 FBNK"),
("Ю. Цхай — Банк Каспийский, 2002–2006","подтверждена","председатель совета в отчёте за 2003 год","KCSB04"),
("Сарсеновы — Мангистаумунайгаз, 1998–2009","подтверждена на 1999 год","протокол собрания; 2000–2008 годы не проверены","KMMG99"),
("Ибрагимовы — Евразийский банк, 2013–2026","подтверждена на 2015 год","33,33% конечного владельца","KEUB15"),
("ЦАТЭК: Клебанов и Кан, 2007–2026","подтверждена","меморандумы 2007 и 2015 годов, релиз 2018 года","KPAV CAP18"),
("Жусупова — Казкоммерцбанк, прямая доля, 1991–2013","опровергнута","на 01.10.2005 акций не имела; в 2007 году доля идёт через ЦАИК","KKKB06 KCAIC07"),
("Абулгазин — Каспийская ПФГ, 2002–2008","опровергнута","перерыв: работа в «КазМунайГазе» с 01.2004 по 10.2007","INABU PRABU"),
("Алшинбаев — Казкоммерцбанк, 1991–2013","не подтверждена","вышел из совета 13.12.2004; доля после 1991 года не найдена","KKKB06"),
]
from forbes_panel import BIRTH
for _k,_v in BIRTH.items(): BORN.setdefault(_k,_v)
# ===================== ЭТАП 4 (17.12.2026): природа связи, годы учёбы, должности =====================
SRC.update({
"AZT11":("Царскосельским лицеем Казахстана стала физматшкола Алматы","Азаттык (перепечатка Eurasianet)","2011-03-25","secondary","https://www.azattyqasia.org/a/school_zhautykov_leaver_/2349403.html",""),
"YV15":("10 влиятельных выпускников моей школы","Yvision, блог","2015-07","testimony","https://yvision.kz/post/10-vliyatelnyh-vypusknikov-moey-shkoly-523888","блог выпускника, слабый источник"),
"EH16":("5 министров — выпускников школы имени О. Жаутыкова","e-history.kz","2016","secondary","https://e-history.kz/ru/seo-materials/show/30516","год установлен по тексту: «44 года школе»"),
"FMU":("РСФМСШИ им. О. Жаутыкова: главная страница","сайт школы (ucoz)","2006","primary","https://fizmat.ucoz.kz/","год установлен по тексту: «за 34 года»"),
"FMZ":("История школы","РФМШ","","primary","https://almaty.fizmat.kz/ru/o-shkole/istoriya/","постановление от 16.10.1972"),
"WPM":("Prime Minister of Kazakhstan","Wikipedia","2026-11","secondary","https://en.wikipedia.org/wiki/Prime_Minister_of_Kazakhstan","таблица"),
"WNB":("National Bank of Kazakhstan","Wikipedia","2026-11","secondary","https://en.wikipedia.org/wiki/National_Bank_of_Kazakhstan","таблица, только годы"),
"WMF":("Ministry of Finance (Kazakhstan)","Wikipedia","2026-09","secondary","https://en.wikipedia.org/wiki/Ministry_of_Finance_(Kazakhstan)","таблица"),
"WKMG":("KazMunayGas","Wikipedia","2026-12","secondary","https://en.wikipedia.org/wiki/KazMunayGas","раздел об истории"),
"WSHU":("Umirzak Shukeyev","Wikipedia","","secondary","https://en.wikipedia.org/wiki/Umirzak_Shukeyev",""),
"WMYN":("Sauat Mynbayev","Wikipedia","","secondary","https://en.wikipedia.org/wiki/Sauat_Mynbayev",""),
"WAKA":("Главы Алма-Аты","Википедия","2025","secondary","https://ru.wikipedia.org/wiki/%D0%93%D0%BB%D0%B0%D0%B2%D1%8B_%D0%90%D0%BB%D0%BC%D0%B0-%D0%90%D1%82%D1%8B","таблица"),
"AIRA":("Аким Алматы в 2026 году","Airpress","2026-10","secondary","https://airpress.kz/regions/almaty/akim-almaty/",""),
"FN24":("Новички в топ-75","Forbes Kazakhstan","2024-05","secondary","https://forbes.kz/articles/novichki_v_top-75_kto_vpervyie_voshel_v_spisok_bogateyshih_biznesmenov_forbes_kazakhstan",""),
"FN25":("Новички рейтинга Forbes — кто они?","Forbes Kazakhstan","2025-05","secondary","https://forbes.kz/articles/novichki-reytinga-forbes-kto-oni-29d221",""),
"FN26":("Какие новые имена появились в рейтинге","Forbes Kazakhstan","2026-05","secondary","https://forbes.kz/articles/kakie-novye-imena-poyavilis-v-reytinge-bogateyshih-kazahstantsev-125e87",""),
"FV26":("Кто впервые вошёл в рейтинг самых влиятельных","Forbes Kazakhstan","2026-10","secondary","https://forbes.kz/articles/kto-vpervye-voshel-v-reyting-samyh-vliyatelnyh-biznesmenov-forbes-kazakhstan-7472cc",""),
"WABA":("Askar Baitassov","Wikipedia","","secondary","https://en.wikipedia.org/wiki/Askar_Baitassov",""),
"WRAH":("Aidyn Rakhimbaev","Wikipedia","","secondary","https://en.wikipedia.org/wiki/Aidyn_Rakhimbaev",""),
})
_n("person","Терещенко|премьер-министр 1991–1994; Кажегельдин|премьер-министр 1994–1997; Балгимбаев|глава «Казахойла», премьер-министр 1997–1999; Токаев|премьер-министр 1999–2002, президент с 2019; Д. Ахметов|премьер-министр 2003–2007; С. Ахметов|премьер-министр 2012–2014; Сагинтаев|премьер-министр 2016–2019; Мамин|премьер-министр 2019–2022; Смаилов|премьер-министр 2022–2024; Бектенов|премьер-министр с 2024; Байназаров|глава Нацбанка 1992–1993; Дамитов|глава Нацбанка 1998–1999; Марченко|глава Нацбанка 1999–2004 и 2009–2013; Сайденов|глава Нацбанка 2004–2009; Акишев|глава Нацбанка 2015–2019; Пирматов|глава Нацбанка 2022–2023; Т.М. Сулейменов|глава Нацбанка с 2023; Абдикадиров|министр финансов 1990–1992; Дербисов|министр финансов 1992–1994; Есенбаев|министр финансов 1999–2002; Дунаев|министр финансов 2004–2006; Коржова|министр финансов 2006–2007; Жамишев|министр финансов 2007–2013; Такиев|министр финансов с 2024; Солодченко|бывший глава БТА Банка; Сегалович|сооснователь Яндекса; Нуркадилов|аким Алматы 1992–1994; Кулмаханов|аким Алматы 1994–1997; Храпунов|аким Алматы 1997–2004; Байбек|аким Алматы; Д. Сатыбалды|аким Алматы с 2025")
del EXTRA["Байбек"]   # годы в прочитанных источниках не найдены
def drop(a,b,layer,start=None):
    m=fix(a,b,layer,start); m.update(role="excluded",note=(m["note"]+". " if m["note"] else "")+"Заменено точной записью на этапе 4")
def term(p,o,a,b,fact,src,da="",db="",rel="B"):
    e(p,o,"office",a,fact,src,rel,end=b,last=b or 2026,sb=EV,date=da,prec="день" if len(da)==10 else "месяц" if len(da)==7 else "год"); EDGES[-1]["end_date"]=db; EDGES[-1]["derived"]=False
PM="Аппарат премьера"; MF="Минфин"; NB="Нацбанк"
for p,a,b,c,d in (("Терещенко",1991,1994,"1991-10-16","1994-10-12"),("Кажегельдин",1994,1997,"1994-10-12","1997-10-10"),("Балгимбаев",1997,1999,"1997-10-10","1999-10-01"),("Токаев",1999,2002,"1999-10-01","2002-01-28"),("Д. Ахметов",2003,2007,"2003-06-11","2007-01-10"),("С. Ахметов",2012,2014,"2012-09-24","2014-04-02"),("Сагинтаев",2016,2019,"2016-09-08","2019-02-21"),("Мамин",2019,2022,"2019-02-21","2022-01-05"),("Смаилов",2022,2024,"2022-01-05","2024-02-05"),("Бектенов",2024,None,"2024-02-06","")): term(p,PM,a,b,"Премьер-министр","WPM",c,d)
drop("Тасмагамбетов",PM,"office"); term("Тасмагамбетов",PM,2002,2003,"Премьер-министр","WPM","2002-01-28","2003-06-11")
fix("Масимов",PM,"office",2007,event_date="2007-01-10",end_date="2012-09-24",sources=["WPM","AIRM"]); fix("Масимов",PM,"office",2014,event_date="2014-04-02",end_date="2016-09-08",sources=["WPM","AIRM"])
for p,a,b in (("Байназаров",1992,1993),("Дамитов",1998,1999),("Марченко",1999,2004),("Марченко",2009,2013),("Сайденов",2004,2009),("Келимбетов",2013,2015),("Акишев",2015,2019),("Пирматов",2022,2023),("Т.М. Сулейменов",2023,None)): term(p,NB,a,b,"Председатель","WNB")
fix("Жандосов",NB,"office",end=1998,last_confirmed=1998,end_status="confirmed",sources=["WSEM","WNB"],note="")
fix("Сембаев",NB,"office",end_date="1996-01-10",sources=["WSEM","WNB"])
for p,a,b,c,d in (("Абдикадиров",1991,1992,"","1992-11"),("Дербисов",1992,1994,"1992-11","1994-10"),("Павлов",1994,1998,"1994-10","1998-02"),("С. Мынбаев",1998,1999,"",""),("Жандосов",1999,1999,"1999-01","1999-10"),("Есенбаев",1999,2002,"","2002-01"),("Павлов",2002,2003,"2002-01","2003-06"),("Дунаев",2004,2006,"2004-04","2006-01"),("Коржова",2006,2007,"2006-01","2007-11"),("Жамишев",2007,2013,"2007-11","2013-11"),("Смаилов",2018,2020,"2018-09","2020-05"),("Такиев",2024,None,"2024-02-06","")): term(p,MF,a,b,"Министр","WMF",c,d)
drop("Павлов",MF,"office",2003); fix("Е. Досаев",MF,"office",end_date="2004-04",sources=["KAPDO","WMF"])
drop("Султанов",MF,"office"); term("Султанов",MF,2013,2018,"Министр","WMF MATR","2013-11","2018-09")
for p,a,b,c,d in (("Нуркадилов",1992,1994,"",""),("Кулмаханов",1994,1997,"1994-06","1997-06"),("Храпунов",1997,2004,"1997-06-16","2004-12-09"),("Тасмагамбетов",2004,2008,"",""),("А. Есимов",2008,2015,"2008-04-04","2015-08-09")): term(p,"Акимат Алматы",a,b,"Аким","WAKA",c,d)
term("Д. Сатыбалды","Акимат Алматы",2025,None,"Аким","AIRA","2025-05-24","")
term("Т. Кулибаев","Казахойл",1997,1999,"Вице-президент по экономике и финансам","WKMG","1997-05","1999-03")
e("Балгимбаев","Казахойл","office",1997,"Первый президент компании","WKMG","B",end=1997,sb=EV)
e("Сатыбалды","Казахойл","office",2000,"Вице-президент","WKMG","B",last=2000,sb=EV,date="2000")
term("Шукеев",PM,2007,2011,"Вице-премьер, с 2009 года первый","WSHU")
e("С. Мынбаев","Минэнерго","office",2010,"Министр нефти и газа","WMYN","B",end=2013,sb=EV,date="2010-03-12"); EDGES[-1]["end_date"]="2013-07-03"
e("Солодченко","БТА Банк","mgmt",2011,"Бывший глава банка","AZT11","B",last=2011,undated=True,role="past",note="Годы в источнике не указаны, раньше марта 2011 года")
# --- школа: подтверждённые годы выпуска; противоречие по Кулибаеву оставлено явным
GRAD = {"Т. Кулибаев":(1983,"OLKUL YV15 FMU","Источники расходятся: 1983 (НОК, блог) и 1982 (сайт школы)"),"Вяч. Ким":(1986,"DBVK FSCH",""),"Абулгазины":(1986,"INF13 FSCH",""),"Масимов":(1982,"AZT11 EH16 YV15",""),"Н. Каппаров":(1987,"YV15 FMU FSCH",""),"Е. Досаев":(1987,"LANS EH16 FMU",""),"Каниев":(1987,"LANS BBK29",""),"Келимбетов":(1986,"EH16 YV15",""),"Кожамжаров":(1983,"AZT11 YV15",""),"Султанов":(1988,"YV15 EH16","Год только по блогу"),"Джакишев":(1980,"AZT11 YV15",""),"Волож":(1981,"YV15","Год только по блогу"),"Солодченко":(1982,"AZT11",""),"Сегалович":(1981,"YV15 MATR","Год только по блогу")}
for p,(y,q,nt) in GRAD.items():
    m=[x for x in EDGES if x["source"]==p and x["target"]=="РФМШ"]
    if not m: e(p,"РФМШ","edu",1991,"","YV15","B",last=2026,sb=EV); m=[EDGES[-1]]
    m[0].update(fact=("Данияр Абулгазин: " if p=="Абулгазины" else "")+f"Выпуск {y} года",sources=q.split(),role=f"cohort:{y}",note=nt,reliability="C" if q=="YV15" else m[0]["reliability"])
BORN.update({"Масимов":1965,"Келимбетов":1969,"Султанов":1971,"Сагадиев":1966,"Е. Досаев":1970,"Терещенко":1951,"Кажегельдин":1952,"Балгимбаев":1947,"Токаев":1953,"Тасмагамбетов":1956,"Д. Ахметов":1954,"С. Ахметов":1958,"Сагинтаев":1963,"Мамин":1965,"Смаилов":1972,"Бектенов":1980,"Нуркадилов":1944,"А. Есимов":1950,"Сембаев":1935,"Жамаубаев":1974,"Ю. Цхай":1949})
# --- годы учёбы: точные, если названы; иначе оценка по году рождения; иначе неизвестно
STUDY = {("Рахимбаев","ЦИСИ"):(1990,None,"начало по источнику"),("Исабаев","ЦИСИ"):(1990,None,"начало по источнику"),("Омаров","ЦИСИ"):(1990,None,"начало по источнику"),("Абдрахманов","РФМШ"):(1978,None,"поступление по источнику"),("Абдрахманов","КазПТИ"):(None,1985,"окончание по источнику"),("Смагулов","КазГУ"):(None,1990,"окончание по источнику"),("Смагулов","Биофак КазГУ"):(None,1990,"окончание по источнику"),("Вл. Ким","ААСИ"):(None,1982,"окончание по источнику")}
STUDY_HI = {("Абдрахманов","РФМШ"):(1980,"раньше поступления в вуз, который окончен в 1985 году"),("Жунусов","РФМШ"):(1999,"выпускник к созданию фонда в 1999 году"),("Еренчинов","РФМШ"):(1999,"выпускник к созданию фонда в 1999 году"),("Ахсамбиев","РФМШ"):(1999,"выпускник к созданию фонда в 1999 году"),("Сарсеновы","КазГУ"):(1984,"оценка по возрасту Рашита Сарсенова"),("Сарсеновы","КазПТИ"):(1975,"оценка по возрасту Рашита Сарсенова")}
SCHOOLS={"РФМШ"}; FACULTY={"Биофак КазГУ"}
for x in EDGES:
    if x["layer"]!="edu": continue
    s=x["target"] in SCHOOLS; b=BORN.get(x["source"]); a,z,bs=STUDY.get((x["source"],x["target"]),(None,None,""))
    if x["role"].startswith("cohort:1"): z,bs=int(x["role"][7:]),"год выпуска по источнику"
    est=(b+16,b+18) if s and b else (b+21,b+26) if b else (None,None)
    if x["fact"]=="Аспирантура" and b: est=(b+24,b+35)
    if (x["source"],x["target"]) in STUDY_HI: est=(None,STUDY_HI[(x["source"],x["target"])][0]); bs=STUDY_HI[(x["source"],x["target"])][1]
    pub=[int(SRC[q][2][:4]) for q in x["sources"] if SRC[q][2][:4].isdigit()]
    x.update(study_from=a,study_to=z,study_basis=bs or ("оценка по году рождения" if b else "годы неизвестны"),grad_lo=z or est[0],grad_hi=z or est[1],layer="school" if s else "faculty" if x["target"] in FACULTY else "univ",
        start=max(1991,z or est[1] or (min(pub) if pub else 2026)),start_basis="fact",last_confirmed=2026,event_date="",end=None)
for x in EDGES:
    if x["layer"]=="classmate":
        if {x["source"],x["target"]}=={"Каниев","Рахимбаев"}: x.update(layer="group",fact="Одна программа OPM в Гарварде, там возникла идея Quantum")
        elif x["source"] in ("Рахимбаев","Исабаев"): x.update(layer="group",start_basis="fact",study_from=1990,note=x["note"]+". Прежний слой «одноклассники» уточнён: курс и специальность")
        else: x.update(layer="klass",start_basis="fact",study_to=1987)
    elif x["layer"]=="friend": x.update(start_basis="fact",note=(x["note"]+". " if x["note"] else "")+"Дружба названа ретроспективно, годы не указаны")
# --- браки: первое датированное свидетельство вместо условного 1991 года
_m=fix("Т. Кулибаев","Д. Кулибаева","marriage"); _m.update(start=2011,start_basis="first_evidence",event_date="",sources=["AZT11","F20","F26","FDK"],last_confirmed=2026,note="Дата брака неизвестна. 25.03.2011 Азаттык называет Кулибаева зятем Назарбаева, в 2020 и 2026 годах супругами их называет Forbes")
_m=fix("Сарсеновы","Анжела Сарсенова","marriage"); _m.update(start=2023,last_confirmed=2023,start_basis="first_evidence")
_m=fix("Каппарова","Н. Каппаров","marriage"); _m.update(start=2015,last_confirmed=2015,end=2015,start_basis="first_evidence",note="Дата брака неизвестна; брак существовал до смерти мужа в марте 2015 года")
_m=fix("Досаева","Е. Досаев","marriage"); _m.update(start=2024,last_confirmed=2026,start_basis="first_evidence",sources=["KURTO","KURLG","BESLG"],note="Дата брака неизвестна")
OBS.update({("Т. Кулибаев","Д. Кулибаева","marriage"):[2020],("Досаева","Е. Досаев","marriage"):[2025]})
# --- прекращение из-за смерти или исчезновения организации
PERSON_DEATH = {"Ержан Татишев":2004,"Н. Каппаров":2015,"Болат Назарбаев":2023,"Балгимбаев":2015,"Терещенко":2023,"Сембаев":2021,"Нуркадилов":2005}
CEASED = dict(PERSON_DEATH, **{"Казкоммерцбанк":2018,"Kazakhmys PLC":2014,"Акцепт":2003,"АТФ Банк":2021,"Казахойл":2002})
for _e in EDGES: _e.setdefault("end_date",""); _e.setdefault("derived",False)
for _e in EDGES:
    if _e["layer"] in ("kin","marriage","school","univ","faculty","klass","group","friend"): continue
    for _n in (_e["source"], _e["target"]):
        if _n in CEASED and (_e["end"] is None or _e["end"] > CEASED[_n]):
            _e["end"], _e["end_status"], _e["end_date"], _e["capped"] = CEASED[_n], "confirmed", "", True
            _e["last_confirmed"] = min(_e["last_confirmed"], CEASED[_n])
            _e["note"] = (_e["note"]+". " if _e["note"] else "") + f"Не позже {CEASED[_n]}: {_n} — смерть или прекращение организации"
for _e in EDGES:
    if _e["role"]=="past": _e["past_lo"]=max([1991]+[BORN[k]+21 for k in (_e["source"],) if k in BORN]+[FOUNDED[k] for k in (_e["target"],) if k in FOUNDED])
# ===================== ВЕРСИЯ 6: подтверждённые сделки =====================
SRC.update({
"SEC8K20":("Freedom Holding, отчёт 8-K о покупке Bank Kassa Nova","SEC","2020-12-31","primary","https://www.sec.gov/Archives/edgar/data/924805/000165495420013978/frhc-20201231.htm",""),
"SEC8K26O":("Freedom Holding, отчёт 8-K об облигациях и гарантиях","SEC","2026-10-29","primary","https://www.sec.gov/Archives/edgar/data/0000924805/000092480526000055/frhc-20261029.htm","Freedom Bank Kazakhstan назван банком группы"),
"KURKN":("Разрешение регулятора на покупку Kassa Nova","Курсив","2020-12-21","secondary","https://kz.kursiv.media/2020-12-21/fridom-finans-poluchila-razreshenie-na-pokupku-banka-kassa-nova/",""),
"FTTK":("Тимур Турлов получил контроль над «Транстелекомом»","Forbes Kazakhstan","2026-08","secondary","https://forbes.kz/articles/timur-turlov-poluchil-kontrol-nad-transtelekomom-659890",""),
"KURTK":("Телеком-рынок РК за 9 месяцев 2026 года: рост и сделки","Курсив","2026-12-15","secondary","https://kz.kursiv.media/2026-12-15/telekom-rynok-rk-za-9m-2026-goda-rost-i-sdelki-ma/",""),
"INFTK":("Турлов купил бывшую компанию Нурали Алиева: что сказали в министерстве","Informburo.kz","2026-08","secondary","https://informburo.kz/novosti/timur-turlov-kupil-byvsuiu-kompaniiu-nurali-alieva-o-sdelke-vyskazalis-v-mincifry",""),
})
EXTRA["Bank Kassa Nova"]=("company","с 2020 года в группе Freedom, теперь Freedom Bank Kazakhstan")
V6=[]
def e6(*a,**k): e(*a,**k); x=EDGES.pop(); x["end_date"]=k.get("end_date",""); x["derived"]=False; V6.append(x)
_kn="Продавцом был ForteBank, которым владеет Утемуратов; часть привилегированных акций принадлежала ему лично. Начало владения в прочитанных источниках не указано"
e6("Б. Утемуратов","Bank Kassa Nova","own",2020,"Владел банком через ForteBank и лично до продажи Freedom Holding","SEC8K20","A",end=2020,note=_kn); V6[-1].update(end_date="2020-12-28")
e6("Турлов","Bank Kassa Nova","own",2020,"Freedom Holding купил 100% банка за $52,9 млн","SEC8K20 KURKN SEC8K26O","A",last=2026,sb=EV,prec="день",date="2020-12-28")
e6("Турлов","Unit Telecom","own",2026,"Структура Турлова купила 100% Unit Telecom, которой принадлежит 75% минус одна акция «Транстелекома»","FTTK KURTK INFTK","B",last=2026,sb=EV,prec="день",date="2026-08-03",note="Покупатель — частная структура Турлова, а не Freedom Holding. Ещё 25% «Транстелекома» у КТЖ; эта доля в граф не внесена, как и при прежних владельцах")
fix("Есенов","Unit Telecom","own",end=2026,end_status="confirmed",end_date="2026-08-03",sources=["F26","FTTK"],fact="51% через Jusan Mobile, продано структуре Турлова")
# --- производные совпадения
def _derive():
    out=[]; co={}
    for x in EDGES:
        if x["layer"]=="school" and x["role"].startswith("cohort:1"): co.setdefault((x["target"],x["role"][7:]),[]).append(x)
    for (o,y),g in sorted(co.items()):
        for i,a in enumerate(g):
            for b in g[i+1:]: out.append((a,b,"parallel",1991,2026,f"{o}: оба выпускники {y} года","Одна параллель. Класс, знакомство и общение этим не доказаны"))
    L=[x for x in EDGES if x["layer"] in ("office","mgmt") and x["role"] not in ("excluded","past") and EXTRA.get(x["target"],("",))[0] in ("state","company")]
    for i,a in enumerate(L):
        for b in L[i+1:]:
            if a["target"]==b["target"] and a["source"]!=b["source"]:
                lo,hi=max(a["start"],b["start"]),min(a["last_confirmed"],b["last_confirmed"])
                if lo<=hi and not (lo==hi and (a["start"]==b["end"] or b["start"]==a["end"])): out.append((a,b,"coserv",lo,hi,f"{a['target']}: сроки пересекаются","Совпадение места и лет. Совместная работа не доказана"))
    for a,b,l,lo,hi,f,nt in out:
        EDGES.append(dict(source=a["source"],target=b["source"],layer=l,start=lo,start_basis="derived",precision="год",event_date="",end=None if l=="parallel" else hi,end_status="unknown" if l=="parallel" else "confirmed",last_confirmed=hi,fact=f,sources=sorted(set(a["sources"]+b["sources"])),reliability=max(a["reliability"],b["reliability"]),role="",undated=False,note=nt,end_date="",derived=True))
# природа связи определяет, в каких режимах времени она участвует
def nature(x):
    if x["derived"]: return "совпадение"
    if x["layer"]=="kin": return "родство"
    if x["layer"] in ("school","univ","faculty","klass") or x["start_basis"]=="fact": return "исторический факт"
    return "датированная связь"
_derive()

# брак E016: единственный источник 2015 года, позже подтверждений нет
for _e in EDGES:
    if _e["source"]=="Ракишев" and _e["target"]=="Тасмагамбетов" and _e["layer"]=="marriage": _e["last_confirmed"] = 2015
# --- постоянные номера: номера v3 сохраняются, новым записям даются следующие
import json as _j, os as _o
def _ids():
    old=_j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),"..","..","..","history","v5","edges.json"))); base=[x for x in old if not x["derived"]]; der={(x["source_label"],x["target_label"],x["fact"]):x["id"] for x in old if x["derived"]}; nxt=max(int(x["id"][1:]) for x in old); k=0
    for x in EDGES:
        if not x["derived"] and k<len(base):
            assert (base[k]["source_label"],base[k]["target_label"])==(x["source"],x["target"]),(k,x["source"],x["target"]); x["id"]=base[k]["id"]; k+=1
        else:
            x["id"]=der.pop((x["source"],x["target"],x["fact"]),None) if x["derived"] else None
            if not x["id"]: nxt+=1; x["id"]=f"E{nxt:03d}"
    return sorted(der.values())
EDGES += V6   # в конце, чтобы постоянные номера не сдвинулись
RETIRED = _ids()
