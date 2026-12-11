from psycopg2 import sql
from db_connection import test_baglantisi_kur


# Aktarim sonrasinda beklenen kayit sayilari
beklenen_sayilar = {
    "tarif": 7,
    "egzersiz": 8,
    "malzeme": 21,
    "tarif_malzeme": 30,
    "tarif_beslenme": 8,
    "malzeme_protein": 5,
    "kas_grubu": 10,
    "egzersiz_kas": 20,
    "egzersiz_ekipman": 0,
    "tarif_kaynak": 6,
    "egzersiz_kaynak": 8
}


def kayit_kontrol(cursor):

    hatalar = []

    print("\nAKTARIM SONUCU KONTROLU")
    print("=" * 60)

    for tablo, beklenen in beklenen_sayilar.items():

        sorgu = sql.SQL(
            "SELECT COUNT(*) FROM public.{}"
        ).format(sql.Identifier(tablo))

        cursor.execute(sorgu)

        mevcut = cursor.fetchone()[0]

        if mevcut == beklenen:

            durum = "UYGUN"

        else:

            durum = "UYUMSUZ"
            hatalar.append(tablo)

        print(
            tablo,
            "| Beklenen:", beklenen,
            "| Mevcut:", mevcut,
            "|", durum
        )

    return hatalar


def tarifleri_listele(cursor):

    cursor.execute("""
        SELECT
            t.tarif_id,
            t.tarif_adi,
            k.kategori_adi,
            m.ad
        FROM public.tarif t
        JOIN public.tarif_kategorisi k
            ON t.kategori_id = k.kategori_id
        LEFT JOIN public.mutfak m
            ON t.mutfak_id = m.mutfak_id
        ORDER BY t.tarif_id;
    """)

    print("\nVERITABANINDAKI TARIFLER")
    print("=" * 60)

    for satir in cursor.fetchall():
        print(satir)


def egzersizleri_listele(cursor):

    cursor.execute("""
        SELECT
            e.egzersiz_id,
            e.ad,
            s.ad
        FROM public.egzersiz e
        JOIN public.spor_turu s
            ON e.spor_id = s.spor_id
        ORDER BY e.egzersiz_id;
    """)

    print("\nVERITABANINDAKI EGZERSIZLER")
    print("=" * 60)

    for satir in cursor.fetchall():
        print(satir)


# Ana program
if __name__ == "__main__":

    baglanti = test_baglantisi_kur(
        "ep-lucky-rain-bjxg4gh4.c-3.eu-west-2.aws.neon.tech"
    )

    try:

        baglanti.set_session(readonly=True)

        with baglanti.cursor() as cursor:

            hatalar = kayit_kontrol(cursor)

            tarifleri_listele(cursor)

            egzersizleri_listele(cursor)

        print("\nGENEL KONTROL SONUCU")
        print("=" * 60)

        print("Kontrol edilen tablo:", len(beklenen_sayilar))
        print("Uyumsuz tablo:", len(hatalar))

        if hatalar:

            print("Uyumsuz tablolar:", hatalar)

        else:

            print("Tum kayit sayilari beklenen degerde.")

    finally:

        baglanti.close()

        print("Veritabaninda degisiklik yapilmadi.")