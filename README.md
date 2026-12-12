# BeBu — Sağlıklı Yaşam Uygulaması

## 1. Proje Hakkında

BeBu, Veritabanı Yönetim Sistemleri dersi kapsamında geliştirilen bir sağlıklı yaşam web uygulamasıdır.

Uygulama, kullanıcıların yemek tariflerine, egzersizlere, günlük menülere ve blog yazılarına ulaşmasını sağlar. Kullanıcılar hesap oluşturabilir, giriş yapabilir ve beğendikleri tarifleri favorilerine ekleyebilir.

Yöneticiler tarif ekleme, güncelleme, silme, arama ve listeleme işlemlerini gerçekleştirebilir.

Projenin veritabanı PostgreSQL kullanılarak oluşturulmuş, web uygulaması Python ve Flask aracılığıyla veritabanına bağlanmıştır.

## 2. Proje Ekibi

- Betül Gökbayrak - B251210074
- Hatice Büşra Arslan - B251210076

Bilgisayar Mühendisliği — 2. Sınıf  
Veritabanı Yönetim Sistemleri Dersi — 2026  
A Grubu

## 3. Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| HTML | Web sayfalarının yapısı |
| CSS | Web arayüzünün tasarımı |
| JavaScript | Kullanıcı etkileşimleri ve API istekleri |
| Python | Sunucu tarafı işlemleri ve veri aktarımı |
| Flask | Web uygulaması ve REST API |
| PostgreSQL | İlişkisel veritabanı |
| Psycopg2 | Python ve PostgreSQL bağlantısı |
| Neon | Bulut veritabanı hizmeti |
| Valentina Studio | Veritabanı yönetimi |
| Draw.io | Varlık bağıntı diyagramının oluşturulması |
| Git ve GitHub | Sürüm kontrolü ve ortak çalışma |
| Gunicorn | Yayın ortamında Flask uygulamasının çalıştırılması |
| Render | Web uygulamasının yayınlanması |

## 4. Sistem Mimarisi

Uygulama üç temel bölümden oluşmaktadır:

1. Kullanıcı arayüzü (Frontend)
2. Sunucu tarafı (Backend)
3. Veritabanı (Database)

    Kullanıcı
        |
    HTML / CSS / JavaScript
        |
    HTTPS / JSON
        |
    Flask REST API (Render)
        |
    Psycopg2 / SSL
        |
    PostgreSQL (Neon)

Kullanıcının web arayüzünde gerçekleştirdiği işlemler JavaScript üzerinden Flask API'lerine gönderilir.

Flask, gerekli kontrolleri yaptıktan sonra PostgreSQL veritabanına bağlanır ve SQL sorgularını çalıştırır. Elde edilen sonuçlar JSON biçiminde arayüze gönderilir.

Yayın ortamında Flask uygulaması Render üzerinde Gunicorn aracılığıyla çalıştırılmaktadır. Veritabanı ise Neon bulut hizmetinde bulunmaktadır.

## 5. Proje Dosya Yapısı

    saglikli_yasam/
    |
    |-- app/
    |   |-- app.py
    |   |-- db.py
    |   |-- auth.py
    |   |-- admin_tarif_iliskileri.py
    |   |
    |   |-- routes/
    |   |   |-- admin_routes.py
    |   |   |-- blog_routes.py
    |   |   |-- kullanici_routes.py
    |   |   |-- menu_routes.py
    |   |   |-- spor_routes.py
    |   |   |-- tarif_routes.py
    |   |
    |   |-- templates/
    |   |-- static/
    |       |-- css/
    |       |-- js/
    |       |-- images/
    |
    |-- database/
    |   |-- 01_schema.sql
    |   |-- 02_functions.sql
    |   |-- 03_triggers.sql
    |   |-- 04_seed_data.sql
    |
    |-- data_import/
    |   |-- db_connection.py
    |   |-- tarif_cek.py
    |   |-- egzersiz_cek.py
    |   |-- Veri hazırlama, aktarma ve kontrol dosyaları
    |
    |-- docs/
    |   |-- ER_Diyagrami.drawio
    |   |-- ER_drawio.png
    |   |-- Iliskisel_Sema.md
    |   |-- Is_Kurallari.md
    |
    |-- BeBu_ER_Diyagrami.drawio.png
    |-- KAYNAKLAR.md
    |-- requirements.txt
    |-- README.md
    |-- .gitignore

### Dosyaların Görevleri

