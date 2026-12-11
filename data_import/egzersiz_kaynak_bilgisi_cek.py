import requests
import json
from pathlib import Path


klasor = Path(__file__).parent

girdi_dosyasi = klasor / "egzersizler.json"

cikti_dosyasi = klasor / "egzersiz_kaynak_bilgileri.json"


lisanslar = {
    1: {
        "ad": "CC BY-SA 3.0",
        "url": "https://creativecommons.org/licenses/by-sa/3.0/"
    },
    2: {
        "ad": "CC BY-SA 4.0",
        "url": "https://creativecommons.org/licenses/by-sa/4.0/"
    }
}


# Mevcut egzersizleri oku
with open(girdi_dosyasi, encoding="utf-8") as dosya:

    egzersizler = json.load(dosya)


kaynak_bilgileri = []
hatalar = []

print("\nEGZERSIZ KAYNAK BILGILERI")
print("=" * 60)


for egzersiz in egzersizler:

    kaynak_id = egzersiz["kaynak_id"]

    url = (
        "https://wger.de/api/v2/exerciseinfo/"
        + str(kaynak_id) + "/"
    )

    try:

        cevap = requests.get(url, timeout=20)

        cevap.raise_for_status()

        veri = cevap.json()

        if str(veri.get("id")) != str(kaynak_id):
            raise ValueError("Kaynak ID uyusmuyor.")

        lisans_id = veri.get("license")

        if isinstance(lisans_id, dict):
            lisans_id = lisans_id.get("id")

        if lisans_id not in lisanslar:
            raise ValueError("Bilinmeyen lisans.")

        if str(lisans_id) != str(egzersiz.get("lisans")):
            raise ValueError("Lisans bilgisi degismis.")

        ceviriler = []

        for ceviri in veri.get("translations", []):

            if ceviri.get("language") == 2:

                ceviriler.append({
                    "id": ceviri.get("id"),
                    "ad": ceviri.get("name"),
                    "lisans": ceviri.get("license"),
                    "yazar": ceviri.get("license_author"),
                    "yazar_gecmisi": ceviri.get(
                        "license_author_history"
                    )
                })

        kaynak = {
            "kaynak": "wger",
            "kaynak_id": kaynak_id,
            "kaynak_url": url,
            "lisans_id": lisans_id,
            "lisans": lisanslar[lisans_id]["ad"],
            "lisans_url": lisanslar[lisans_id]["url"],
            "yazar": veri.get("license_author"),
            "yazar_gecmisi": veri.get(
                "license_author_history"
            ),
            "orijinal_ad": egzersiz.get("orijinal_ad"),
            "ceviriler": ceviriler,
            "degisiklik": "Turkcelestirme ve alan eslestirmesi",
            "kontrol_durumu": "inceleme_gerekli"
        }

        kaynak_bilgileri.append(kaynak)

        print(
            egzersiz["ad"],
            "|", kaynak["lisans"],
            "| Ceviri:", len(ceviriler),
            "| BASARILI"
        )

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

print("Toplam egzersiz:", len(egzersizler))
print("Basarili sorgu:", len(kaynak_bilgileri))
print("Hatali sorgu:", len(hatalar))

print("Olusturulan dosya:", cikti_dosyasi.name)

print("Mevcut egzersiz dosyasi degistirilmedi.")
print("Veritabaninda degisiklik yapilmadi.")