
from psycopg2 import sql

from aktarim_baslat import verileri_hazirla
from aktarim_baslat import aktarim_on_kontrol
from aktarim_baslat import tarifleri_aktar
from aktarim_baslat import egzersizleri_aktar

from ana_web_rollback_test import ana_baglanti_kur
from ana_web_rollback_test import beklenen_once
from ana_web_rollback_test import beklenen_gecici
from ana_web_rollback_test import kayit_sayilarini_getir
from ana_web_rollback_test import sayilari_kontrol_et
from ana_web_rollback_test import mevcut_tarifleri_getir


beklenen_sonra = beklenen_gecici.copy()


# Degismemesi gereken tablolar
korunacak_tablolar = [
    "kullanici",
    "uye",
    "yonetici",
    "favori_tarif",
    "gunluk_menu",
    "menu_detay",
    "ogun",
    "blog",
    "yorum",
    "tarif_kategorisi",
    "beslenme_turu",
    "protein_turu",
    "mutfak",
    "spor_turu",
    "ekipman"
]


# Mevcut kayitlarin icerigini al
def korunacak_verileri_getir(cursor):

    veriler = {}

    for tablo in korunacak_tablolar:

        sorgu = sql.SQL("""
            SELECT to_jsonb(t)::text
            FROM public.{} AS t
            ORDER BY 1;
        """).format(sql.Identifier(tablo))

        cursor.execute(sorgu)

        veriler[tablo] = cursor.fetchall()

    return veriler


# Mevcut kayitlarin degismedigini kontrol et
def korunacak_verileri_kontrol_et(cursor, eski_veriler):

    yeni_veriler = korunacak_verileri_getir(cursor)

    for tablo in korunacak_tablolar:

        if eski_veriler[tablo] != yeni_veriler[tablo]:

            raise ValueError(
                "Mevcut kayitlar degismis: " + tablo
            )

    print("Korunacak 15 tablonun icerigi uygun.")


# Kaynak kayitlarini kontrol et
def kaynaklari_kontrol_et(cursor, tarifler, egzersizler):

    cursor.execute("""
        SELECT kaynak, kaynak_id
        FROM public.tarif_kaynak;
    """)

    mevcut_tarif_kaynaklari = set(cursor.fetchall())

    beklenen_tarif_kaynaklari = set()

    for tarif in tarifler:

        kaynak_id = str(
            tarif["kaynak_kaydi"]["kaynak_id"]
        )

        beklenen_tarif_kaynaklari.add(
            ("bebu_web", kaynak_id)
        )

    if mevcut_tarif_kaynaklari != beklenen_tarif_kaynaklari:

        raise ValueError("Tarif kaynaklari uyusmuyor.")

    cursor.execute("""
        SELECT kaynak, kaynak_id
        FROM public.egzersiz_kaynak;
    """)

    mevcut_egzersiz_kaynaklari = set(cursor.fetchall())

    beklenen_egzersiz_kaynaklari = set()

    for egzersiz in egzersizler:

        kaynak_id = str(
            egzersiz["kaynak_kaydi"]["kaynak_id"]
        )

        beklenen_egzersiz_kaynaklari.add(
            ("bebu_web", kaynak_id)
        )

    if (
        mevcut_egzersiz_kaynaklari
        != beklenen_egzersiz_kaynaklari
    ):

        raise ValueError("Egzersiz kaynaklari uyusmuyor.")

    # Mevcut mercimek corbasinin ID degerini koru
    cursor.execute("""
        SELECT tarif_id
        FROM public.tarif_kaynak
        WHERE kaynak = 'bebu_web'
          AND kaynak_id = '1';
    """)

    if cursor.fetchone() != (3,):

        raise ValueError("Mercimek corbasi ID uyumsuz.")

    print("Tarif kaynaklari: UYGUN")
    print("Egzersiz kaynaklari: UYGUN")
    print("Mercimek corbasi ID: UYGUN")


