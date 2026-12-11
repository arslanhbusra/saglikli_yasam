
from psycopg2 import sql

from db_connection import test_baglantisi_kur
from api_egzersiz_hazirla import api_egzersizlerini_hazirla
from egzersiz_sql import egzersiz_ekle
from kaynak_sql import egzersiz_kaynagini_ekle
from aktarim_baslat import aktarim_on_kontrol


test_host = (
    "ep-lucky-rain-bjxg4gh4.c-3.eu-west-2.aws.neon.tech"
)


kontrol_tablolari = [
    "egzersiz",
    "egzersiz_kas",
    "egzersiz_ekipman",
    "egzersiz_kaynak",
    "kas_grubu",
    "spor_turu",
    "ekipman",
    "tarif",
    "tarif_kaynak"
]


# Tablolardaki kayit sayilarini getir
def kayit_sayilarini_getir(cursor):

    sayilar = {}

    for tablo in kontrol_tablolari:

        sorgu = sql.SQL(
            "SELECT COUNT(*) FROM public.{}"
        ).format(sql.Identifier(tablo))

        cursor.execute(sorgu)

        sayilar[tablo] = cursor.fetchone()[0]

    return sayilar


# API egzersizlerini gecici olarak ekle
def api_egzersizlerini_ekle(cursor, egzersizler):

    eklenen = 0

    for kayit in egzersizler:

        egzersiz_id = egzersiz_ekle(
            cursor,
            kayit,
            api_test=True
        )

        egzersiz_kaynagini_ekle(
            cursor,
            egzersiz_id,
            kayit,
            api_test=True
        )

        eklenen += 1

        print(
            kayit["ad"],
            "| ID:", egzersiz_id,
            "| EKLENDI"
        )

    return eklenen


if __name__ == "__main__":

    hazir, bekleyen = api_egzersizlerini_hazirla()

    if len(hazir) != 12:
        raise ValueError("Beklenen API kayit sayisi 12.")

    baglanti = test_baglantisi_kur(test_host)

    try:

        baglanti.set_session(
            readonly=False,
            autocommit=False
        )

        with baglanti.cursor() as cursor:

            # Veritabani semasini kontrol et
            aktarim_on_kontrol(cursor)

            # Daha once API aktarimi yapilmis mi?
            cursor.execute("""
                SELECT COUNT(*)
                FROM public.egzersiz_kaynak
                WHERE kaynak = 'wger';
            """)

            if cursor.fetchone()[0] != 0:
                raise ValueError(
                    "Test ortaminda wger kaydi zaten mevcut."
                )

            once = kayit_sayilarini_getir(cursor)

            print("\nAKTARIM ONCESI")
            print("=" * 60)

            for tablo, sayi in once.items():
                print(tablo, ":", sayi)

            print("\nAPI EGZERSIZ AKTARIMI")
            print("=" * 60)

            eklenen = api_egzersizlerini_ekle(
                cursor, hazir
            )

            gecici = kayit_sayilarini_getir(cursor)

            print("\nTRANSACTION ICERISINDE")
            print("=" * 60)

            for tablo, sayi in gecici.items():
                print(tablo, ":", sayi)

            if gecici["egzersiz"] != once["egzersiz"] + 12:
                raise ValueError("Egzersiz sayisi uyusmuyor.")

            if gecici["egzersiz_kaynak"] != (
                once["egzersiz_kaynak"] + 12
            ):
                raise ValueError("Kaynak sayisi uyusmuyor.")

            print("\nEklenen API egzersizi:", eklenen)

        # Tum ekleme islemlerini geri al
        baglanti.rollback()

        print("\nROLLBACK BASARILI")

    except Exception as hata:

        baglanti.rollback()

        print("\nHATA:", hata)
        print("Islemler geri alindi.")

        raise

    finally:

        baglanti.close()

    # Yeni baglanti ile sonucu dogrula
    kontrol_baglantisi = test_baglantisi_kur(test_host)

    try:

        kontrol_baglantisi.set_session(readonly=True)

        with kontrol_baglantisi.cursor() as cursor:

            sonra = kayit_sayilarini_getir(cursor)

        print("\nROLLBACK SONRASI KONTROL")
        print("=" * 60)

        hatalar = []

        for tablo in kontrol_tablolari:

            if once[tablo] == sonra[tablo]:
                durum = "UYGUN"
            else:
                durum = "UYUMSUZ"
                hatalar.append(tablo)

            print(
                tablo,
                "| Once:", once[tablo],
                "| Sonra:", sonra[tablo],
                "|", durum
            )

        print("\nGENEL SONUC")
        print("=" * 60)

        print("Test edilen API egzersizi:", eklenen)
        print("Kontrol edilen tablo:", len(kontrol_tablolari))
        print("Uyumsuz tablo:", len(hatalar))

        if hatalar:
            raise ValueError("ROLLBACK kontrolu basarisiz.")

        print("Tum kayit sayilari eski durumuna dondu.")
        print("Kalici API aktarimi yapilmadi.")

    finally:

        kontrol_baglantisi.close()
