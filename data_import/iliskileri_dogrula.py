from db_connection import test_baglantisi_kur
from aktarim_baslat import verileri_hazirla
from protein_eslestir import protein_eslestirme


# Sorgu sonucunu kume olarak getir
def iliskileri_getir(cursor, sorgu, kayit_id):

    cursor.execute(sorgu, (kayit_id,))

    return set(cursor.fetchall())


# Tarif iliskilerini kontrol et
def tarifleri_dogrula(cursor, tarifler):

    hatalar = []

    print("\nTARIF ILISKILERI")
    print("=" * 60)

    for tarif in tarifler:

        ad = tarif["tarif_adi"]

        cursor.execute("""
            SELECT tarif_id
            FROM public.tarif_kaynak
            WHERE kaynak = 'bebu_web'
            AND kaynak_id = %s;
        """, (
            str(tarif["kaynak_kaydi"]["kaynak_id"]),
        ))

        sonuc = cursor.fetchone()

        if sonuc is None:
            hatalar.append(ad + " - kaynak")
            continue

        tarif_id = sonuc[0]

        beklenen_malzemeler = set()

        for malzeme in tarif["malzemeler"]:

            beklenen_malzemeler.add((
                malzeme["ad"],
                malzeme["miktar"],
                malzeme["birim"]
            ))

        mevcut_malzemeler = iliskileri_getir(
            cursor,
            """
            SELECT m.ad, tm.miktar, tm.birim
            FROM public.tarif_malzeme tm
            JOIN public.malzeme m
                ON tm.malzeme_id = m.malzeme_id
            WHERE tm.tarif_id = %s;
            """,
            tarif_id
        )

        beklenen_beslenme = set()

        for tur in tarif["beslenme_turleri"]:
            beklenen_beslenme.add((tur,))

        mevcut_beslenme = iliskileri_getir(
            cursor,
            """
            SELECT b.ad
            FROM public.tarif_beslenme tb
            JOIN public.beslenme_turu b
                ON tb.beslenme_id = b.beslenme_id
            WHERE tb.tarif_id = %s;
            """,
            tarif_id
        )

        if (
            beklenen_malzemeler == mevcut_malzemeler
            and beklenen_beslenme == mevcut_beslenme
        ):

            print(ad, "-> UYGUN")

        else:

            print(ad, "-> UYUMSUZ")
            hatalar.append(ad)

    return hatalar


# Egzersiz iliskilerini kontrol et
def egzersizleri_dogrula(cursor, egzersizler):

    hatalar = []

    print("\nEGZERSIZ ILISKILERI")
    print("=" * 60)

    for egzersiz in egzersizler:

        ad = egzersiz["ad"]

        cursor.execute("""
            SELECT egzersiz_id
            FROM public.egzersiz_kaynak
            WHERE kaynak = 'bebu_web'
            AND kaynak_id = %s;
        """, (
            str(egzersiz["kaynak_kaydi"]["kaynak_id"]),
        ))

        sonuc = cursor.fetchone()

        if sonuc is None:
            hatalar.append(ad + " - kaynak")
            continue

        egzersiz_id = sonuc[0]

        beklenen_kaslar = set()

        for kas in egzersiz["kaslar"]:
            beklenen_kaslar.add((kas,))

        mevcut_kaslar = iliskileri_getir(
            cursor,
            """
            SELECT k.ad
            FROM public.egzersiz_kas ek
            JOIN public.kas_grubu k
                ON ek.kas_id = k.kas_id
            WHERE ek.egzersiz_id = %s;
            """,
            egzersiz_id
        )

        beklenen_ekipmanlar = set()

        for ekipman in egzersiz["ekipmanlar"]:
            beklenen_ekipmanlar.add((ekipman,))

        mevcut_ekipmanlar = iliskileri_getir(
            cursor,
            """
            SELECT e.ad
            FROM public.egzersiz_ekipman ee
            JOIN public.ekipman e
                ON ee.ekipman_id = e.ekipman_id
            WHERE ee.egzersiz_id = %s;
            """,
            egzersiz_id
        )

        if (
            beklenen_kaslar == mevcut_kaslar
            and beklenen_ekipmanlar == mevcut_ekipmanlar
        ):

            print(ad, "-> UYGUN")

        else:

            print(ad, "-> UYUMSUZ")
            hatalar.append(ad)

    return hatalar


# Protein iliskilerini kontrol et
def proteinleri_dogrula(cursor, tarifler):

    beklenen = set()

    for tarif in tarifler:

        for malzeme in tarif["malzemeler"]:

            ad = malzeme["ad"]

            if ad in protein_eslestirme:

                beklenen.add((
                    ad,
                    protein_eslestirme[ad]
                ))

    cursor.execute("""
        SELECT m.ad, p.ad
        FROM public.malzeme_protein mp
        JOIN public.malzeme m
            ON mp.malzeme_id = m.malzeme_id
        JOIN public.protein_turu p
            ON mp.protein_id = p.protein_id;
    """)

    mevcut = set(cursor.fetchall())

    print("\nPROTEIN ILISKILERI")
    print("=" * 60)

    print("Beklenen:", len(beklenen))
    print("Mevcut:", len(mevcut))

    if beklenen == mevcut:

        print("Protein iliskileri uygun.")
        return []

    return ["Protein iliskileri uyumsuz."]


# Ana program
if __name__ == "__main__":

    tarifler, egzersizler = verileri_hazirla()

    baglanti = test_baglantisi_kur(
        "ep-lucky-rain-bjxg4gh4.c-3.eu-west-2.aws.neon.tech"
    )

    try:

        baglanti.set_session(readonly=True)

        with baglanti.cursor() as cursor:

            hatalar = tarifleri_dogrula(
                cursor, tarifler
            )

            hatalar.extend(
                egzersizleri_dogrula(cursor, egzersizler)
            )

            hatalar.extend(
                proteinleri_dogrula(cursor, tarifler)
            )

        print("\nGENEL KONTROL SONUCU")
        print("=" * 60)

        print("Kontrol edilen tarif:", len(tarifler))
        print("Kontrol edilen egzersiz:", len(egzersizler))
        print("Tespit edilen sorun:", len(hatalar))

        if hatalar:

            for hata in hatalar:
                print("-", hata)

        else:

            print("Tum iliski kontrolleri basarili.")

    finally:

        baglanti.close()
        print("Veritabaninda degisiklik yapilmadi.")