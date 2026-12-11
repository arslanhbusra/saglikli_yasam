
from decimal import Decimal, ROUND_HALF_UP

from db_connection import test_baglantisi_kur
from api_tarif_hazirla import api_tariflerini_hazirla
from kaynak_sql import kaynak_hazirla
from protein_eslestir import protein_eslestirme
from api_tarif_rollback_test import test_host
from api_tarif_commit_test import kaynaklari_kontrol_et


# PostgreSQL miktar hassasiyetine uygun donustur
def miktari_yuvarla(miktar):

    if miktar is None:
        return None

    return Decimal(str(miktar)).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


# Tek bir tarifi kontrol et
def tarifi_dogrula(cursor, kayit):

    hatalar = []

    kaynak = kaynak_hazirla(kayit["kaynak_kaydi"])

    # Temel tarif ve kaynak bilgilerini getir
    cursor.execute("""
        SELECT
            t.tarif_id,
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
        WHERE k.kaynak = 'TheMealDB'
            AND k.kaynak_id = %s;
    """, (kaynak["kaynak_id"],))

    sonuc = cursor.fetchone()

    if sonuc is None:
        return ["Tarif veya kaynak kaydi bulunamadi."]

    tarif_id = sonuc[0]

    # Temel tarif bilgilerini kontrol et
    beklenen_bilgiler = (
        kayit["tarif_adi"],
        kayit["yapilis"],
        kayit["kategori"],
        kayit["mutfak"],
        kayit["gorsel_url"],
        kaynak["kaynak_url"],
        kaynak["lisans"],
        kaynak["yazar"]
    )

    if sonuc[1:] != beklenen_bilgiler:
        hatalar.append("Tarif veya kaynak bilgileri")

    # Malzeme iliskilerini getir
    cursor.execute("""
        SELECT m.ad, tm.miktar, tm.birim
        FROM public.tarif_malzeme tm
        JOIN public.malzeme m
            ON tm.malzeme_id = m.malzeme_id
        WHERE tm.tarif_id = %s;
    """, (tarif_id,))

    mevcut_malzemeler = set(cursor.fetchall())

    beklenen_malzemeler = set()

    for malzeme in kayit["malzemeler"]:

        beklenen_malzemeler.add((
            malzeme["ad"],
            miktari_yuvarla(malzeme["miktar"]),
            malzeme["birim"]
        ))

    if mevcut_malzemeler != beklenen_malzemeler:

        hatalar.append("Malzeme iliskileri")

        print(
            "Eksik veya farkli:",
            beklenen_malzemeler - mevcut_malzemeler
        )

        print(
            "Beklenmeyen:",
            mevcut_malzemeler - beklenen_malzemeler
        )

    # Beslenme iliskilerini getir
    cursor.execute("""
        SELECT b.ad
        FROM public.tarif_beslenme tb
        JOIN public.beslenme_turu b
            ON tb.beslenme_id = b.beslenme_id
        WHERE tb.tarif_id = %s;
    """, (tarif_id,))

    mevcut_beslenmeler = set(
        satir[0] for satir in cursor.fetchall()
    )

    beklenen_beslenmeler = set(
        kayit["beslenme_turleri"]
    )

    if mevcut_beslenmeler != beklenen_beslenmeler:
        hatalar.append("Beslenme iliskileri")

    # Protein iliskilerini getir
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

    mevcut_proteinler = set(cursor.fetchall())

    beklenen_proteinler = set()

    for malzeme in kayit["malzemeler"]:

        ad = malzeme["ad"]

        if ad in protein_eslestirme:

            beklenen_proteinler.add((
                ad,
                protein_eslestirme[ad]
            ))

    if mevcut_proteinler != beklenen_proteinler:
        hatalar.append("Protein iliskileri")

    return hatalar


# Ana program
if __name__ == "__main__":

    tarifler = api_tariflerini_hazirla()

    if len(tarifler) != 6:
        raise ValueError("Beklenen tarif sayisi 6.")

    baglanti = test_baglantisi_kur(test_host)

    hatali_tarif = 0

    try:

        baglanti.set_session(readonly=True)

        with baglanti.cursor() as cursor:

            print("\nAPI TARIF ILISKI KONTROLU")
            print("=" * 60)

            for tarif in tarifler:

                hatalar = tarifi_dogrula(
                    cursor,
                    tarif
                )

                if hatalar:

                    hatali_tarif += 1

                    print(
                        tarif["tarif_adi"],
                        "-> UYUMSUZ"
                    )

                    for hata in hatalar:
                        print("  Hata:", hata)

                else:

                    print(
                        tarif["tarif_adi"],
                        "-> UYGUN"
                    )

            # Kaynak ID listesi birebir uyusuyor mu?
            api_sayisi = kaynaklari_kontrol_et(
                cursor,
                tarifler
            )

        print("\nGENEL KONTROL SONUCU")
        print("=" * 60)

        print("Kontrol edilen tarif:", len(tarifler))

        print(
            "Uygun tarif:",
            len(tarifler) - hatali_tarif
        )

        print("Hatali tarif:", hatali_tarif)
        print("Veritabanindaki API tarifi:", api_sayisi)

        if hatali_tarif:
            raise ValueError("Tarif kontrolu basarisiz.")

        print("Kaynak ID listesi uygun.")
        print("Tum API tarifleri ve iliskileri uygun.")

    finally:

        baglanti.close()

        print("Veritabaninda degisiklik yapilmadi.")
