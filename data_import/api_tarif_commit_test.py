
from db_connection import test_baglantisi_kur
from api_tarif_hazirla import api_tariflerini_hazirla
from aktarim_baslat import aktarim_on_kontrol

from api_tarif_rollback_test import test_host
from api_tarif_rollback_test import kayit_sayilarini_getir
from api_tarif_rollback_test import api_tariflerini_ekle


# Aktarim oncesi beklenen kayit sayilari
beklenen_once = {
    "tarif": 7,
    "tarif_kategorisi": 4,
    "mutfak": 4,
    "beslenme_turu": 4,
    "tarif_beslenme": 8,
    "malzeme": 21,
    "tarif_malzeme": 30,
    "protein_turu": 2,
    "malzeme_protein": 5,
    "tarif_kaynak": 6,
    "egzersiz": 20,
    "egzersiz_kas": 51,
    "egzersiz_ekipman": 16,
    "egzersiz_kaynak": 20,
    "kas_grubu": 17,
    "spor_turu": 12,
    "ekipman": 9
}


# Aktarim sonrasi beklenen kayit sayilari
beklenen_sonra = beklenen_once.copy()

beklenen_sonra.update({
    "tarif": 13,
    "mutfak": 6,
    "tarif_beslenme": 11,
    "malzeme": 49,
    "tarif_malzeme": 82,
    "malzeme_protein": 9,
    "tarif_kaynak": 12
})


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


# API kaynak kayitlarini kontrol et
def kaynaklari_kontrol_et(cursor, tarifler):

    cursor.execute("""
        SELECT kaynak_id
        FROM public.tarif_kaynak
        WHERE kaynak = 'TheMealDB';
    """)

    mevcut_idler = set(
        satir[0] for satir in cursor.fetchall()
    )

    beklenen_idler = set()

    for tarif in tarifler:

        beklenen_idler.add(
            str(tarif["kaynak_kaydi"]["kaynak_id"])
        )

    if mevcut_idler != beklenen_idler:

        raise ValueError(
            "API kaynak ID listesi uyusmuyor."
        )

    return len(mevcut_idler)


if __name__ == "__main__":

    tarifler = api_tariflerini_hazirla()

    if len(tarifler) != 6:

        raise ValueError("Beklenen API tarif sayisi 6.")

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
                FROM public.tarif_kaynak
                WHERE kaynak = 'TheMealDB';
            """)

            if cursor.fetchone()[0] != 0:

                raise ValueError(
                    "API tarifleri zaten mevcut."
                )

            print("\nAKTARIM ONCESI KONTROL")
            print("=" * 60)

            once = kayit_sayilarini_getir(cursor)

            hatalar = sayilari_kontrol_et(
                once,
                beklenen_once
            )

            if hatalar:

                raise ValueError(
                    "Baslangic kayit sayilari uyusmuyor."
                )

            print("\nAPI TARIF AKTARIMI")
            print("=" * 60)

            eklenen = api_tariflerini_ekle(
                cursor,
                tarifler
            )

            print("\nCOMMIT ONCESI KONTROL")
            print("=" * 60)

            gecici = kayit_sayilarini_getir(cursor)

            hatalar = sayilari_kontrol_et(
                gecici,
                beklenen_sonra
            )

            if hatalar:

                raise ValueError(
                    "Aktarim sonrasi sayilar uyusmuyor."
                )

            kaynaklari_kontrol_et(cursor, tarifler)

        # Kontroller basariliysa kalici olarak kaydet
        baglanti.commit()

        print("\nCOMMIT BASARILI")
        print("Eklenen API tarifi:", eklenen)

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

            api_sayisi = kaynaklari_kontrol_et(
                cursor,
                tarifler
            )

        print("\nCOMMIT SONRASI KONTROL")
        print("=" * 60)

        hatalar = sayilari_kontrol_et(
            sonra,
            beklenen_sonra
        )

        print("\nGENEL SONUC")
        print("=" * 60)

        print("Kalici API tarifi:", api_sayisi)
        print("Kontrol edilen tablo:", len(beklenen_sonra))
        print("Uyumsuz tablo:", len(hatalar))

        if hatalar or api_sayisi != 6:

            raise ValueError(
                "COMMIT sonrasi dogrulama basarisiz."
            )

        print("Tum kayitlar beklenen degerde.")
        print("API tarif aktarimi test ortaminda tamamlandi.")

    finally:

        kontrol_baglantisi.close()