- `app.py`: Flask uygulamasını ve sayfa yönlendirmelerini yönetir.
- `db.py`: Veritabanı bağlantılarını yönetir.
- `auth.py`: Kullanıcı yetkilerini ve güvenlik kontrollerini yönetir.
- `admin_tarif_iliskileri.py`: Tariflerin ilişkili kayıtlarını yönetir.
- `routes/`: Uygulamanın API işlemlerini içerir.
- `templates/`: HTML sayfalarını içerir.
- `static/`: CSS, JavaScript ve görsel dosyalarını içerir.
- `database/`: Veritabanını oluşturmak için gerekli SQL dosyalarını içerir.
- `data_import/`: Dış kaynaklardan veri çekme, hazırlama, aktarma ve kontrol işlemlerini içerir.
- `docs/`: ER diyagramını, ilişkisel şemayı ve iş kurallarını içerir.
- `KAYNAKLAR.md`: Projede yararlanılan kaynakları içerir.
- `requirements.txt`: Gerekli Python kütüphanelerini içerir.

## 6. Uygulamanın Özellikleri

- Tarifleri listeleme ve arama
- Kategoriye göre tarif filtreleme
- Mutfağa ve beslenme türüne göre filtreleme
- Tarif detaylarını görüntüleme
- Egzersizleri listeleme ve arama
- Spor türüne ve kas grubuna göre egzersiz filtreleme
- Tarihe göre günlük menü görüntüleme
- Blog yazılarını görüntüleme
- Kullanıcı kaydı ve giriş işlemleri
- Kullanıcı profili
- Favori tarif ekleme ve kaldırma
- Kullanıcı türüne göre yetkilendirme
- Yönetici paneli
- Tarif ekleme, silme ve güncelleme

## 7. Veritabanı

Veritabanı yönetim sistemi PostgreSQL'dir. Neon bulut hizmeti üzerinden ortak veritabanı kullanılmaktadır.

- Veritabanı adı: `saglikli_yasam`
- Şema adı: `public`
- Tablo sayısı: 26
- SQL fonksiyonu sayısı: 4
- Trigger sayısı: 4

Veritabanı; kullanıcı, tarif, spor, günlük menü, blog ve bunlarla ilişkili yardımcı tablolardan oluşmaktadır.

### Veritabanı Tabloları

| Modül | Tablolar |
|---|---|
| Kullanıcı | kullanici, uye, yonetici, favori_tarif |
| Tarif | tarif, tarif_kategorisi, mutfak, tarif_kaynak |
| Beslenme ve malzeme | beslenme_turu, tarif_beslenme, malzeme, tarif_malzeme, protein_turu, malzeme_protein |
| Spor | spor_turu, egzersiz, kas_grubu, ekipman, egzersiz_kas, egzersiz_ekipman, egzersiz_kaynak |
| Günlük menü | gunluk_menu, ogun, menu_detay |
| Blog | blog, yorum |

Tablolar arasında birincil anahtar (PK) ve yabancı anahtar (FK) ilişkileri kullanılmıştır.

Kullanıcı, üye ve yönetici tabloları arasındaki kalıtım ilişkisi PK–FK yöntemiyle gerçekleştirilmiştir.

ER diyagramında Crow's Foot gösterimi kullanılmıştır. Güncel ER diyagramı, metinsel ilişkisel şema ve iş kuralları `docs/` klasöründe bulunmaktadır.

### Veritabanı Kurulum Dosyaları

| Dosya | Görevi |
|---|---|
| 01_schema.sql | Tabloları, anahtarları ve kısıtlamaları oluşturur. |
| 02_functions.sql | Dört temel SQL fonksiyonunu oluşturur. |
| 03_triggers.sql | Dört trigger ve bunlara ait fonksiyonları oluşturur. |
| 04_seed_data.sql | Başlangıç verilerini ekler. |

Bu dosyalar boş bir PostgreSQL veritabanında yukarıdaki sırayla çalıştırılmalıdır. Mevcut ana veya sunum veritabanında kurulum dosyaları tekrar çalıştırılmamalıdır.

## 8. SQL Fonksiyonları

Uygulamada kullanılan dört temel SQL fonksiyonu:

| Fonksiyon | Görevi |
|---|---|
| kategoriye_gore_tarifler | Seçilen kategorinin tariflerini getirir. |
| spora_gore_egzersizler | Seçilen spor türünün ve doğrudan alt türlerinin egzersizlerini getirir. |
| gunun_menusu | Belirtilen tarihin menüsünü ve öğünlerini getirir. |
| favori_tarifleri_getir | Kullanıcının favori tariflerini getirir. |

