-- BeBu | 01, 02 ve 03 sonrasında yalnızca boş kurulumda bir kez çalıştırın.
BEGIN;
SET LOCAL standard_conforming_strings = on;

-- beslenme_turu
INSERT INTO public.beslenme_turu (beslenme_id, ad, aciklama) OVERRIDING SYSTEM VALUE VALUES (1, 'vegan', 'Hayvansal ürün içermeyen tarifler.');
INSERT INTO public.beslenme_turu (beslenme_id, ad, aciklama) OVERRIDING SYSTEM VALUE VALUES (2, 'vejetaryen', 'Et ve balık içermeyen tarifler.');
INSERT INTO public.beslenme_turu (beslenme_id, ad, aciklama) OVERRIDING SYSTEM VALUE VALUES (3, 'glutensiz', 'Gluten içermeyen tarifler.');
INSERT INTO public.beslenme_turu (beslenme_id, ad, aciklama) OVERRIDING SYSTEM VALUE VALUES (4, 'laktozsuz', 'Laktoz içermeyen tarifler.');

-- spor_turu
INSERT INTO public.spor_turu (spor_id, ad, ust_spor_id) OVERRIDING SYSTEM VALUE VALUES (1, 'kardiyo', NULL);
INSERT INTO public.spor_turu (spor_id, ad, ust_spor_id) OVERRIDING SYSTEM VALUE VALUES (2, 'kuvvet antrenmanı', NULL);
INSERT INTO public.spor_turu (spor_id, ad, ust_spor_id) OVERRIDING SYSTEM VALUE VALUES (3, 'esneklik', NULL);
INSERT INTO public.spor_turu (spor_id, ad, ust_spor_id) OVERRIDING SYSTEM VALUE VALUES (4, 'esneme', 3);
INSERT INTO public.spor_turu (spor_id, ad, ust_spor_id) OVERRIDING SYSTEM VALUE VALUES (5, 'ağırlık antrenmanı', 2);
INSERT INTO public.spor_turu (spor_id, ad, ust_spor_id) OVERRIDING SYSTEM VALUE VALUES (6, 'yüzme', 1);
INSERT INTO public.spor_turu (spor_id, ad, ust_spor_id) OVERRIDING SYSTEM VALUE VALUES (7, 'yürüyüş', 1);
INSERT INTO public.spor_turu (spor_id, ad, ust_spor_id) OVERRIDING SYSTEM VALUE VALUES (8, 'pilates', 3);
INSERT INTO public.spor_turu (spor_id, ad, ust_spor_id) OVERRIDING SYSTEM VALUE VALUES (9, 'vücut ağırlığı antrenmanı', 2);
INSERT INTO public.spor_turu (spor_id, ad, ust_spor_id) OVERRIDING SYSTEM VALUE VALUES (10, 'yoga', 3);
INSERT INTO public.spor_turu (spor_id, ad, ust_spor_id) OVERRIDING SYSTEM VALUE VALUES (11, 'bisiklet', 1);
INSERT INTO public.spor_turu (spor_id, ad, ust_spor_id) OVERRIDING SYSTEM VALUE VALUES (12, 'koşu', 1);

-- egzersiz
INSERT INTO public.egzersiz (egzersiz_id, spor_id, ad, aciklama) OVERRIDING SYSTEM VALUE VALUES (12, 7, 'yürüyüş', 'günlük yaşamda yapılabilen bir hareket etkinliği.');
INSERT INTO public.egzersiz (egzersiz_id, spor_id, ad, aciklama) OVERRIDING SYSTEM VALUE VALUES (13, 11, 'bisiklet', 'açık veya kapalı alanda yapılabilen spor türü.');
INSERT INTO public.egzersiz (egzersiz_id, spor_id, ad, aciklama) OVERRIDING SYSTEM VALUE VALUES (14, 9, 'squat', 'alt vücut kaslarını çalıştıran egzersiz.');
INSERT INTO public.egzersiz (egzersiz_id, spor_id, ad, aciklama) OVERRIDING SYSTEM VALUE VALUES (15, 9, 'şınav', 'üst vücut kaslarının kullanıldığı egzersiz.');
INSERT INTO public.egzersiz (egzersiz_id, spor_id, ad, aciklama) OVERRIDING SYSTEM VALUE VALUES (16, 9, 'plank', 'merkez bölge kaslarının kullanıldığı egzersiz.');
INSERT INTO public.egzersiz (egzersiz_id, spor_id, ad, aciklama) OVERRIDING SYSTEM VALUE VALUES (17, 10, 'yoga', 'hareket, denge ve nefes farkındalığını birleştiren etkinlik.');
INSERT INTO public.egzersiz (egzersiz_id, spor_id, ad, aciklama) OVERRIDING SYSTEM VALUE VALUES (18, 8, 'pilates', 'hareket kontrolü ve beden farkındalığına odaklanan etkinlik.');
INSERT INTO public.egzersiz (egzersiz_id, spor_id, ad, aciklama) OVERRIDING SYSTEM VALUE VALUES (19, 6, 'yüzme', 'suda gerçekleştirilen sportif etkinlik.');

