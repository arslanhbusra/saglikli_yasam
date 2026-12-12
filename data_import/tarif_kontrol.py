import json
from pathlib import Path

from miktar_donustur import miktar_donustur
from miktar_donustur import malzemeleri_birlestir
from miktar_donustur import isim_duzenle

# JSON dosyasini oku
dosya_yolu = Path(__file__).parent / "tarifler_duzenlenmis.json"

with open(dosya_yolu, "r", encoding="utf-8") as dosya:
    tarifler = json.load(dosya)

toplam_malzeme = 0
sayisal_miktar = 0
null_miktar = 0
hata_sayisi = 0
tekrar_sayisi = 0

print("TARIF MALZEME KONTROLU")
print("=" * 60)

for tarif in tarifler:

    print("\nTarif:", tarif["tarif_adi"])
    print("-" * 60)

    kullanilan_malzemeler = []

    # Tekrarlanan malzemeleri birlestir
    malzemeler = malzemeleri_birlestir(tarif["malzemeler"])

    for malzeme in malzemeler:

        toplam_malzeme += 1

        # Turkce karakterleri duzenle
        ad = isim_duzenle(malzeme["ad"])
        miktar = malzeme["miktar"]
        birim = malzeme["birim"]

        # Tekrarlanan malzemeleri kontrol et
        if ad in kullanilan_malzemeler:
            print("UYARI: Tekrarlanan malzeme:", ad)
            tekrar_sayisi += 1
        else:
            kullanilan_malzemeler.append(ad)

        # Miktari donustur
        try:
            yeni_miktar, yeni_birim = miktar_donustur(
                miktar, birim
            )

            if yeni_miktar is None:
                null_miktar += 1
            else:
                sayisal_miktar += 1

            print(
                ad, "|",
                miktar, birim, "->",
                yeni_miktar, yeni_birim
            )

        except (ValueError, ArithmeticError) as hata:

            print("HATA:", ad, hata)
            hata_sayisi += 1


print("\nGENEL KONTROL SONUCU")
print("=" * 60)

print("Toplam tarif:", len(tarifler))
print("Toplam malzeme:", toplam_malzeme)
print("Sayisal miktar:", sayisal_miktar)
print("NULL miktar:", null_miktar)
print("Donusum hatasi:", hata_sayisi)
print("Tekrarlanan malzeme:", tekrar_sayisi)