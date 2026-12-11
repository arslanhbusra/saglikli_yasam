import json
from pathlib import Path

from db_connection import baglanti_kur
from aktarim_ortak import kayit_id_getir

from miktar_donustur import isim_duzenle
from miktar_donustur import miktar_donustur
from miktar_donustur import malzemeleri_birlestir


# JSON dosyasini oku
def json_oku(dosya_adi):

    yol = Path(__file__).parent / dosya_adi

    with open(yol, "r", encoding="utf-8") as dosya:
        return json.load(dosya)


# Tarifi SQL aktarimina hazirla
def tarif_hazirla(tarif):

    malzemeler = []

    birlesik_malzemeler = malzemeleri_birlestir(
        tarif["malzemeler"]
    )

    for malzeme in birlesik_malzemeler:

        ad = isim_duzenle(malzeme["ad"])

        miktar, birim = miktar_donustur(
            malzeme["miktar"],
            malzeme["birim"]
        )

        malzemeler.append({
            "ad": ad,
            "miktar": miktar,
            "birim": birim
        })

    beslenme_turleri = []

    for beslenme in tarif["beslenme_turleri"]:

        beslenme = isim_duzenle(beslenme)

        if beslenme not in beslenme_turleri:
            beslenme_turleri.append(beslenme)

    if "vegan" in beslenme_turleri:

        if "vejetaryen" not in beslenme_turleri:
            beslenme_turleri.append("vejetaryen")

    mutfak = tarif["mutfak"]

    if mutfak is not None:
        mutfak = isim_duzenle(mutfak)

    return {
        "tarif_adi": tarif["tarif_adi"],
        "kategori": isim_duzenle(tarif["kategori"]),
        "mutfak": mutfak,
        "yapilis": tarif["yapilis"],
        "gorsel_url": None,
        "beslenme_turleri": beslenme_turleri,
        "malzemeler": malzemeler,
        "kaynak_kaydi": tarif
    }


if __name__ == "__main__":

    web_tarifler = json_oku("web_tarifler.json")

    api_tarifler = json_oku(
        "tarifler_duzenlenmis.json"
    )

    tum_tarifler = web_tarifler + api_tarifler

    baglanti = baglanti_kur()
    baglanti.set_session(readonly=True)

    cursor = baglanti.cursor()

    hazirlananlar = []

    yeni_mutfaklar = set()
    tum_malzemeler = set()
    eksik_kategoriler = set()
    eksik_beslenme = set()

    malzeme_sayisi = 0
    beslenme_sayisi = 0
    bekleyen_sayisi = 0

    print("TARIF AKTARIM PLANI")
    print("=" * 60)

    for tarif in tum_tarifler:

        print("\nTarif:", tarif["tarif_adi"])

        if tarif.get("kontrol_durumu") == "aktarim_bekliyor":

            print("Durum: AKTARIM BEKLIYOR")
            bekleyen_sayisi += 1
            continue

        kayit = tarif_hazirla(tarif)

        hazirlananlar.append(kayit)

        # Kategori kontrolu
        kategori_id = kayit_id_getir(
            cursor,
            "tarif_kategorisi",
            kayit["kategori"]
        )

        if kategori_id is None:
            eksik_kategoriler.add(kayit["kategori"])

        print("Kategori ID:", kategori_id)

        # Mutfak kontrolu
        if kayit["mutfak"] is None:

            print("Mutfak: NULL")

        else:

            mutfak_id = kayit_id_getir(
                cursor,
                "mutfak",
                kayit["mutfak"]
            )

            if mutfak_id is None:

                yeni_mutfaklar.add(kayit["mutfak"])

                print("Yeni mutfak:", kayit["mutfak"])

            else:

                print("Mutfak ID:", mutfak_id)

        # Malzemeleri kontrol et
        for malzeme in kayit["malzemeler"]:

            tum_malzemeler.add(malzeme["ad"])
            malzeme_sayisi += 1

        print("Malzeme sayisi:", len(kayit["malzemeler"]))

        # Beslenme turlerini kontrol et
        for beslenme in kayit["beslenme_turleri"]:

            beslenme_id = kayit_id_getir(
                cursor,
                "beslenme_turu",
                beslenme
            )

            if beslenme_id is None:
                eksik_beslenme.add(beslenme)

            beslenme_sayisi += 1

        print("Beslenme turleri:", kayit["beslenme_turleri"])

    # Veritabanindaki mevcut tarifleri getir
    cursor.execute("""
        SELECT tarif_id, tarif_adi, yapilis
        FROM public.tarif;
    """)

    mevcut_tarifler = cursor.fetchall()

    cakisan_tarifler = []

    print("\nMEVCUT TARIF KONTROLU")
    print("=" * 60)

    for kayit in hazirlananlar:

        for tarif_id, tarif_adi, yapilis in mevcut_tarifler:

            if isim_duzenle(tarif_adi) == isim_duzenle(
                kayit["tarif_adi"]
            ):

                cakisan_tarifler.append(kayit["tarif_adi"])

                print("Mevcut tarif:", tarif_adi)
                print("Tarif ID:", tarif_id)

                eski_yapilis = " ".join(yapilis.split())

                yeni_yapilis = " ".join(
                    kayit["yapilis"].split()
                )

                if eski_yapilis == yeni_yapilis:
                    print("Yapilis bilgisi ayni.")

                else:
                    print("UYARI: Yapilis bilgisi farkli.")

    print("\nGENEL AKTARIM PLANI")
    print("=" * 60)

    print("Web tarifi:", len(web_tarifler))
    print("Toplam API tarifi:", len(api_tarifler))
    print("Bekletilen tarif:", bekleyen_sayisi)
    print("Hazirlanan tarif:", len(hazirlananlar))
    print("Malzeme iliskisi:", malzeme_sayisi)
    print("Benzersiz malzeme:", len(tum_malzemeler))
    print("Beslenme iliskisi:", beslenme_sayisi)
    print("Yeni mutfak:", len(yeni_mutfaklar))
    print("Eksik kategori:", len(eksik_kategoriler))
    print("Eksik beslenme turu:", len(eksik_beslenme))
    print("Mevcut tarif sayisi:", len(mevcut_tarifler))
    print("Mevcut tarifle isim cakismasi:", len(cakisan_tarifler))

    cursor.close()
    baglanti.close()

    print("\nVeritabaninda degisiklik yapilmadi.")