-- ekipman
INSERT INTO public.ekipman (ekipman_id, ad) OVERRIDING SYSTEM VALUE VALUES (1, 'dambıl');
INSERT INTO public.ekipman (ekipman_id, ad) OVERRIDING SYSTEM VALUE VALUES (2, 'barbell');
INSERT INTO public.ekipman (ekipman_id, ad) OVERRIDING SYSTEM VALUE VALUES (3, 'direnç bandı');
INSERT INTO public.ekipman (ekipman_id, ad) OVERRIDING SYSTEM VALUE VALUES (4, 'mat');
INSERT INTO public.ekipman (ekipman_id, ad) OVERRIDING SYSTEM VALUE VALUES (5, 'kettlebell');
INSERT INTO public.ekipman (ekipman_id, ad) OVERRIDING SYSTEM VALUE VALUES (6, 'bench');
INSERT INTO public.ekipman (ekipman_id, ad) OVERRIDING SYSTEM VALUE VALUES (7, 'barfiks demiri');
INSERT INTO public.ekipman (ekipman_id, ad) OVERRIDING SYSTEM VALUE VALUES (8, 'pilates topu');
INSERT INTO public.ekipman (ekipman_id, ad) OVERRIDING SYSTEM VALUE VALUES (9, 'kablo makinesi');

-- egzersiz_ekipman
-- Aktarımda kayıt yok.

-- kas_grubu
INSERT INTO public.kas_grubu (kas_id, ad) OVERRIDING SYSTEM VALUE VALUES (1, 'göğüs');
INSERT INTO public.kas_grubu (kas_id, ad) OVERRIDING SYSTEM VALUE VALUES (2, 'sırt');
INSERT INTO public.kas_grubu (kas_id, ad) OVERRIDING SYSTEM VALUE VALUES (3, 'omuz');
INSERT INTO public.kas_grubu (kas_id, ad) OVERRIDING SYSTEM VALUE VALUES (4, 'ön kol');
INSERT INTO public.kas_grubu (kas_id, ad) OVERRIDING SYSTEM VALUE VALUES (5, 'arka kol');
INSERT INTO public.kas_grubu (kas_id, ad) OVERRIDING SYSTEM VALUE VALUES (6, 'karın');
INSERT INTO public.kas_grubu (kas_id, ad) OVERRIDING SYSTEM VALUE VALUES (7, 'bacak');
INSERT INTO public.kas_grubu (kas_id, ad) OVERRIDING SYSTEM VALUE VALUES (8, 'kalça');
INSERT INTO public.kas_grubu (kas_id, ad) OVERRIDING SYSTEM VALUE VALUES (9, 'baldır');
INSERT INTO public.kas_grubu (kas_id, ad) OVERRIDING SYSTEM VALUE VALUES (11, 'kol');

-- egzersiz_kas
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (12, 7);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (12, 8);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (13, 7);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (13, 8);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (14, 7);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (14, 8);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (15, 1);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (15, 11);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (15, 3);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (16, 6);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (16, 3);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (17, 2);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (17, 6);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (17, 7);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (18, 6);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (18, 2);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (19, 11);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (19, 3);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (19, 2);
INSERT INTO public.egzersiz_kas (egzersiz_id, kas_id) VALUES (19, 7);

