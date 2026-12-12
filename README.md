
# BeBu — Sağlıklı Yaşam Uygulaması

## 1. Proje Hakkında

BeBu, Veritabanı Yönetim Sistemleri dersi kapsamında
geliştirilen bir sağlıklı yaşam web uygulamasıdır.

Uygulama, kullanıcıların yemek tariflerine, egzersizlere,
günlük menülere ve blog yazılarına ulaşmasını sağlar.
Kullanıcılar hesap oluşturabilir, giriş yapabilir ve
beğendikleri tarifleri favorilerine ekleyebilir.

Yöneticiler tarif ekleme, güncelleme, silme, arama
ve listeleme işlemlerini gerçekleştirebilir.

## 2. Proje Ekibi

- Betül Gökbayrak - B251210074
- Hatice Büşra Arslan - B251210076

Bilgisayar Mühendisliği — 2. Sınıf
Veritabanı Yönetim Sistemleri Dersi — 2026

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
| Git ve GitHub | Sürüm kontrolü ve ortak çalışma |
| Gunicorn | Yayın ortamında Flask uygulamasının çalıştırılması |
| Render | Hazırlanmakta olan web yayın ortamı |

## 4. Sistem Mimarisi

Uygulama üç temel bölümden oluşmaktadır:

1. Kullanıcı arayüzü (Frontend)
2. Sunucu tarafı (Backend)
3. Veritabanı (Database)

    Kullanıcı
        |
    HTML / CSS / JavaScript
        |
    Flask REST API
        |
    Psycopg2
        |
    PostgreSQL (Neon)

Kullanıcının web arayüzünde gerçekleştirdiği işlemler
JavaScript üzerinden Flask API'lerine gönderilir.

Flask, gerekli kontrolleri yaptıktan sonra PostgreSQL
veritabanına bağlanır ve SQL sorgularını çalıştırır.
Elde edilen sonuçlar JSON biçiminde arayüze gönderilir.

## 5. Proje Dosya Yapısı

    saglikli_yasam/
    |
    |-- app/
    |   |-- app.py
    |   |-- db.py
    |   |-- auth.py
    |   |-- admin_tarif_iliskileri.py
    |   |-- routes/
    |   |-- templates/
    |   |-- static/
    |       |-- css/
    |       |-- js/
    |       |-- images/
    |
    |-- database/
    |-- data_import/
    |   |-- db_connection.py
    |   |-- tarif_cek.py
    |   |-- egzersiz_cek.py
    |
    |-- requirements.txt
    |-- README.md
    |-- .gitignore

### Dosyaların Görevleri

- app.py: Flask uygulamasını ve sayfa yönlendirmelerini yönetir.
- db.py: Veritabanı bağlantılarını yönetir.
- auth.py: Kullanıcı yetkilerini ve güvenlik kontrollerini yönetir.
- admin_tarif_iliskileri.py: Tariflerin ilişkili kayıtlarını yönetir.
- routes: API işlemlerini içerir.
- templates: HTML sayfalarını içerir.
- static: CSS, JavaScript ve görsel dosyalarını içerir.
- database: Veritabanı SQL çalışmalarının bulunduğu klasördür.
- data_import: Dış kaynaklardan veri çekme ve aktarma kodlarını içerir.
- requirements.txt: Gerekli Python kütüphanelerini içerir.

## 6. Uygulamanın Özellikleri

- Tarifleri listeleme ve arama
- Kategoriye göre tarif filtreleme
- Mutfağa ve beslenme türüne göre filtreleme
- Tarif detaylarını görüntüleme
- Egzersizleri listeleme
- Spor türüne göre egzersiz filtreleme
- Günlük menü görüntüleme
- Blog yazılarını görüntüleme
- Kullanıcı kaydı ve giriş işlemleri
- Kullanıcı profili
- Favori tarif işlemleri
- Yönetici paneli
- Tarif ekleme, silme ve güncelleme

## 7. Veritabanı

Veritabanı yönetim sistemi PostgreSQL'dir.
Neon bulut hizmeti üzerinden ortak veritabanı
kullanılmaktadır.

Veritabanı adı: saglikli_yasam

Şema adı: public

Sunum veritabanında 26 tablo bulunmaktadır.
Tablolar arasında birincil anahtar (PK) ve yabancı
anahtar (FK) ilişkileri kullanılmıştır.

Veritabanı; kullanıcı, tarif, spor, günlük menü,
blog ve bunlarla ilişkili yardımcı tablolardan oluşur.

## 8. SQL Fonksiyonları

Uygulamada kullanılan dört temel SQL fonksiyonu:

