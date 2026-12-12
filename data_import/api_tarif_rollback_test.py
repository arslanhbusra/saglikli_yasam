
from psycopg2 import sql

from db_connection import test_baglantisi_kur
from api_tarif_hazirla import api_tariflerini_hazirla
from aktarim_baslat import aktarim_on_kontrol
from api_rollback_test import test_host

from tarif_sql import tarif_ekle
from tarif_iliskileri import tarif_malzemelerini_ekle
from tarif_iliskileri import tarif_beslenmelerini_ekle
from tarif_iliskileri import malzeme_proteinlerini_ekle
from kaynak_sql import tarif_kaynagini_ekle


kontrol_tablolari = [
    "tarif",
    "tarif_kategorisi",
    "mutfak",
    "beslenme_turu",
    "tarif_beslenme",
    "malzeme",
    "tarif_malzeme",
    "protein_turu",
    "malzeme_protein",
    "tarif_kaynak",
    "egzersiz",
    "egzersiz_kas",
    "egzersiz_ekipman",
    "egzersiz_kaynak",
    "kas_grubu",
    "spor_turu",
    "ekipman"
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


# Kayit sayilarini ekrana yazdir
def sayilari_yazdir(sayilar):

    for tablo, sayi in sayilar.items():

        print(tablo, ":", sayi)


# API tariflerini veritabanina ekle
def api_tariflerini_ekle(cursor, tarifler):

    eklenen = 0

    for kayit in tarifler:

        tarif_id = tarif_ekle(
            cursor,
            kayit,
            api_test=True
        )

        tarif_malzemelerini_ekle(
            cursor,
            tarif_id,
            kayit,
            api_test=True
        )

        tarif_beslenmelerini_ekle(
            cursor,
            tarif_id,
            kayit,
            api_test=True
        )

        malzeme_proteinlerini_ekle(
            cursor,
            kayit,
            api_test=True
        )

        tarif_kaynagini_ekle(
            cursor,
            tarif_id,
            kayit,
            api_test=True
        )

        eklenen += 1

        print(
            kayit["tarif_adi"],
            "| ID:", tarif_id,
            "| EKLENDI"
        )

    return eklenen


# Aktarim sonrasindaki temel sayilari kontrol et
def aktarim_sayilarini_kontrol_et(once, sonra):

    beklenen_artislar = {
        "tarif": 6,
        "tarif_malzeme": 52,
        "tarif_beslenme": 3,
        "tarif_kaynak": 6,
        "mutfak": 2
    }

    for tablo, artis in beklenen_artislar.items():

        if sonra[tablo] != once[tablo] + artis:

            raise ValueError(
                "Kayit sayisi uyusmuyor: " + tablo
            )

    degisebilen_tablolar = [
        "tarif",
        "tarif_malzeme",
        "tarif_beslenme",
        "tarif_kaynak",
        "mutfak",
        "malzeme",
        "malzeme_protein"
    ]

    for tablo in kontrol_tablolari:

        if tablo not in degisebilen_tablolar:

            if once[tablo] != sonra[tablo]:

                raise ValueError(
                    "Beklenmeyen degisiklik: " + tablo
                )


if __name__ == "__main__":

    tarifler = api_tariflerini_hazirla()

    if len(tarifler) != 6:

        raise ValueError("Beklenen API tarif sayisi 6.")

    baglanti = test_baglantisi_kur(test_host)

    try:

        baglanti.set_session(
            readonly=False,
            autocommit=False
        )

        with baglanti.cursor() as cursor:

            # Semayi kontrol et
            aktarim_on_kontrol(cursor)

            # Daha once API tarifi aktarilmis mi?
            cursor.execute("""
                SELECT COUNT(*)
                FROM public.tarif_kaynak
                WHERE kaynak = 'TheMealDB';
            """)

            if cursor.fetchone()[0] != 0:

                raise ValueError(
                    "API tarifleri zaten mevcut."
                )

            # Miktar sutununun hassasiyetini kontrol et
            cursor.execute("""
                SELECT numeric_precision, numeric_scale
                FROM information_schema.columns
                WHERE table_schema = 'public'
                  AND table_name = 'tarif_malzeme'
                  AND column_name = 'miktar';
            """)

            print("\nMIKTAR SUTUNU HASSASIYETI")
            print(cursor.fetchone())

            once = kayit_sayilarini_getir(cursor)

            print("\nAKTARIM ONCESI")
            print("=" * 60)

            sayilari_yazdir(once)

            print("\nAPI TARIF AKTARIMI")
            print("=" * 60)

            eklenen = api_tariflerini_ekle(
                cursor,
                tarifler
            )

            gecici = kayit_sayilarini_getir(cursor)

            print("\nTRANSACTION ICERISINDE")
            print("=" * 60)

            sayilari_yazdir(gecici)

            aktarim_sayilarini_kontrol_et(
                once,
                gecici
            )

            print("\nEklenen API tarifi:", eklenen)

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

        print("Test edilen API tarifi:", eklenen)
        print("Kontrol edilen tablo:", len(kontrol_tablolari))
        print("Uyumsuz tablo:", len(hatalar))

        if hatalar:

            raise ValueError("ROLLBACK kontrolu basarisiz.")

        print("Tum kayit sayilari eski durumuna dondu.")
        print("Kalici API tarif aktarimi yapilmadi.")

    finally:

        kontrol_baglantisi.close()
