
from tarif_aktar import json_oku
from tarif_aktar import tarif_hazirla
from kaynak_sql import kaynak_hazirla


# API tariflerini SQL aktarimina hazirla
def api_tariflerini_hazirla():

    tarifler = json_oku("tarifler_test_adaylari.json")

    izinli_idler = [
        "52771",
        "53491",
        "53467",
        "52854",
        "53080",
        "52855"
    ]

    hazir_tarifler = []
    kaynak_idler = []

    for tarif in tarifler:

        kaynak_id = str(tarif["kaynak_id"])

        if tarif.get("kaynak") != "TheMealDB":
            raise ValueError("Bilinmeyen tarif kaynagi.")

        if kaynak_id not in izinli_idler:
            raise ValueError("Tarif test listesinde bulunmuyor.")

        if kaynak_id in kaynak_idler:
            raise ValueError("Tekrarlanan tarif ID.")

        if tarif.get("kontrol_durumu") != "ozgun_metin_hazir":
            raise ValueError("Tarif hazir degil.")

        if tarif.get("gorsel_url"):
            raise ValueError("Gorsel kullanim hakki dogrulanmamis.")

        yeni_tarif = tarif.copy()

        yeni_tarif["aktarim_durumu"] = "test_adayi"

        # Orijinal kaynak varsa onu kullan
        if yeni_tarif.get("orijinal_kaynak"):

            yeni_tarif["kaynak_url"] = (
                yeni_tarif["orijinal_kaynak"]
            )

        if not yeni_tarif.get("kaynak_url"):
            raise ValueError("Kaynak URL eksik.")

        # Kaynak bilgilerini kontrol et
        kaynak_hazirla(yeni_tarif)

        # SQL alanlarina uygun hale getir
        kayit = tarif_hazirla(yeni_tarif)

        hazir_tarifler.append(kayit)
        kaynak_idler.append(kaynak_id)

    if set(kaynak_idler) != set(izinli_idler):
        raise ValueError("Beklenen tarifler eksik.")

    return hazir_tarifler


# Ana program
if __name__ == "__main__":

    tarifler = api_tariflerini_hazirla()

    malzeme_sayisi = 0
    beslenme_sayisi = 0
    miktari_belirsiz = 0
    mutfagi_belirsiz = 0

    print("\nAPI TARIF AKTARIM HAZIRLIGI")
    print("=" * 60)

    for tarif in tarifler:

        print("\nTarif:", tarif["tarif_adi"])
        print("Kategori:", tarif["kategori"])
        print("Mutfak:", tarif["mutfak"])
        print("Beslenme:", tarif["beslenme_turleri"])
        print("Malzeme sayisi:", len(tarif["malzemeler"]))

        kaynak = kaynak_hazirla(tarif["kaynak_kaydi"])

        print("Kaynak ID:", kaynak["kaynak_id"])
        print("Kaynak URL:", kaynak["kaynak_url"])

        malzeme_sayisi += len(tarif["malzemeler"])

        beslenme_sayisi += len(
            tarif["beslenme_turleri"]
        )

        if tarif["mutfak"] is None:
            mutfagi_belirsiz += 1

        for malzeme in tarif["malzemeler"]:

            if malzeme["miktar"] is None:
                miktari_belirsiz += 1

            print(
                "-", malzeme["ad"],
                "|", malzeme["miktar"],
                "|", malzeme["birim"]
            )

        print("Durum: TEST ADAYI")

    print("\nGENEL SONUC")
    print("=" * 60)

    print("Hazir tarif:", len(tarifler))
    print("Malzeme iliskisi:", malzeme_sayisi)
    print("Beslenme iliskisi:", beslenme_sayisi)
    print("Miktari belirsiz malzeme:", miktari_belirsiz)
    print("Mutfagi belirsiz tarif:", mutfagi_belirsiz)

    print("Veritabaninda degisiklik yapilmadi.")
