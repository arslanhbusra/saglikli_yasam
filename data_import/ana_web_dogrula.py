
from decimal import Decimal, ROUND_HALF_UP

from ana_web_rollback_test import ana_baglanti_kur
from ana_web_commit import kaynaklari_kontrol_et

from aktarim_baslat import verileri_hazirla
from kaynak_sql import kaynak_hazirla
from protein_eslestir import protein_eslestirme


# Miktari PostgreSQL hassasiyetine uygun hale getir
def miktari_yuvarla(miktar):

    if miktar is None:
        return None

    return Decimal(str(miktar)).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


# Tarif bilgilerini ve iliskilerini kontrol et
def tarif_dogrula(cursor, kayit):

    kaynak = kaynak_hazirla(kayit["kaynak_kaydi"])

    cursor.execute("""
        SELECT t.tarif_id,
               t.tarif_adi,
               t.yapilis,
               tk.kategori_adi,
               m.ad,
               t.gorsel_url,
               k.kaynak_url,
               k.lisans,
               k.yazar
        FROM public.tarif t
        JOIN public.tarif_kategorisi tk
            ON t.kategori_id = tk.kategori_id
        LEFT JOIN public.mutfak m
            ON t.mutfak_id = m.mutfak_id
        JOIN public.tarif_kaynak k
            ON t.tarif_id = k.tarif_id
        WHERE k.kaynak = 'bebu_web'
          AND k.kaynak_id = %s;
    """, (kaynak["kaynak_id"],))

    sonuc = cursor.fetchone()

    if sonuc is None:
        return ["Tarif bulunamadi."]

    tarif_id = sonuc[0]
    hatalar = []

    beklenen = (
        kayit["tarif_adi"],
        " ".join(kayit["yapilis"].split()),
        kayit["kategori"],
        kayit["mutfak"],
        kayit["gorsel_url"],
        kaynak["kaynak_url"],
        kaynak["lisans"],
        kaynak["yazar"]
    )

    mevcut = (
        sonuc[1],
        " ".join(sonuc[2].split()),
        *sonuc[3:]
    )

    if mevcut != beklenen:
        hatalar.append("Tarif veya kaynak bilgileri")

    # Malzeme iliskileri
    cursor.execute("""
        SELECT m.ad, tm.miktar, tm.birim
        FROM public.tarif_malzeme tm
        JOIN public.malzeme m
            ON tm.malzeme_id = m.malzeme_id
        WHERE tm.tarif_id = %s;
    """, (tarif_id,))

    mevcut = set(cursor.fetchall())

    beklenen = set()

    for malzeme in kayit["malzemeler"]:

        beklenen.add((
            malzeme["ad"],
            miktari_yuvarla(malzeme["miktar"]),
            malzeme["birim"]
        ))

    if mevcut != beklenen:
        hatalar.append("Malzeme iliskileri")

    # Beslenme iliskileri
    cursor.execute("""
        SELECT b.ad
        FROM public.tarif_beslenme tb
        JOIN public.beslenme_turu b
            ON tb.beslenme_id = b.beslenme_id
        WHERE tb.tarif_id = %s;
    """, (tarif_id,))

    mevcut = set(
        satir[0] for satir in cursor.fetchall()
    )

    beklenen = set(kayit["beslenme_turleri"])

    if mevcut != beklenen:
        hatalar.append("Beslenme iliskileri")

    # Protein iliskileri
    cursor.execute("""
        SELECT m.ad, p.ad
        FROM public.tarif_malzeme tm
        JOIN public.malzeme m
            ON tm.malzeme_id = m.malzeme_id
        JOIN public.malzeme_protein mp
            ON m.malzeme_id = mp.malzeme_id
        JOIN public.protein_turu p
            ON mp.protein_id = p.protein_id
        WHERE tm.tarif_id = %s;
    """, (tarif_id,))

    mevcut = set(cursor.fetchall())

    beklenen = set()

    for malzeme in kayit["malzemeler"]:

        ad = malzeme["ad"]

        if ad in protein_eslestirme:

            beklenen.add((
                ad,
                protein_eslestirme[ad]
            ))

    if mevcut != beklenen:
        hatalar.append("Protein iliskileri")

    return hatalar


