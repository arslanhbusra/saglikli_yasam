
from db_connection import test_baglantisi_kur
from api_egzersiz_hazirla import api_egzersizlerini_hazirla
from aktarim_baslat import aktarim_on_kontrol

from api_rollback_test import test_host
from api_rollback_test import kayit_sayilarini_getir
from api_rollback_test import api_egzersizlerini_ekle


# Aktarim oncesi beklenen kayit sayilari
beklenen_once = {
    "egzersiz": 8,
    "egzersiz_kas": 20,
    "egzersiz_ekipman": 0,
    "egzersiz_kaynak": 8,
    "kas_grubu": 10,
    "spor_turu": 12,
    "ekipman": 9,
    "tarif": 7,
    "tarif_kaynak": 6
}


# Aktarim sonrasi beklenen kayit sayilari
beklenen_sonra = {
    "egzersiz": 20,
    "egzersiz_kas": 51,
    "egzersiz_ekipman": 16,
    "egzersiz_kaynak": 20,
    "kas_grubu": 17,
    "spor_turu": 12,
    "ekipman": 9,
    "tarif": 7,
    "tarif_kaynak": 6
}


# Kayit sayilarini karsilastir
def sayilari_kontrol_et(mevcut, beklenen):

    hatalar = []

    for tablo, sayi in beklenen.items():

        if mevcut[tablo] == sayi:
            durum = "UYGUN"
        else:
            durum = "UYUMSUZ"
            hatalar.append(tablo)

        print(
            tablo,
            "| Beklenen:", sayi,
            "| Mevcut:", mevcut[tablo],
            "|", durum
        )

    return hatalar


if __name__ == "__main__":

    hazir, bekleyen = api_egzersizlerini_hazirla()

    if len(hazir) != 12:
        raise ValueError("Beklenen API kayit sayisi 12.")

    # Yalnizca test veritabanina baglan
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
                    "API kayitlari zaten mevcut."
                )

            print("\nAKTARIM ONCESI KONTROL")
            print("=" * 60)

            once = kayit_sayilarini_getir(cursor)

            hatalar = sayilari_kontrol_et(
                once, beklenen_once
            )

            if hatalar:
                raise ValueError(
                    "Baslangic kayit sayilari uyusmuyor."
                )

            print("\nAPI EGZERSIZ AKTARIMI")
            print("=" * 60)

            eklenen = api_egzersizlerini_ekle(
                cursor, hazir
            )

            print("\nCOMMIT ONCESI KONTROL")
            print("=" * 60)

            gecici = kayit_sayilarini_getir(cursor)

            hatalar = sayilari_kontrol_et(
                gecici, beklenen_sonra
            )

            if hatalar:
                raise ValueError(
                    "Aktarim sonrasi sayilar uyusmuyor."
                )

        # Kontroller basariliysa kalici olarak kaydet
        baglanti.commit()

        print("\nCOMMIT BASARILI")
        print("Eklenen API egzersizi:", eklenen)

    except Exception as hata:

        baglanti.rollback()

        print("\nHATA:", hata)
        print("Islemler geri alindi.")

        raise

    finally:

        baglanti.close()

    # Yeni baglanti ile kalici kayitlari dogrula
    kontrol_baglantisi = test_baglantisi_kur(test_host)

    try:

        kontrol_baglantisi.set_session(readonly=True)

        with kontrol_baglantisi.cursor() as cursor:

            sonra = kayit_sayilarini_getir(cursor)

            cursor.execute("""
                SELECT COUNT(*)
                FROM public.egzersiz_kaynak
                WHERE kaynak = 'wger';
            """)

            api_sayisi = cursor.fetchone()[0]

        print("\nCOMMIT SONRASI KONTROL")
        print("=" * 60)

        hatalar = sayilari_kontrol_et(
            sonra, beklenen_sonra
        )

        print("\nGENEL SONUC")
        print("=" * 60)

        print("Kalici API egzersizi:", api_sayisi)
        print("Kontrol edilen tablo:", len(beklenen_sonra))
        print("Uyumsuz tablo:", len(hatalar))

        if hatalar or api_sayisi != 12:
            raise ValueError(
                "COMMIT sonrasi dogrulama basarisiz."
            )

        print("Tum kayitlar beklenen degerde.")
        print("API aktarimi test ortaminda tamamlandi.")

    finally:

        kontrol_baglantisi.close()