-- egzersiz_kaynak
INSERT INTO public.egzersiz_kaynak (id, egzersiz_id, kaynak, kaynak_id, kaynak_url, lisans, yazar, yazar_gecmisi, ekipman_durumu) OVERRIDING SYSTEM VALUE VALUES (9, 12, 'bebu_web', '1', NULL, NULL, NULL, NULL, 'belirtilmemiş');
INSERT INTO public.egzersiz_kaynak (id, egzersiz_id, kaynak, kaynak_id, kaynak_url, lisans, yazar, yazar_gecmisi, ekipman_durumu) OVERRIDING SYSTEM VALUE VALUES (10, 13, 'bebu_web', '2', NULL, NULL, NULL, NULL, 'belirtilmemiş');
INSERT INTO public.egzersiz_kaynak (id, egzersiz_id, kaynak, kaynak_id, kaynak_url, lisans, yazar, yazar_gecmisi, ekipman_durumu) OVERRIDING SYSTEM VALUE VALUES (11, 14, 'bebu_web', '3', NULL, NULL, NULL, NULL, 'belirtilmemiş');
INSERT INTO public.egzersiz_kaynak (id, egzersiz_id, kaynak, kaynak_id, kaynak_url, lisans, yazar, yazar_gecmisi, ekipman_durumu) OVERRIDING SYSTEM VALUE VALUES (12, 15, 'bebu_web', '4', NULL, NULL, NULL, NULL, 'belirtilmemiş');
INSERT INTO public.egzersiz_kaynak (id, egzersiz_id, kaynak, kaynak_id, kaynak_url, lisans, yazar, yazar_gecmisi, ekipman_durumu) OVERRIDING SYSTEM VALUE VALUES (13, 16, 'bebu_web', '5', NULL, NULL, NULL, NULL, 'belirtilmemiş');
INSERT INTO public.egzersiz_kaynak (id, egzersiz_id, kaynak, kaynak_id, kaynak_url, lisans, yazar, yazar_gecmisi, ekipman_durumu) OVERRIDING SYSTEM VALUE VALUES (14, 17, 'bebu_web', '6', NULL, NULL, NULL, NULL, 'belirtilmemiş');
INSERT INTO public.egzersiz_kaynak (id, egzersiz_id, kaynak, kaynak_id, kaynak_url, lisans, yazar, yazar_gecmisi, ekipman_durumu) OVERRIDING SYSTEM VALUE VALUES (15, 18, 'bebu_web', '7', NULL, NULL, NULL, NULL, 'belirtilmemiş');
INSERT INTO public.egzersiz_kaynak (id, egzersiz_id, kaynak, kaynak_id, kaynak_url, lisans, yazar, yazar_gecmisi, ekipman_durumu) OVERRIDING SYSTEM VALUE VALUES (16, 19, 'bebu_web', '8', NULL, NULL, NULL, NULL, 'belirtilmemiş');

-- malzeme
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (22, 'kırmızı mercimek');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (23, 'soğan');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (24, 'havuç');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (25, 'zeytinyağı');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (26, 'su');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (27, 'domates');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (28, 'salatalık');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (29, 'beyaz peynir');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (30, 'limon');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (31, 'yulaf');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (32, 'süt');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (33, 'muz');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (34, 'çilek');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (35, 'makarna');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (36, 'kabak');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (37, 'kırmızı biber');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (38, 'vejetaryen peynir');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (39, 'haşlanmış nohut');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (40, 'maydanoz');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (41, 'yumurta');
INSERT INTO public.malzeme (malzeme_id, ad) OVERRIDING SYSTEM VALUE VALUES (42, 'un');

-- protein_turu
INSERT INTO public.protein_turu (protein_id, ad) OVERRIDING SYSTEM VALUE VALUES (1, 'bitkisel');
INSERT INTO public.protein_turu (protein_id, ad) OVERRIDING SYSTEM VALUE VALUES (2, 'hayvansal');

-- malzeme_protein
INSERT INTO public.malzeme_protein (malzeme_id, protein_id) VALUES (22, 1);
INSERT INTO public.malzeme_protein (malzeme_id, protein_id) VALUES (29, 2);
INSERT INTO public.malzeme_protein (malzeme_id, protein_id) VALUES (32, 2);
INSERT INTO public.malzeme_protein (malzeme_id, protein_id) VALUES (39, 1);
INSERT INTO public.malzeme_protein (malzeme_id, protein_id) VALUES (41, 2);

