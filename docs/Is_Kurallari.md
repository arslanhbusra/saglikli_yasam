# BeBu iş kuralları

## Kullanıcılar ve yorumlar

- Her e-posta adresi yalnızca bir kullanıcıya aittir. Kullanıcı türü `uye` veya `yonetici` olabilir.
- Yeni bir üye oluşturulduğunda `trg_yeni_uye_kaydi` aynı kullanıcı numarasıyla üye kaydını otomatik ekler.
- `trg_uye_turu_kontrol`, üye eklenirken veya üyenin kullanıcı numarası değiştirilirken ilgili kullanıcının türünü kontrol eder. Yönetici türündeki kullanıcıyı reddeder. Bu kontrol, yönetici tablosuna yapılan eklemeleri ve kullanıcı tablosundaki tür değişikliklerini kapsamaz.
- `trg_bos_yorumu_engelle`, yorum eklenirken veya içerik güncellenirken NULL, boş ya da yalnızca boşluk karakterlerinden oluşan içerikleri reddeder.

## Tarifler ve günlük menü

- Bir üye aynı tarifi favorilerine bir kez ekleyebilir. `favori_tarif` tablosunun birincil anahtarı kullanıcı ve tarif numaralarından oluşur.
- Her tarih için en fazla bir günlük menü oluşturulabilir. Bir menüde her öğüne en fazla bir tarif atanabilir.
- Bir tarifte malzeme miktarı belirtilirse sıfırdan büyük olmalıdır.
- Uygulama, menüde kullanılan tarifin silinmesini engeller. Silinebilen bir tarifin favori bağlantılarını uygulama temizler. PostgreSQL, tarife ait kaynak kayıtlarını `ON DELETE CASCADE` ile siler.

## Spor türleri ve egzersizler

- Bir spor türü kendisinin üst kategorisi olamaz. `trg_spor_dongusu_engelle` üst kategorileri izleyerek dolaylı döngüleri de engeller. Örneğin A, B’nin üst kategorisiyse B de A’nın üst kategorisi yapılamaz.
- Bir egzersiz silindiğinde PostgreSQL ona bağlı kaynak kayıtlarını da siler.
