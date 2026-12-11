from psycopg2 import sql
from db_connection import baglanti_kur


# Referans tablolarinin sutun bilgileri
tablo_bilgileri = {
    "tarif_kategorisi": ("kategori_id", "kategori_adi"),
    "mutfak": ("mutfak_id", "ad"),
    "beslenme_turu": ("beslenme_id", "ad"),
    "malzeme": ("malzeme_id", "ad"),
    "protein_turu": ("protein_id", "ad"),
    "spor_turu": ("spor_id", "ad"),
    "kas_grubu": ("kas_id", "ad"),
    "ekipman": ("ekipman_id", "ad")
}


# Isme gore kaydin ID degerini bul
def kayit_id_getir(cursor, tablo, ad):

    id_sutunu, ad_sutunu = tablo_bilgileri[tablo]

    sorgu = sql.SQL(
        "SELECT {} FROM public.{} WHERE {} = %s"
    ).format(
        sql.Identifier(id_sutunu),
        sql.Identifier(tablo),
        sql.Identifier(ad_sutunu)
    )

    cursor.execute(sorgu, (ad,))

    sonuclar = cursor.fetchmany(2)

    if len(sonuclar) == 0:
        return None

    if len(sonuclar) > 1:
        raise ValueError("Tekrarlanan kayit: " + ad)

    return sonuclar[0][0]


# Kayit varsa ID getir, yoksa yeni kayit ekle
def kayit_getir_veya_ekle(cursor, tablo, ad, deneme=True):

    izinli_tablolar = [
        "mutfak",
        "kas_grubu",
        "malzeme"
    ]

    if tablo not in izinli_tablolar:
        raise ValueError("Bu tabloya ekleme yapilamaz.")

    if not ad or not ad.strip():
        raise ValueError("Kayit adi bos olamaz.")

    kayit_id = kayit_id_getir(cursor, tablo, ad)

    if kayit_id is not None:
        return kayit_id

    # Deneme modunda veritabanini degistirme
    if deneme:
        print("Yeni kayit gerekli:", tablo, "-", ad)
        return None

    id_sutunu, ad_sutunu = tablo_bilgileri[tablo]

    sorgu = sql.SQL("""
        INSERT INTO public.{} ({})
        VALUES (%s)
        ON CONFLICT ({}) DO NOTHING
        RETURNING {};
    """).format(
        sql.Identifier(tablo),
        sql.Identifier(ad_sutunu),
        sql.Identifier(ad_sutunu),
        sql.Identifier(id_sutunu)
    )

    cursor.execute(sorgu, (ad,))

    sonuc = cursor.fetchone()

    if sonuc is not None:
        return sonuc[0]

    # Kayit baska bir islem tarafindan eklenmisse
    return kayit_id_getir(cursor, tablo, ad)


# Fonksiyonlari test et
if __name__ == "__main__":

    baglanti = baglanti_kur()
    baglanti.set_session(readonly=True)

    cursor = baglanti.cursor()

    print("REFERANS KAYDI TESTI")
    print("=" * 60)

    testler = [
        ("mutfak", "italyan"),
        ("mutfak", "tunus"),
        ("kas_grubu", "göğüs"),
        ("kas_grubu", "triseps"),
        ("kas_grubu", "kol"),
        ("malzeme", "zeytinyağı")
    ]

    for tablo, ad in testler:

        kayit_id = kayit_getir_veya_ekle(
            cursor, tablo, ad
        )

        print(tablo, "|", ad, "->", kayit_id)

    cursor.close()
    baglanti.close()

    print("\nDeneme tamamlandi.")
    print("Veritabaninda degisiklik yapilmadi.")