| Fonksiyon | Görevi |
|---|---|
| kategoriye_gore_tarifler | Seçilen kategorinin tariflerini getirir. |
| spora_gore_egzersizler | Seçilen spor türünün egzersizlerini getirir. |
| gunun_menusu | Belirtilen tarihin menüsünü getirir. |
| favori_tarifleri_getir | Kullanıcının favori tariflerini getirir. |

Bu fonksiyonlar Flask API'leri aracılığıyla çağrılır
ve sonuçları web arayüzünde gösterilir.

## 9. Trigger'lar

Ana veritabanında dört trigger bulunmaktadır.

| Trigger | Görevi |
|---|---|
| trg_yeni_uye_kaydi | Yeni üye kaydının oluşturulmasını sağlar. |
| trg_bos_yorumu_engelle | Boş yorum eklenmesini engeller. |
| trg_spor_dongusu_engelle | Spor kategorilerindeki döngüsel ilişkileri engeller. |
| trg_uye_turu_kontrol | Üye tablosuna eklenen kullanıcının türünü kontrol eder. |

Sunum veritabanına son iki trigger'ın aktarılması
henüz tamamlanmamıştır.

## 10. CRUD İşlemleri

Yönetici panelinde tarifler üzerinde temel
veritabanı işlemleri gerçekleştirilmektedir.

| İşlem | SQL | Açıklama |
|---|---|---|
| Create | INSERT | Yeni tarif ekleme |
| Read | SELECT | Tarif listeleme ve arama |
| Update | UPDATE | Tarif güncelleme |
| Delete | DELETE | Tarif silme |

Veri değiştirme işlemlerinde kullanıcı yetkileri
kontrol edilir. Hata oluşması durumunda işlemler
ROLLBACK ile geri alınır.

## 11. Kurulum ve Çalıştırma

### Projeyi indirme

    git clone https://github.com/arslanhbusra/saglikli_yasam.git
    cd saglikli_yasam

### Sanal ortam oluşturma

    python3 -m venv .venv

macOS ve Linux:

    source .venv/bin/activate

Windows PowerShell:

    .venv\Scripts\Activate.ps1

### Python kütüphanelerini yükleme

    python -m pip install -r requirements.txt

### Veritabanı bağlantısı

Proje ana klasöründe .env ve .env.test dosyaları
yetkili veritabanı bağlantı bilgileriyle hazırlanmalıdır.

Her iki dosyada kullanılan değişkenler:

    DB_HOST=
    DB_PORT=5432
    DB_NAME=saglikli_yasam
    DB_USER=
    DB_PASSWORD=

.env ana veritabanı için, .env.test ise ayrı test
veritabanı için kullanılmaktadır.

Test sunucusu app/db.py dosyasındaki TEST_HOST
değeriyle eşleşmelidir.

Gerçek bağlantı bilgileri güvenlik nedeniyle
GitHub deposunda paylaşılmamaktadır.

### Flask uygulamasını başlatma

macOS ve Linux üzerinde test ortamında:

    export BEBU_SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
    BEBU_DB_MODE=test python -m app.app

Windows PowerShell üzerinde test ortamında:

    $env:BEBU_SECRET_KEY = (python -c "import secrets; print(secrets.token_hex(32))")
    $env:BEBU_DB_MODE = "test"
    python -m app.app

Uygulama adresi:

    http://127.0.0.1:5000

## 12. Veritabanı ve Uygulama Güvenliği

- Veritabanı bağlantı bilgileri ortam değişkenlerinde saklanır.
- .env ve .env.test dosyaları GitHub'a yüklenmez.
- Kullanıcı ve yönetici yetkileri kontrol edilir.
- Kullanıcı oturumları Flask session ile yönetilir.
- Veri değiştirme isteklerinde CSRF kontrolleri kullanılır.
- SQL sorgularında parametreli sorgular kullanılır.
- Ana veritabanına uygulama üzerinden yazma işlemleri engellenir.
- Test ve sunum ortamları ana veritabanından ayrı tutulur.
- Yayın ortamı için HTTPS oturum ayarları hazırlanmıştır.

## 13. Yayın Ortamı

Uygulamanın Render üzerinden yayınlanması için
Gunicorn ve Flask yapılandırmaları hazırlanmıştır.

Sunum veritabanına Python üzerinden bağlantı testi
başarıyla gerçekleştirilmiştir.

Tablo yetkilendirmeleri ve sunum verilerinin güvenlik
kontrolleri tamamlandıktan sonra uygulama yayınlanacaktır.

Canlı yayın adresi: Henüz aktif değil.

## 14. Projenin Amacı

Bu proje kapsamında ilişkisel veritabanı tasarımı,
tablo ilişkileri, SQL sorguları, fonksiyonlar,
trigger'lar, CRUD işlemleri ve veritabanının
bir web uygulamasıyla bütünleştirilmesi amaçlanmıştır.
