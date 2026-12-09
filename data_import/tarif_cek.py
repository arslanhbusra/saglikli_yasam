import requests
import json
from pathlib import Path

# API adresi
url = "https://www.themealdb.com/api/json/v1/1/search.php"

# Aranacak tarifler
aranacaklar = [
    "Arrabiata",
    "Salad",
    "Soup",
    "Pancakes"
]

tum_tarifler = []
eklenen_idler = []

for kelime in aranacaklar:

    print("Araniyor:", kelime)

    cevap = requests.get(
        url,
        params={"s": kelime},
        timeout=30
    )

    if cevap.status_code == 200:

        veriler = cevap.json()
        tarifler = veriler.get("meals") or []

        # Her aramadan en fazla 3 tarif al
        for tarif in tarifler[:3]:

            kaynak_id = tarif["idMeal"]

            if kaynak_id in eklenen_idler:
                continue

            malzemeler = []

            for i in range(1, 21):

                malzeme = tarif.get(
                    "strIngredient" + str(i)
                )

                miktar = tarif.get(
                    "strMeasure" + str(i)
                )

                if malzeme and malzeme.strip():

                    malzemeler.append({
                        "ad": malzeme.strip(),
                        "miktar": (miktar or "").strip()
                    })

            yeni_tarif = {
                "kaynak_id": kaynak_id,
                "tarif_adi": tarif["strMeal"],
                "kategori": tarif["strCategory"],
                "mutfak": tarif["strArea"],
                "yapilis": tarif["strInstructions"],
                "gorsel_url": tarif["strMealThumb"],
                "malzemeler": malzemeler
            }

            tum_tarifler.append(yeni_tarif)
            eklenen_idler.append(kaynak_id)

            print("Eklendi:", tarif["strMeal"])

    else:

        print("Baglanti hatasi:", cevap.status_code)


# Tarifleri JSON dosyasina kaydetme

dosya_yolu = Path(__file__).parent / "tarifler_ham.json"

with open(dosya_yolu, "w", encoding="utf-8") as dosya:

    json.dump(
        tum_tarifler,
        dosya,
        ensure_ascii=False,
        indent=4
    )

print("------------------------")
print("Toplam tarif sayisi:", len(tum_tarifler))
print("Tarifler JSON dosyasina kaydedildi.")