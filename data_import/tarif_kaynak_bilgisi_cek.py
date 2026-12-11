import requests
import json
from pathlib import Path


klasor = Path(__file__).parent

girdi_dosyasi = klasor / "tarifler_duzenlenmis.json"
cikti_dosyasi = klasor / "tarif_kaynak_bilgileri.json"

api_url = "https://www.themealdb.com/api/json/v1/1/lookup.php"


# Mevcut tarifleri oku
with open(girdi_dosyasi, encoding="utf-8") as dosya:

    tarifler = json.load(dosya)


kaynak_bilgileri = []
hatalar = []

print("\nTARIF KAYNAK BILGILERI")
print("=" * 60)


# Her tarifi kendi kaynak ID degeriyle sorgula
for tarif in tarifler:

    kaynak_id = str(tarif["kaynak_id"])

    try:

        cevap = requests.get(
            api_url,
            params={"i": kaynak_id},
            timeout=20
        )

        cevap.raise_for_status()

        veriler = cevap.json()
        sonuclar = veriler.get("meals") or []

        if not sonuclar:
            raise ValueError("Tarif bulunamadi.")

        veri = sonuclar[0]

        if str(veri.get("idMeal")) != kaynak_id:
            raise ValueError("Kaynak ID uyusmuyor.")

        kaynak = {
            "kaynak": "TheMealDB",
            "kaynak_id": kaynak_id,
            "tarif_adi": tarif["tarif_adi"],
            "kaynak_url": cevap.url,
            "orijinal_kaynak": veri.get("strSource"),
            "gorsel_kaynagi": veri.get("strImageSource"),
            "creative_commons": veri.get("strCreativeCommons"),
            "gorsel_url": veri.get("strMealThumb"),
            "kontrol_durumu": tarif.get("kontrol_durumu")
        }

        kaynak_bilgileri.append(kaynak)

        print(tarif["tarif_adi"], "-> BASARILI")

    except (requests.RequestException, ValueError) as hata:

        hatalar.append(kaynak_id)

        print(kaynak_id, "-> HATA:", hata)


# Kaynak bilgilerini ayri dosyaya kaydet
with open(cikti_dosyasi, "w", encoding="utf-8") as dosya:

    json.dump(
        kaynak_bilgileri,
        dosya,
        ensure_ascii=False,
        indent=4
    )


print("\nGENEL SONUC")
print("=" * 60)

print("Toplam tarif:", len(tarifler))
print("Basarili sorgu:", len(kaynak_bilgileri))
print("Hatali sorgu:", len(hatalar))
print("Olusturulan dosya:", cikti_dosyasi.name)

print("Mevcut tarif dosyalari degistirilmedi.")
print("Veritabaninda degisiklik yapilmadi.")