
from psycopg2 import sql

from db_connection import baglanti_kur

from aktarim_baslat import verileri_hazirla
from aktarim_baslat import aktarim_on_kontrol
from aktarim_baslat import tarifleri_aktar
from aktarim_baslat import egzersizleri_aktar


production_host = (
    "ep-fancy-band-bj5j7uso.c-3.eu-west-2.aws.neon.tech"
)


# Ana veritabaninin mevcut kayit sayilari
beklenen_once = {
    "beslenme_turu": 4,
    "blog": 1,
    "egzersiz": 0,
    "egzersiz_ekipman": 0,
    "egzersiz_kas": 0,
    "egzersiz_kaynak": 0,
    "ekipman": 9,
    "favori_tarif": 2,
    "gunluk_menu": 1,
    "kas_grubu": 9,
    "kullanici": 2,
    "malzeme": 0,
    "malzeme_protein": 0,
    "menu_detay": 2,
    "mutfak": 4,
    "ogun": 4,
    "protein_turu": 2,
    "spor_turu": 12,
    "tarif": 2,
    "tarif_beslenme": 0,
    "tarif_kategorisi": 4,
    "tarif_kaynak": 0,
    "tarif_malzeme": 0,
    "uye": 1,
    "yonetici": 1,
    "yorum": 1
}


# Web aktarimindan sonraki beklenen sayilar
beklenen_gecici = beklenen_once.copy()

beklenen_gecici.update({
    "tarif": 7,
    "egzersiz": 8,
    "malzeme": 21,
    "tarif_malzeme": 30,
    "tarif_beslenme": 8,
    "malzeme_protein": 5,
    "kas_grubu": 10,
    "egzersiz_kas": 20,
    "tarif_kaynak": 6,
    "egzersiz_kaynak": 8
})


# Production baglantisini dogrula
def ana_baglanti_kur():

    baglanti = baglanti_kur()

    if baglanti.info.host != production_host:
        baglanti.close()
        raise ValueError("Yanlis sunucu.")

    if baglanti.info.dbname != "saglikli_yasam":
        baglanti.close()
        raise ValueError("Yanlis veritabani.")

    return baglanti


# Tum tablolarin kayit sayilarini getir
def kayit_sayilarini_getir(cursor):

    sayilar = {}

    for tablo in beklenen_once:

        sorgu = sql.SQL(
            "SELECT COUNT(*) FROM public.{}"
        ).format(sql.Identifier(tablo))

        cursor.execute(sorgu)

        sayilar[tablo] = cursor.fetchone()[0]

    return sayilar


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

    if hatalar:

        raise ValueError(
            "Uyumsuz tablolar: " + ", ".join(hatalar)
        )


# Mevcut tariflerin korunup korunmadigini kontrol et
def mevcut_tarifleri_getir(cursor):

    cursor.execute("""
        SELECT tarif_id, tarif_adi, yapilis,
               kategori_id, mutfak_id, gorsel_url
        FROM public.tarif
        WHERE tarif_id IN (1, 3)
        ORDER BY tarif_id;
    """)

    return cursor.fetchall()


if __name__ == "__main__":

    tarifler, egzersizler = verileri_hazirla()

    if len(tarifler) != 6 or len(egzersizler) != 8:

        raise ValueError("Web veri sayilari uyusmuyor.")

    # API kayitlarinin aktarilmasini engelle
    for kayit in tarifler + egzersizler:

        if kayit["kaynak_kaydi"]["kaynak"] != "bebu_web":

            raise ValueError("API aktarimina izin yok.")

    baglanti = ana_baglanti_kur()

    try:

        baglanti.set_session(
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

            print("\nWEB TARIFLERININ AKTARIMI")
            print("=" * 60)

            tarifleri_aktar(cursor, tarifler)

            print("\nWEB EGZERSIZLERININ AKTARIMI")
            print("=" * 60)

            egzersizleri_aktar(cursor, egzersizler)

            print("\nTRANSACTION ICERISINDE KONTROL")
            print("=" * 60)

            gecici = kayit_sayilarini_getir(cursor)

            sayilari_kontrol_et(
                gecici,
                beklenen_gecici
            )

            if mevcut_tarifleri_getir(cursor) != eski_tarifler:

                raise ValueError("Mevcut tarifler degismis.")

            # Mercimek corbasinin eski ID degerini kontrol et
            cursor.execute("""
                SELECT tarif_id
                FROM public.tarif_kaynak
                WHERE kaynak = 'bebu_web'
                  AND kaynak_id = '1';
            """)

            if cursor.fetchone() != (3,):

                raise ValueError(
                    "Mercimek corbasi ID degeri uyumsuz."
                )

            print("Mevcut iki tarif korundu.")

        baglanti.rollback()

        print("\nROLLBACK BASARILI")

    except Exception as hata:

        baglanti.rollback()

        print("\nHATA:", hata)
        print("Transaction geri alindi.")

        raise

    finally:

        baglanti.close()

    # Yeni baglanti ile rollback sonucunu dogrula
    kontrol_baglantisi = ana_baglanti_kur()

    try:

        kontrol_baglantisi.set_session(
            readonly=True,
            autocommit=False
        )

        with kontrol_baglantisi.cursor() as cursor:

            sonra = kayit_sayilarini_getir(cursor)

            print("\nROLLBACK SONRASI KONTROL")
            print("=" * 60)

            sayilari_kontrol_et(sonra, once)

            if mevcut_tarifleri_getir(cursor) != eski_tarifler:

                raise ValueError("Mevcut tarifler uyumsuz.")

        print("\nGENEL SONUC")
        print("=" * 60)

        print("Test edilen web tarifi:", len(tarifler))
        print("Test edilen web egzersizi:", len(egzersizler))
        print("Kontrol edilen tablo:", len(sonra))
        print("Uyumsuz tablo: 0")
        print("Mevcut tarifler korundu.")
        print("Kalici veri aktarimi yapilmadi.")

    finally:

        kontrol_baglantisi.close()