Bu fonksiyonlar Flask API'leri aracılığıyla çağrılır ve sonuçları web arayüzünde gösterilir.

### Fonksiyonların Uygulamada Kullanımı

| Fonksiyon | Kullanıldığı Bölüm |
|---|---|
| kategoriye_gore_tarifler | Tarifler sayfasındaki kategori filtresi |
| spora_gore_egzersizler | Spor sayfasındaki spor türü filtresi |
| gunun_menusu | Günün menüsü sayfası |
| favori_tarifleri_getir | Kullanıcı profilindeki favori tarifler |

Dört fonksiyonun sonuçları canlı web uygulaması üzerinden kontrol edilmiş ve beklenen verilerin görüntülendiği doğrulanmıştır.

## 9. Trigger'lar

Ana veritabanında ve sunum veritabanında dört trigger tanımlanmıştır.

| Trigger | Görevi |
|---|---|
| trg_yeni_uye_kaydi | Yeni üye oluşturulduğunda üye tablosuna otomatik kayıt ekler. |
| trg_bos_yorumu_engelle | Boş veya yalnızca boşluk içeren yorumların kaydedilmesini engeller. |
| trg_spor_dongusu_engelle | Spor kategorilerindeki döngüsel ilişkileri engeller. |
| trg_uye_turu_kontrol | Üye tablosuna yalnızca üye türündeki kullanıcıların eklenmesini sağlar. |

Trigger'lar veritabanında veri bütünlüğünü korumak ve belirlenen iş kurallarının uygulanmasını sağlamak amacıyla kullanılmıştır.

Sunum veritabanındaki dört trigger'ın davranış testleri proje ekibi tarafından gerçekleştirilmiştir.

## 10. CRUD İşlemleri

Yönetici panelinde tarifler üzerinde temel veritabanı işlemleri gerçekleştirilmektedir.

| İşlem | SQL | Açıklama |
|---|---|---|
| Create | INSERT | Yeni tarif ekleme |
| Read | SELECT | Tarif listeleme ve arama |
| Update | UPDATE | Tarif güncelleme |
| Delete | DELETE | Tarif silme |

Veri değiştirme işlemlerinde kullanıcı yetkileri kontrol edilir. Hata oluşması durumunda işlemler ROLLBACK ile geri alınır.

Tarif silinirken ilgili favori, malzeme ve beslenme kayıtları da dikkate alınmaktadır. Günlük menüde kullanılan bir tarifin silinmesi engellenerek veri bütünlüğü korunmaktadır.

## 11. Yayın Ortamı

**Canlı uygulama adresi:** https://bebu-saglikli-yasam.onrender.com

## 12. Git ve GitHub Kullanımı

Proje geliştirme sürecinde Git ve GitHub kullanılarak ekip üyelerinin ortak çalışması sağlanmıştır.

Geliştirme sırasında kullanılan dallar:

- `main`: Projenin birleştirilmiş ana dalı.
- `betul-web`: Web arayüzü çalışmaları.
- `betul-sql`: Veritabanı, SQL ve dokümantasyon çalışmaları.
- `busra-veri-aktarimi`: Veri aktarımı, backend ve web entegrasyonu çalışmaları.

Ekip üyelerinin geliştirme dallarındaki çalışmaları Pull Request yöntemiyle ana dalda birleştirilmiştir.

Render yayın ortamı projenin `main` dalını kullanmaktadır.

GitHub depo adresi:

https://github.com/arslanhbusra/saglikli_yasam

## 13. Projenin Amacı ve Sonuç

Bu proje kapsamında ilişkisel veritabanı tasarımı, varlık bağıntı modeli, ilişkisel şema, tablo ilişkileri, SQL sorguları, fonksiyonlar, trigger'lar, CRUD işlemleri ve veritabanının bir web uygulamasıyla bütünleştirilmesi amaçlanmıştır.

PostgreSQL kullanılarak 26 tablodan oluşan ilişkisel bir veritabanı geliştirilmiştir. Dört SQL fonksiyonu ve dört trigger tanımlanmıştır.

Veritabanının Flask tabanlı bir web uygulamasıyla bağlantısı sağlanmış ve geliştirilen sistem Render ile Neon bulut hizmetleri kullanılarak internet ortamında çalıştırılmıştır.

Proje sayesinde veritabanı tasarımından uygulama geliştirmeye, veri aktarımından ortak sürüm kontrolüne ve web yayınlamaya kadar bir yazılım projesinin temel aşamaları uygulanmıştır.