-- mutfak
INSERT INTO public.mutfak (mutfak_id, ad) OVERRIDING SYSTEM VALUE VALUES (1, 'türk');
INSERT INTO public.mutfak (mutfak_id, ad) OVERRIDING SYSTEM VALUE VALUES (2, 'italyan');
INSERT INTO public.mutfak (mutfak_id, ad) OVERRIDING SYSTEM VALUE VALUES (3, 'akdeniz');
INSERT INTO public.mutfak (mutfak_id, ad) OVERRIDING SYSTEM VALUE VALUES (4, 'dünya');

-- ogun
INSERT INTO public.ogun (ogun_id, ad) OVERRIDING SYSTEM VALUE VALUES (1, 'kahvaltı');
INSERT INTO public.ogun (ogun_id, ad) OVERRIDING SYSTEM VALUE VALUES (2, 'öğle yemeği');
INSERT INTO public.ogun (ogun_id, ad) OVERRIDING SYSTEM VALUE VALUES (3, 'ara öğün');
INSERT INTO public.ogun (ogun_id, ad) OVERRIDING SYSTEM VALUE VALUES (4, 'akşam yemeği');

-- tarif_kategorisi
INSERT INTO public.tarif_kategorisi (kategori_id, kategori_adi) OVERRIDING SYSTEM VALUE VALUES (2, 'çorba');
INSERT INTO public.tarif_kategorisi (kategori_id, kategori_adi) OVERRIDING SYSTEM VALUE VALUES (1, 'kahvaltı');
INSERT INTO public.tarif_kategorisi (kategori_id, kategori_adi) OVERRIDING SYSTEM VALUE VALUES (3, 'ana yemek');
INSERT INTO public.tarif_kategorisi (kategori_id, kategori_adi) OVERRIDING SYSTEM VALUE VALUES (4, 'salata');