if __name__ == "__main__":

    tarifler, egzersizler = verileri_hazirla()

    if len(tarifler) != 6 or len(egzersizler) != 8:

        raise ValueError("Web veri sayilari uyumsuz.")

    # Yalnizca BeBu web verilerine izin ver
    for kayit in tarifler + egzersizler:

        if kayit["kaynak_kaydi"]["kaynak"] != "bebu_web":

            raise ValueError("API aktarimina izin yok.")

    baglanti = ana_baglanti_kur()

    try:

        baglanti.set_session(
            isolation_level="SERIALIZABLE",
            readonly=False,
            autocommit=False
        )

        with baglanti.cursor() as cursor:

            aktarim_on_kontrol(cursor)

            print("\nAKTARIM ONCESI KONTROL")
            print("=" * 60)

            once = kayit_sayilarini_getir(cursor)

            sayilari_kontrol_et(
                once,
                beklenen_once
            )

            eski_tarifler = mevcut_tarifleri_getir(cursor)

            if len(eski_tarifler) != 2:

                raise ValueError("Mevcut tarifler eksik.")

            eski_veriler = korunacak_verileri_getir(
                cursor
            )

            print("\nWEB TARIFLERININ AKTARIMI")
            print("=" * 60)

            tarifleri_aktar(cursor, tarifler)

            print("\nWEB EGZERSIZLERININ AKTARIMI")
            print("=" * 60)

            egzersizleri_aktar(cursor, egzersizler)

            print("\nCOMMIT ONCESI KONTROL")
            print("=" * 60)

            gecici = kayit_sayilarini_getir(cursor)

            sayilari_kontrol_et(
                gecici,
                beklenen_sonra
            )

            if mevcut_tarifleri_getir(cursor) != eski_tarifler:

                raise ValueError("Mevcut tarifler degismis.")

            korunacak_verileri_kontrol_et(
                cursor,
                eski_veriler
            )

            kaynaklari_kontrol_et(
                cursor,
                tarifler,
                egzersizler
            )

        # Tum kontroller basariliysa kalici kaydet
        baglanti.commit()

        print("\nCOMMIT BASARILI")

    except Exception as hata:

        baglanti.rollback()

        print("\nHATA:", hata)
        print("Transaction icin rollback uygulandi.")

        raise

    finally:

        baglanti.close()

    # Yeni baglanti ile kalici kayitlari kontrol et
    kontrol_baglantisi = ana_baglanti_kur()

    try:

        kontrol_baglantisi.set_session(
            isolation_level="REPEATABLE READ",
            readonly=True,
            autocommit=False
        )

        with kontrol_baglantisi.cursor() as cursor:

            print("\nCOMMIT SONRASI KONTROL")
            print("=" * 60)

            sonra = kayit_sayilarini_getir(cursor)

            sayilari_kontrol_et(
                sonra,
                beklenen_sonra
            )

            if mevcut_tarifleri_getir(cursor) != eski_tarifler:

                raise ValueError("Mevcut tarifler uyumsuz.")

            korunacak_verileri_kontrol_et(
                cursor,
                eski_veriler
            )

            kaynaklari_kontrol_et(
                cursor,
                tarifler,
                egzersizler
            )

        print("\nGENEL SONUC")
        print("=" * 60)

        print("Aktarilan web tarifi:", len(tarifler))
        print("Aktarilan web egzersizi:", len(egzersizler))
        print("Toplam tarif:", sonra["tarif"])
        print("Toplam egzersiz:", sonra["egzersiz"])
        print("Kontrol edilen tablo:", len(sonra))
        print("Uyumsuz tablo: 0")
        print("Mevcut kayitlar korundu.")
        print("Ana veritabanina web aktarimi tamamlandi.")

    except Exception:

        print("COMMIT sonrasi kontrol basarisiz.")
        print("Kalici aktarim yapilmis olabilir.")
        print("Aktarim kodunu tekrar calistirmayin.")

        raise

    finally:

        kontrol_baglantisi.close()
