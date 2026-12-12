import json
from pathlib import Path

from miktar_donustur import malzemeleri_birlestir
from miktar_donustur import isim_duzenle

klasor = Path(__file__).parent

# Web tariflerini oku
with open(
    klasor / "web_tarifler.json",
    "r",
    encoding="utf-8"
) as dosya:

    web_tarifler = json.load(dosya)

# API tariflerini oku
with open(
    klasor / "tarifler_duzenlenmis.json",
    "r",
    encoding="utf-8"
) as dosya:

    api_tarifler = json.load(dosya)

# Benzersiz malzemeleri bul
def malzemeleri_topla(tarifler):

    malzeme_isimleri = set()
    toplam = 0

    for tarif in tarifler:

        if tarif.get("kontrol_durumu") == "aktarim_bekliyor":
            continue

        malzemeler = malzemeleri_birlestir(
            tarif["malzemeler"]
        )

        for malzeme in malzemeler:

            ad = isim_duzenle(malzeme["ad"])

            malzeme_isimleri.add(ad)
            toplam += 1

    return malzeme_isimleri, toplam


web_malzemeler, web_toplam = malzemeleri_topla(
    web_tarifler
)

api_malzemeler, api_toplam = malzemeleri_topla(
    api_tarifler
)

# Iki kaynaktaki malzemeleri birlestir
tum_malzemeler = web_malzemeler.union(api_malzemeler)

# Ortak malzemeleri bul
ortak_malzemeler = web_malzemeler.intersection(
    api_malzemeler
)

print("BENZERSIZ MALZEME LISTESI")
print("=" * 60)

for sira, malzeme in enumerate(sorted(tum_malzemeler), 1):

    print(sira, "-", malzeme)


print("\nORTAK MALZEMELER")
print("=" * 60)

for malzeme in sorted(ortak_malzemeler):

    print("-", malzeme)


print("\nGENEL KONTROL SONUCU")
print("=" * 60)

print("Web malzeme kaydi:", web_toplam)
print("API malzeme kaydi:", api_toplam)
print("Toplam malzeme kaydi:", web_toplam + api_toplam)

print("Benzersiz web malzemesi:", len(web_malzemeler))
print("Benzersiz API malzemesi:", len(api_malzemeler))
print("Ortak malzeme:", len(ortak_malzemeler))
print("Toplam benzersiz malzeme:", len(tum_malzemeler))