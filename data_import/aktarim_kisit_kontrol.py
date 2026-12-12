from db_connection import baglanti_kur
from aktarim_kontrol import gerekli_tablolar


# Sutunun beklenen veri tipini belirle
def beklenen_veri_tipi(sutun):

    if sutun == "kaynak_id":
        return ["text", "character varying"]

    if sutun == "id" or sutun.endswith("_id"):
        return ["integer"]

    if sutun == "miktar":
        return ["numeric"]

    return ["text", "character varying"]


# Veri tiplerini kontrol et
def veri_tipi_kontrol(cursor):

    cursor.execute("""
        SELECT table_name, column_name, data_type
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name, ordinal_position;
    """)

    mevcut_sutunlar = {}

    for tablo, sutun, veri_tipi in cursor.fetchall():

        mevcut_sutunlar[(tablo, sutun)] = veri_tipi

    hatalar = []
    kontrol_sayisi = 0
    atlanan_sayisi = 0

    print("\nVERI TIPI KONTROLU")
    print("=" * 60)

    for tablo, sutunlar in gerekli_tablolar.items():

        for sutun in sutunlar:

            anahtar = (tablo, sutun)

            if anahtar not in mevcut_sutunlar:

                atlanan_sayisi += 1
                continue

            mevcut_tip = mevcut_sutunlar[anahtar]
            beklenen_tipler = beklenen_veri_tipi(sutun)

            kontrol_sayisi += 1

            if mevcut_tip in beklenen_tipler:

                print(
                    tablo + "." + sutun,
                    "->", mevcut_tip,
                    "-> UYGUN"
                )

            else:

                print(
                    tablo + "." + sutun,
                    "-> UYUMSUZ"
                )

                hatalar.append(
                    tablo + "." + sutun
                    + ": " + mevcut_tip
                )

    print("\nVERI TIPI KONTROL SONUCU")
    print("=" * 60)

    print("Kontrol edilen sutun:", kontrol_sayisi)
    print("Atlanan eksik sutun:", atlanan_sayisi)
    print("Veri tipi uyumsuzlugu:", len(hatalar))

    for hata in hatalar:
        print("-", hata)

    return hatalar

# Beklenen PRIMARY KEY kisitlamalari
beklenen_pk = {

    "tarif": ["tarif_id"],
    "tarif_kategorisi": ["kategori_id"],
    "mutfak": ["mutfak_id"],
    "beslenme_turu": ["beslenme_id"],
    "tarif_beslenme": ["tarif_id", "beslenme_id"],
    "malzeme": ["malzeme_id"],
    "tarif_malzeme": ["tarif_id", "malzeme_id"],
    "protein_turu": ["protein_id"],
    "malzeme_protein": ["malzeme_id", "protein_id"],
    "egzersiz": ["egzersiz_id"],
    "spor_turu": ["spor_id"],
    "kas_grubu": ["kas_id"],
    "ekipman": ["ekipman_id"],
    "egzersiz_kas": ["egzersiz_id", "kas_id"],
    "egzersiz_ekipman": ["egzersiz_id", "ekipman_id"],
    "tarif_kaynak": ["id"],
    "egzersiz_kaynak": ["id"]
}


# Beklenen UNIQUE kisitlamalari
beklenen_unique = {

    "tarif_kategorisi": ["kategori_adi"],
    "mutfak": ["ad"],
    "beslenme_turu": ["ad"],
    "malzeme": ["ad"],
    "protein_turu": ["ad"],
    "kas_grubu": ["ad"],
    "ekipman": ["ad"],
    "tarif_kaynak": ["kaynak", "kaynak_id"],
    "egzersiz_kaynak": ["kaynak", "kaynak_id"]
}


# PRIMARY KEY ve UNIQUE kontrolu
def anahtar_kontrol(cursor):

    cursor.execute("""
        SELECT
            tc.table_name,
            tc.constraint_type,
            tc.constraint_name,
            kcu.column_name,
            tc.is_deferrable
        FROM information_schema.table_constraints tc
        JOIN information_schema.key_column_usage kcu
            ON tc.constraint_name = kcu.constraint_name
            AND tc.constraint_schema = kcu.constraint_schema
            AND tc.table_schema = kcu.table_schema
            AND tc.table_name = kcu.table_name
        WHERE tc.table_schema = 'public'
        AND tc.constraint_type IN ('PRIMARY KEY', 'UNIQUE')
        ORDER BY tc.table_name,
                 tc.constraint_name,
                 kcu.ordinal_position;
    """)

    mevcut_kisitlamalar = {}

    for tablo, tur, isim, sutun, ertelenebilir in cursor.fetchall():

        anahtar = (tablo, tur, isim, ertelenebilir)

        if anahtar not in mevcut_kisitlamalar:
            mevcut_kisitlamalar[anahtar] = []

        mevcut_kisitlamalar[anahtar].append(sutun)

    hatalar = []
    uygun_sayisi = 0

    kontroller = [
        ("PRIMARY KEY", beklenen_pk),
        ("UNIQUE", beklenen_unique)
    ]

    for kisit_turu, beklenenler in kontroller:

        print("\n" + kisit_turu + " KONTROLU")
        print("=" * 60)

        for tablo, sutunlar in beklenenler.items():

            bulundu = False

            for anahtar, mevcut_sutunlar in mevcut_kisitlamalar.items():

                mevcut_tablo = anahtar[0]
                mevcut_tur = anahtar[1]
                ertelenebilir = anahtar[3]

                if (
                    mevcut_tablo == tablo
                    and mevcut_tur == kisit_turu
                    and set(mevcut_sutunlar) == set(sutunlar)
                    and ertelenebilir == "NO"
                ):

                    bulundu = True
                    break

            if bulundu:

                print(tablo, "-> UYGUN")
                uygun_sayisi += 1

            else:

                print(tablo, "-> EKSIK VEYA UYUMSUZ")

                hatalar.append(
                    tablo + " - " + kisit_turu
                )

    print("\nANAHTAR KONTROL SONUCU")
    print("=" * 60)

    print("Beklenen PRIMARY KEY:", len(beklenen_pk))
    print("Beklenen UNIQUE:", len(beklenen_unique))
    print("Uygun kisitlama:", uygun_sayisi)
    print("Eksik veya uyumsuz:", len(hatalar))

    for hata in hatalar:
        print("-", hata)

    return hatalar

