# BeBu — Metinsel ilişkisel şema

PostgreSQL · public · 26 tablo · 27 yabancı anahtar

PK birincil anahtarı, FK yabancı anahtarı, UK benzersizlik kısıtını gösterir. Aynı parantez içindeki alanlar birlikte anahtar oluşturur.

**Kalıtım.** kullanici üst türdür. uye ve yonetici alt türleri, kullanici_id alanını hem PK hem FK olarak kullanır. Diyagramdaki d, iki alt türün ayrık olması gerektiğini gösterir. Mevcut dört SQL dosyası bu kuralı her işlemde zorlamaz.

## Kullanıcı ve içerik

**kullanici** (`kullanici_id`, `ad`, `soyad`, `email`, `sifre_hash`, `kullanici_turu`)  
`UK(email)`  
`PK(kullanici_id)`

**uye** (`kullanici_id`, `kayit_tarihi`)  
`PK(kullanici_id)`  
`FK(kullanici_id) → kullanici(kullanici_id)`

**yonetici** (`kullanici_id`, `yetki_seviyesi`)  
`PK(kullanici_id)`  
`FK(kullanici_id) → kullanici(kullanici_id)`

**blog** (`blog_id`, `yazar_id`, `baslik`, `icerik`, `tarih`)  
`PK(blog_id)`  
`FK(yazar_id) → yonetici(kullanici_id)`

**yorum** (`yorum_id`, `blog_id`, `kullanici_id`, `icerik`)  
`PK(yorum_id)`  
`FK(blog_id) → blog(blog_id)`  
`FK(kullanici_id) → kullanici(kullanici_id)`

**favori_tarif** (`kullanici_id`, `tarif_id`)  
`PK(kullanici_id, tarif_id)`  
`FK(kullanici_id) → uye(kullanici_id)`  
`FK(tarif_id) → tarif(tarif_id)`

## Tarif ve beslenme

**tarif** (`tarif_id`, `tarif_adi`, `yapilis`, `kategori_id`, `gorsel_url`, `mutfak_id`)  
`PK(tarif_id)`  
`FK(kategori_id) → tarif_kategorisi(kategori_id)`  
`FK(mutfak_id) → mutfak(mutfak_id)`

**tarif_kategorisi** (`kategori_id`, `kategori_adi`)  
`UK(kategori_adi)`  
`PK(kategori_id)`

**mutfak** (`mutfak_id`, `ad`)  
`UK(ad)`  
`PK(mutfak_id)`

**tarif_kaynak** (`id`, `tarif_id`, `kaynak`, `kaynak_id`, `kaynak_url`, `lisans`, `yazar`)  
`UK(kaynak, kaynak_id)`  
`PK(id)`  
`FK(tarif_id) → tarif(tarif_id) ON DELETE CASCADE`

**beslenme_turu** (`beslenme_id`, `ad`, `aciklama`)  
`UK(ad)`  
`PK(beslenme_id)`

**tarif_beslenme** (`tarif_id`, `beslenme_id`)  
`PK(tarif_id, beslenme_id)`  
`FK(beslenme_id) → beslenme_turu(beslenme_id)`  
`FK(tarif_id) → tarif(tarif_id)`

**malzeme** (`malzeme_id`, `ad`)  
`UK(ad)`  
`PK(malzeme_id)`

**tarif_malzeme** (`tarif_id`, `malzeme_id`, `miktar`, `birim`)  
`PK(tarif_id, malzeme_id)`  
`FK(malzeme_id) → malzeme(malzeme_id)`  
`FK(tarif_id) → tarif(tarif_id)`

**protein_turu** (`protein_id`, `ad`)  
`UK(ad)`  
`PK(protein_id)`

**malzeme_protein** (`malzeme_id`, `protein_id`)  
`PK(malzeme_id, protein_id)`  
`FK(malzeme_id) → malzeme(malzeme_id)`  
`FK(protein_id) → protein_turu(protein_id)`

## Günlük menü

**gunluk_menu** (`menu_id`, `tarih`, `olusturan_id`)  
`PK(menu_id)`  
`UK(tarih)`  
`FK(olusturan_id) → yonetici(kullanici_id)`

**ogun** (`ogun_id`, `ad`)  
`UK(ad)`  
`PK(ogun_id)`

**menu_detay** (`detay_id`, `menu_id`, `ogun_id`, `tarif_id`)  
`UK(menu_id, ogun_id)`  
`PK(detay_id)`  
`FK(menu_id) → gunluk_menu(menu_id)`  
`FK(ogun_id) → ogun(ogun_id)`  
`FK(tarif_id) → tarif(tarif_id)`

## Spor ve egzersiz

**spor_turu** (`spor_id`, `ad`, `ust_spor_id`)  
`PK(spor_id)`  
`FK(ust_spor_id) → spor_turu(spor_id)`

**egzersiz** (`egzersiz_id`, `spor_id`, `ad`, `aciklama`)  
`PK(egzersiz_id)`  
`FK(spor_id) → spor_turu(spor_id)`

**egzersiz_kaynak** (`id`, `egzersiz_id`, `kaynak`, `kaynak_id`, `kaynak_url`, `lisans`, `yazar`, `yazar_gecmisi`, `ekipman_durumu`)  
`UK(kaynak, kaynak_id)`  
`PK(id)`  
`FK(egzersiz_id) → egzersiz(egzersiz_id) ON DELETE CASCADE`

**ekipman** (`ekipman_id`, `ad`)  
`UK(ad)`  
`PK(ekipman_id)`

**egzersiz_ekipman** (`egzersiz_id`, `ekipman_id`)  
`PK(egzersiz_id, ekipman_id)`  
`FK(egzersiz_id) → egzersiz(egzersiz_id)`  
`FK(ekipman_id) → ekipman(ekipman_id)`

**kas_grubu** (`kas_id`, `ad`)  
`UK(ad)`  
`PK(kas_id)`

**egzersiz_kas** (`egzersiz_id`, `kas_id`)  
`PK(egzersiz_id, kas_id)`  
`FK(egzersiz_id) → egzersiz(egzersiz_id)`  
`FK(kas_id) → kas_grubu(kas_id)`

## Ek kısıtlar

- kullanici_turu yalnızca uye veya yonetici olabilir.
- spor_turu kendi üst türü olamaz. Üst tür boş kalabilir.
- tarif_malzeme.miktar için miktar > 0 koşulu vardır.
- menu_detay tablosunda bir menünün aynı öğününe en fazla bir tarif eklenebilir.