-- tarif
INSERT INTO public.tarif (tarif_id, tarif_adi, yapilis, kategori_id, gorsel_url, mutfak_id) OVERRIDING SYSTEM VALUE VALUES (1, 'Muzlu Yulaf Kasesi', 'Yulafı yoğurtla karıştır. Üzerine dilimlenmiş muz ekle.', 1, NULL, 4);
INSERT INTO public.tarif (tarif_id, tarif_adi, yapilis, kategori_id, gorsel_url, mutfak_id) OVERRIDING SYSTEM VALUE VALUES (3, 'mercimek çorbası', 'mercimekleri yıka.
soğanı ve havucu doğra.
sebzeleri zeytinyağında hafifçe kavur.
mercimekleri ve suyu ekle.
mercimekler yumuşayana kadar pişir.
blender ile pürüzsüz hale getir.', 2, NULL, 1);
INSERT INTO public.tarif (tarif_id, tarif_adi, yapilis, kategori_id, gorsel_url, mutfak_id) OVERRIDING SYSTEM VALUE VALUES (9, 'akdeniz salatası', 'sebzeleri yıka ve doğra.
doğranmış sebzeleri bir kaseye al.
beyaz peyniri ekle.
zeytinyağı ve limon suyu ile karıştır.', 4, NULL, 3);
INSERT INTO public.tarif (tarif_id, tarif_adi, yapilis, kategori_id, gorsel_url, mutfak_id) OVERRIDING SYSTEM VALUE VALUES (10, 'meyveli yulaf', 'sütü ve yulafı bir tencereye al.
karıştırarak yulaf yumuşayana kadar pişir.
hazırladığın karışımı bir kaseye al.
muz ve çilekleri doğrayıp üzerine ekle.', 1, NULL, 4);
INSERT INTO public.tarif (tarif_id, tarif_adi, yapilis, kategori_id, gorsel_url, mutfak_id) OVERRIDING SYSTEM VALUE VALUES (11, 'sebzeli makarna', 'makarnayı paketindeki talimata göre haşla.
sebzeleri yıka ve doğra.
sebzeleri zeytinyağında yumuşayana kadar pişir.
haşlanan makarnayı sebzelerle karıştır.
üzerine vejetaryen peyniri ekle.', 3, NULL, 2);
INSERT INTO public.tarif (tarif_id, tarif_adi, yapilis, kategori_id, gorsel_url, mutfak_id) OVERRIDING SYSTEM VALUE VALUES (12, 'nohut salatası', 'haşlanmış nohutları bir kaseye al.
sebzeleri ve maydanozu yıka.
sebzeleri doğrayıp nohutlara ekle.
zeytinyağı ve limon suyu ile karıştır.', 4, NULL, 3);
INSERT INTO public.tarif (tarif_id, tarif_adi, yapilis, kategori_id, gorsel_url, mutfak_id) OVERRIDING SYSTEM VALUE VALUES (13, 'muzlu pankek', 'muzu bir kase içerisinde ez.
yumurta ve sütü ekleyip karıştır.
unu ekleyerek pankek hamurunu hazırla.
hamuru küçük parçalar halinde tavaya dök.
iki tarafını da tamamen pişir.', 1, NULL, 4);

-- tarif_beslenme
INSERT INTO public.tarif_beslenme (tarif_id, beslenme_id) VALUES (3, 1);
INSERT INTO public.tarif_beslenme (tarif_id, beslenme_id) VALUES (3, 2);
INSERT INTO public.tarif_beslenme (tarif_id, beslenme_id) VALUES (9, 2);
INSERT INTO public.tarif_beslenme (tarif_id, beslenme_id) VALUES (10, 2);
INSERT INTO public.tarif_beslenme (tarif_id, beslenme_id) VALUES (11, 2);
INSERT INTO public.tarif_beslenme (tarif_id, beslenme_id) VALUES (12, 1);
INSERT INTO public.tarif_beslenme (tarif_id, beslenme_id) VALUES (12, 2);
INSERT INTO public.tarif_beslenme (tarif_id, beslenme_id) VALUES (13, 2);

-- tarif_kaynak
INSERT INTO public.tarif_kaynak (id, tarif_id, kaynak, kaynak_id, kaynak_url, lisans, yazar) OVERRIDING SYSTEM VALUE VALUES (7, 3, 'bebu_web', '1', NULL, NULL, NULL);
INSERT INTO public.tarif_kaynak (id, tarif_id, kaynak, kaynak_id, kaynak_url, lisans, yazar) OVERRIDING SYSTEM VALUE VALUES (8, 9, 'bebu_web', '2', NULL, NULL, NULL);
INSERT INTO public.tarif_kaynak (id, tarif_id, kaynak, kaynak_id, kaynak_url, lisans, yazar) OVERRIDING SYSTEM VALUE VALUES (9, 10, 'bebu_web', '3', NULL, NULL, NULL);
INSERT INTO public.tarif_kaynak (id, tarif_id, kaynak, kaynak_id, kaynak_url, lisans, yazar) OVERRIDING SYSTEM VALUE VALUES (10, 11, 'bebu_web', '4', NULL, NULL, NULL);
INSERT INTO public.tarif_kaynak (id, tarif_id, kaynak, kaynak_id, kaynak_url, lisans, yazar) OVERRIDING SYSTEM VALUE VALUES (11, 12, 'bebu_web', '5', NULL, NULL, NULL);
INSERT INTO public.tarif_kaynak (id, tarif_id, kaynak, kaynak_id, kaynak_url, lisans, yazar) OVERRIDING SYSTEM VALUE VALUES (12, 13, 'bebu_web', '6', NULL, NULL, NULL);

-- tarif_malzeme
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (3, 22, 1.00, 'su bardağı');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (3, 23, 1.00, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (3, 24, 1.00, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (3, 25, 1.00, 'yemek kaşığı');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (3, 26, 5.00, 'su bardağı');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (9, 27, 2.00, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (9, 28, 1.00, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (9, 29, 100.00, 'gram');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (9, 25, 1.00, 'yemek kaşığı');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (9, 30, 0.50, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (10, 31, 4.00, 'yemek kaşığı');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (10, 32, 1.00, 'su bardağı');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (10, 33, 1.00, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (10, 34, 5.00, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (11, 35, 250.00, 'gram');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (11, 36, 1.00, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (11, 37, 1.00, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (11, 27, 2.00, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (11, 25, 2.00, 'yemek kaşığı');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (11, 38, 50.00, 'gram');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (12, 39, 1.00, 'su bardağı');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (12, 27, 1.00, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (12, 28, 1.00, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (12, 40, 0.50, 'demet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (12, 25, 1.00, 'yemek kaşığı');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (12, 30, 0.50, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (13, 33, 1.00, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (13, 41, 1.00, 'adet');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (13, 42, 4.00, 'yemek kaşığı');
INSERT INTO public.tarif_malzeme (tarif_id, malzeme_id, miktar, birim) VALUES (13, 32, 3.00, 'yemek kaşığı');

-- Sonraki kayıtlar için kimlik sayaçları
SELECT pg_catalog.setval('public.beslenme_turu_beslenme_id_seq', 4, true);
SELECT pg_catalog.setval('public.egzersiz_egzersiz_id_seq', 19, true);
SELECT pg_catalog.setval('public.egzersiz_kaynak_id_seq', 16, true);
SELECT pg_catalog.setval('public.ekipman_ekipman_id_seq', 9, true);
SELECT pg_catalog.setval('public.kas_grubu_kas_id_seq', 11, true);
SELECT pg_catalog.setval('public.malzeme_malzeme_id_seq', 42, true);
SELECT pg_catalog.setval('public.mutfak_mutfak_id_seq', 4, true);
SELECT pg_catalog.setval('public.ogun_ogun_id_seq', 4, true);
SELECT pg_catalog.setval('public.protein_turu_protein_id_seq', 2, true);
SELECT pg_catalog.setval('public.spor_turu_spor_id_seq', 12, true);
SELECT pg_catalog.setval('public.tarif_kategorisi_kategori_id_seq', 4, true);
SELECT pg_catalog.setval('public.tarif_kaynak_id_seq', 12, true);
SELECT pg_catalog.setval('public.tarif_tarif_id_seq', 13, true);

-- Temsili hesaplar yalnızca ilişkileri göstermek içindir. Giriş parolaları yoktur.
-- Üye satırını trg_yeni_uye_kaydi otomatik oluşturur.
INSERT INTO public.kullanici (ad, soyad, email, sifre_hash, kullanici_turu)
VALUES ('Örnek', 'Üye', 'uye@example.invalid', '!', 'uye'),
       ('Örnek', 'Yönetici', 'yonetici@example.invalid', '!', 'yonetici');

INSERT INTO public.yonetici (kullanici_id, yetki_seviyesi)
SELECT kullanici_id, 1 FROM public.kullanici WHERE email = 'yonetici@example.invalid';

INSERT INTO public.favori_tarif (kullanici_id, tarif_id)
SELECT kullanici_id, 1 FROM public.kullanici WHERE email = 'uye@example.invalid';

INSERT INTO public.gunluk_menu (tarih, olusturan_id)
SELECT CURRENT_DATE, kullanici_id FROM public.kullanici WHERE email = 'yonetici@example.invalid';

-- Kahvaltı, öğle yemeği, ara öğün ve akşam yemeği
INSERT INTO public.menu_detay (menu_id, ogun_id, tarif_id)
SELECT m.menu_id, d.ogun_id, d.tarif_id
FROM public.gunluk_menu m
CROSS JOIN (VALUES (1,1), (2,3), (3,10), (4,11)) AS d(ogun_id, tarif_id)
WHERE m.tarih = CURRENT_DATE;

INSERT INTO public.blog (yazar_id, baslik, icerik)
SELECT kullanici_id, 'Günün menüsü', 'Bugünün menüsünde en sevdiğiniz tarif hangisi?'
FROM public.kullanici WHERE email = 'yonetici@example.invalid';

INSERT INTO public.yorum (blog_id, kullanici_id, icerik)
SELECT b.blog_id, k.kullanici_id, 'Muzlu Yulaf Kasesi tarifini favorilerime ekledim.'
FROM public.blog b CROSS JOIN public.kullanici k
WHERE b.baslik = 'Günün menüsü' AND k.email = 'uye@example.invalid';

-- Egzersiz ve ekipman ilişkileri
INSERT INTO public.egzersiz_ekipman (egzersiz_id, ekipman_id)
VALUES
    (16, 4), -- Plank - Mat
    (17, 4), -- Yoga - Mat
    (18, 4); -- Pilates - Mat

COMMIT;