# Egzersiz bilgilerini ve iliskilerini kontrol et
def egzersiz_dogrula(cursor, kayit):

    kaynak = kaynak_hazirla(kayit["kaynak_kaydi"])

    cursor.execute("""
        SELECT e.egzersiz_id,
               e.ad,
               e.aciklama,
               s.ad,
               k.kaynak_url,
               k.lisans,
               k.yazar,
               k.yazar_gecmisi,
               k.ekipman_durumu
        FROM public.egzersiz e
        JOIN public.spor_turu s
            ON e.spor_id = s.spor_id
        JOIN public.egzersiz_kaynak k
            ON e.egzersiz_id = k.egzersiz_id
        WHERE k.kaynak = 'bebu_web'
          AND k.kaynak_id = %s;
    """, (kaynak["kaynak_id"],))

    sonuc = cursor.fetchone()

    if sonuc is None:
        return ["Egzersiz bulunamadi."]

    egzersiz_id = sonuc[0]
    hatalar = []

    beklenen = (
        kayit["ad"],
        kayit["aciklama"],
        kayit["spor_turu"],
        kaynak["kaynak_url"],
        kaynak["lisans"],
        kaynak["yazar"],
        kaynak["yazar_gecmisi"],
        kaynak["ekipman_durumu"]
    )

    if sonuc[1:] != beklenen:
        hatalar.append("Egzersiz veya kaynak bilgileri")

    # Kas grubu iliskileri
    cursor.execute("""
        SELECT k.ad
        FROM public.egzersiz_kas ek
        JOIN public.kas_grubu k
            ON ek.kas_id = k.kas_id
        WHERE ek.egzersiz_id = %s;
    """, (egzersiz_id,))

    mevcut = set(
        satir[0] for satir in cursor.fetchall()
    )

    if mevcut != set(kayit["kaslar"]):
        hatalar.append("Kas grubu iliskileri")

    # Ekipman iliskileri
    cursor.execute("""
        SELECT e.ad
        FROM public.egzersiz_ekipman ee
        JOIN public.ekipman e
            ON ee.ekipman_id = e.ekipman_id
        WHERE ee.egzersiz_id = %s;
    """, (egzersiz_id,))

    mevcut = set(
        satir[0] for satir in cursor.fetchall()
    )

    if mevcut != set(kayit["ekipmanlar"]):
        hatalar.append("Ekipman iliskileri")

    return hatalar


# Ana program
if __name__ == "__main__":

    tarifler, egzersizler = verileri_hazirla()

    if len(tarifler) != 6 or len(egzersizler) != 8:
        raise ValueError("Web veri sayilari uyumsuz.")

    baglanti = ana_baglanti_kur()

    hatali_tarif = 0
    hatali_egzersiz = 0

    try:

        baglanti.set_session(
            isolation_level="REPEATABLE READ",
            readonly=True,
            autocommit=False
        )

        with baglanti.cursor() as cursor:

            kaynaklari_kontrol_et(
                cursor,
                tarifler,
                egzersizler
            )

            print("\nWEB TARIF KONTROLU")
            print("=" * 60)

            for tarif in tarifler:

                hatalar = tarif_dogrula(cursor, tarif)

                if hatalar:
                    hatali_tarif += 1

                print(
                    tarif["tarif_adi"],
                    "->",
                    "UYUMSUZ" if hatalar else "UYGUN"
                )

                for hata in hatalar:
                    print("  Hata:", hata)

            print("\nWEB EGZERSIZ KONTROLU")
            print("=" * 60)

            for egzersiz in egzersizler:

                hatalar = egzersiz_dogrula(
                    cursor,
                    egzersiz
                )

                if hatalar:
                    hatali_egzersiz += 1

                print(
                    egzersiz["ad"],
                    "->",
                    "UYUMSUZ" if hatalar else "UYGUN"
                )

                for hata in hatalar:
                    print("  Hata:", hata)

        print("\nGENEL SONUC")
        print("=" * 60)

        print("Kontrol edilen tarif:", len(tarifler))
        print("Hatali tarif:", hatali_tarif)

        print("Kontrol edilen egzersiz:", len(egzersizler))
        print("Hatali egzersiz:", hatali_egzersiz)

        if hatali_tarif or hatali_egzersiz:

            raise ValueError("Icerik kontrolu basarisiz.")

        print("Tum web verileri ve iliskileri uygun.")
        print("Ana veritabani web aktarimi dogrulandi.")

    finally:

        baglanti.rollback()
        baglanti.close()

        print("Veritabaninda degisiklik yapilmadi.")
