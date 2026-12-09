import requests
import json
from pathlib import Path

# API adresi
url = "https://wger.de/api/v2/exerciseinfo/"

cevap = requests.get(
    url,
    params={"limit": 20, "format": "json"},
    timeout=30
)

tum_egzersizler = []

if cevap.status_code == 200:

    veriler = cevap.json()
    egzersizler = veriler["results"]

    for egzersiz in egzersizler:

        for ceviri in egzersiz["translations"]:

            if ceviri["language"] == 2:

                kaslar = []
                ekipmanlar = []

                # Birincil kas gruplari
                for kas in egzersiz["muscles"]:

                    kas_adi = kas.get("name_en") or kas["name"]
                    kaslar.append(kas_adi)

                # Ikincil kas gruplari
                for kas in egzersiz["muscles_secondary"]:

                    kas_adi = kas.get("name_en") or kas["name"]

                    if kas_adi not in kaslar:
                        kaslar.append(kas_adi)

                # Ekipman bilgileri
                for ekipman in egzersiz["equipment"]:

                    ekipmanlar.append(ekipman["name"])

                yeni_egzersiz = {
                    "kaynak_id": egzersiz["id"],
                    "ad": ceviri["name"],
                    "kategori": egzersiz["category"]["name"],
                    "kas_gruplari": kaslar,
                    "ekipmanlar": ekipmanlar,
                    "kaynak": "wger",
                    "lisans": ceviri.get("license"),
                    "yazar": ceviri.get("license_author"),
                    "yazar_gecmisi": ceviri.get("author_history", [])
                }

                tum_egzersizler.append(yeni_egzersiz)

                print("Eklendi:", ceviri["name"])

                break

    # JSON dosyasina kaydetme
    dosya_yolu = Path(__file__).parent / "egzersizler_ham.json"

    with open(dosya_yolu, "w", encoding="utf-8") as dosya:

        json.dump(
            tum_egzersizler,
            dosya,
            ensure_ascii=False,
            indent=4
        )

    print("------------------------")
    print("Toplam egzersiz:", len(tum_egzersizler))
    print("Egzersizler JSON dosyasina kaydedildi.")

else:

    print("Baglanti hatasi:", cevap.status_code)