# Beklenen FOREIGN KEY iliskileri
beklenen_fk = [

    ("tarif", "kategori_id",
     "tarif_kategorisi", "kategori_id"),

    ("tarif", "mutfak_id",
     "mutfak", "mutfak_id"),

    ("tarif_beslenme", "tarif_id",
     "tarif", "tarif_id"),

    ("tarif_beslenme", "beslenme_id",
     "beslenme_turu", "beslenme_id"),

    ("tarif_malzeme", "tarif_id",
     "tarif", "tarif_id"),

    ("tarif_malzeme", "malzeme_id",
     "malzeme", "malzeme_id"),

    ("malzeme_protein", "malzeme_id",
     "malzeme", "malzeme_id"),

    ("malzeme_protein", "protein_id",
     "protein_turu", "protein_id"),

    ("egzersiz", "spor_id",
     "spor_turu", "spor_id"),

    ("egzersiz_kas", "egzersiz_id",
     "egzersiz", "egzersiz_id"),

    ("egzersiz_kas", "kas_id",
     "kas_grubu", "kas_id"),

    ("egzersiz_ekipman", "egzersiz_id",
     "egzersiz", "egzersiz_id"),

    ("egzersiz_ekipman", "ekipman_id",
     "ekipman", "ekipman_id"),

    ("tarif_kaynak", "tarif_id",
     "tarif", "tarif_id"),

    ("egzersiz_kaynak", "egzersiz_id",
     "egzersiz", "egzersiz_id")
]


# FOREIGN KEY iliskilerini kontrol et
def foreign_key_kontrol(cursor):

    cursor.execute("""
        SELECT
            kaynak_tablo.relname,
            kaynak_sutun.attname,
            hedef_tablo.relname,
            hedef_sutun.attname

        FROM pg_constraint k

        JOIN pg_class kaynak_tablo
            ON k.conrelid = kaynak_tablo.oid

        JOIN pg_class hedef_tablo
            ON k.confrelid = hedef_tablo.oid

        JOIN pg_namespace kaynak_sema
            ON kaynak_tablo.relnamespace = kaynak_sema.oid

        JOIN pg_namespace hedef_sema
            ON hedef_tablo.relnamespace = hedef_sema.oid

        JOIN pg_attribute kaynak_sutun
            ON kaynak_sutun.attrelid = kaynak_tablo.oid
            AND kaynak_sutun.attnum = k.conkey[1]

        JOIN pg_attribute hedef_sutun
            ON hedef_sutun.attrelid = hedef_tablo.oid
            AND hedef_sutun.attnum = k.confkey[1]

        WHERE k.contype = 'f'
        AND kaynak_sema.nspname = 'public'
        AND hedef_sema.nspname = 'public'
        AND cardinality(k.conkey) = 1
        AND cardinality(k.confkey) = 1;
    """)

    mevcut_fk = cursor.fetchall()

    hatalar = []
    uygun_sayisi = 0

    print("\nFOREIGN KEY KONTROLU")
    print("=" * 60)

    for iliski in beklenen_fk:

        tablo, sutun, hedef_tablo, hedef_sutun = iliski

        aciklama = (
            tablo + "." + sutun
            + " -> "
            + hedef_tablo + "." + hedef_sutun
        )

        if iliski in mevcut_fk:

            print(aciklama, "-> UYGUN")
            uygun_sayisi += 1

        else:

            print(aciklama, "-> EKSIK VEYA UYUMSUZ")
            hatalar.append(aciklama)

    print("\nFOREIGN KEY KONTROL SONUCU")
    print("=" * 60)

    print("Beklenen FOREIGN KEY:", len(beklenen_fk))
    print("Uygun FOREIGN KEY:", uygun_sayisi)
    print("Eksik veya uyumsuz:", len(hatalar))

    for hata in hatalar:
        print("-", hata)

    return hatalar

# Ana program
if __name__ == "__main__":

    baglanti = baglanti_kur()

    try:

        baglanti.set_session(readonly=True)

        with baglanti.cursor() as cursor:

            hatalar = veri_tipi_kontrol(cursor)

            hatalar.extend(anahtar_kontrol(cursor))

            hatalar.extend(foreign_key_kontrol(cursor))

        if hatalar:

            print("\nEksik veya uyumsuz kisitlamalar var.")

        else:

            print("\nVeri tipleri ve anahtarlar uygun.")

    finally:

        baglanti.close()

        print("Veritabaninda degisiklik yapilmadi.")