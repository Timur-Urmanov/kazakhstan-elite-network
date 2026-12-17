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
("Турлов покупает «Транстелеком»","Сделка на дату отсечения не подтверждена как закрытая.","F26","не включено"),
("Случай частного лица","Непроверенные сведения о частном лице.","","исключено из исследования"),
]
# --- прекращение связей из-за смерти человека или исчезновения организации (родство сохраняется как факт)
CEASED = {"Ержан Татишев":2004,"Н. Каппаров":2015,"Болат Назарбаев":2023,"Казкоммерцбанк":2018,"Kazakhmys PLC":2014,"Акцепт":2003,"АТФ Банк":2021}
for _e in EDGES:
    if _e["layer"] in ("kin","marriage","edu"): continue
    for _n in (_e["source"], _e["target"]):
        if _n in CEASED and (_e["end"] is None or _e["end"] > CEASED[_n]):
            _e["end"], _e["end_status"] = CEASED[_n], "confirmed"
            _e["last_confirmed"] = min(_e["last_confirmed"], CEASED[_n])
            _e["note"] = (_e["note"]+". " if _e["note"] else "") + f"Не позже {CEASED[_n]}: {_n} — смерть или прекращение организации"
