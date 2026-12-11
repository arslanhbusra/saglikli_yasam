from db_connection import baglanti_kur


# Aktarim icin gerekli tablolar ve sutunlar
gerekli_tablolar = {

    "tarif": [
        "tarif_id", "tarif_adi", "yapilis",
        "kategori_id", "mutfak_id", "gorsel_url"
    ],

    "tarif_kategorisi": [
        "kategori_id", "kategori_adi"
    ],

    "mutfak": [
        "mutfak_id", "ad"
    ],

    "beslenme_turu": [
        "beslenme_id", "ad"
    ],

    "tarif_beslenme": [
        "tarif_id", "beslenme_id"
    ],

    "malzeme": [
        "malzeme_id", "ad"
    ],

    "tarif_malzeme": [
        "tarif_id", "malzeme_id", "miktar", "birim"
    ],

    "protein_turu": [
        "protein_id", "ad"
    ],

    "malzeme_protein": [
        "malzeme_id", "protein_id"
    ],

    "egzersiz": [
        "egzersiz_id", "spor_id", "ad", "aciklama"
    ],

    "spor_turu": [
        "spor_id", "ad"
    ],

    "kas_grubu": [
        "kas_id", "ad"
    ],

    "ekipman": [
        "ekipman_id", "ad"
    ],

    "egzersiz_kas": [
        "egzersiz_id", "kas_id"
    ],

    "egzersiz_ekipman": [
        "egzersiz_id", "ekipman_id"
    ],

    "tarif_kaynak": [
        "id", "tarif_id", "kaynak", "kaynak_id",
        "kaynak_url", "lisans", "yazar"
    ],

    "egzersiz_kaynak": [
        "id", "egzersiz_id", "kaynak", "kaynak_id",
        "kaynak_url", "lisans", "yazar",
        "yazar_gecmisi", "ekipman_durumu"
    ]
}


# Veritabanindaki tablo ve sutunlari kontrol et
def sema_kontrol(cursor):

    cursor.execute("""
        SELECT table_name, column_name
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name, ordinal_position;
    """)

    mevcut_tablolar = {}

    for tablo, sutun in cursor.fetchall():

        if tablo not in mevcut_tablolar:
            mevcut_tablolar[tablo] = []

        mevcut_tablolar[tablo].append(sutun)

    hatalar = []

    print("\nTABLO VE SUTUN KONTROLU")
    print("=" * 60)

    for tablo, sutunlar in gerekli_tablolar.items():

        if tablo not in mevcut_tablolar:

            print(tablo, "-> TABLO EKSIK")
            hatalar.append(tablo + " tablosu bulunamadi.")

            continue

        eksik_sutunlar = []

        for sutun in sutunlar:

            if sutun not in mevcut_tablolar[tablo]:
                eksik_sutunlar.append(sutun)

        if eksik_sutunlar:

            print(tablo, "-> EKSIK SUTUN:", eksik_sutunlar)

            hatalar.append(
                tablo + ": " + ", ".join(eksik_sutunlar)
            )

        else:

            print(tablo, "-> UYGUN")

    return hatalar


# Salt okunur kontrol
if __name__ == "__main__":

    baglanti = baglanti_kur()

    try:

        baglanti.set_session(readonly=True)

        with baglanti.cursor() as cursor:

            hatalar = sema_kontrol(cursor)

        print("\nKONTROL SONUCU")
        print("=" * 60)

        print("Kontrol edilen tablo:", len(gerekli_tablolar))
        print("Tespit edilen sorun:", len(hatalar))

        if hatalar:

            for hata in hatalar:
                print("-", hata)

            print("\nAktarim icin sema henuz hazir degil.")

        else:

            print("Gerekli tablo ve sutunlar mevcut.")

    finally:

        baglanti.close()

        print("Veritabaninda degisiklik yapilmadi.")