import json
from pathlib import Path


klasor = Path(__file__).parent


# JSON dosyasini oku
def json_oku(dosya_adi):

    with open(klasor / dosya_adi, encoding="utf-8") as dosya:
        return json.load(dosya)


egzersizler = json_oku("egzersizler.json")

kaynaklar = json_oku("egzersiz_kaynak_bilgileri.json")


# Lisans bilgileri
lisanslar = {
    1: "CC BY-SA 3.0",
    2: "CC BY-SA 4.0"
}


# Kaynaklari ID degerine gore eslestir
kaynak_sozlugu = {}

for kaynak in kaynaklar:

    kaynak_id = str(kaynak["kaynak_id"])

    if kaynak_id in kaynak_sozlugu:
        raise ValueError("Tekrarlanan kaynak ID: " + kaynak_id)

    kaynak_sozlugu[kaynak_id] = kaynak


birlesmis_veriler = []
hatalar = []

print("\nEGZERSIZ KAYNAK BIRLESTIRME")
print("=" * 60)


for egzersiz in egzersizler:

    kaynak_id = str(egzersiz["kaynak_id"])

    kaynak = kaynak_sozlugu.get(kaynak_id)

    if kaynak is None:

        hatalar.append(kaynak_id)
        print(egzersiz["ad"], "-> KAYNAK EKSIK")
        continue

    ceviriler = kaynak.get("ceviriler", [])

    if len(ceviriler) != 1:

        hatalar.append(kaynak_id)
        print(egzersiz["ad"], "-> CEVIRI KONTROLU GEREKLI")
        continue

    ceviri = ceviriler[0]

    ceviri_lisans = ceviri.get("lisans")

    if isinstance(ceviri_lisans, dict):
        ceviri_lisans = ceviri_lisans.get("id")

    if (
        kaynak.get("lisans_id") not in lisanslar
        or ceviri_lisans not in lisanslar
        or not kaynak.get("yazar")
        or not ceviri.get("yazar")
        or str(kaynak.get("lisans_id")) != str(egzersiz.get("lisans"))
        or kaynak.get("yazar") != egzersiz.get("yazar")
    ):

        hatalar.append(kaynak_id)
        print(egzersiz["ad"], "-> LISANS VEYA YAZAR KONTROLU")
        continue

    if (
        str(egzersiz.get("orijinal_ad", "")).strip().casefold()
        != str(ceviri.get("ad", "")).strip().casefold()
    ):

        hatalar.append(kaynak_id)
        print(egzersiz["ad"], "-> ORIJINAL AD UYUSMUYOR")
        continue

    yeni_kayit = egzersiz.copy()

    yeni_kayit["kaynak_url"] = kaynak["kaynak_url"]
    yeni_kayit["lisans_adi"] = kaynak["lisans"]
    yeni_kayit["lisans_url"] = kaynak["lisans_url"]

    yeni_kayit["yazar"] = kaynak["yazar"]

    yeni_kayit["yazar_gecmisi"] = kaynak["yazar_gecmisi"]

    yeni_kayit["ceviri_kaynagi"] = ceviri

    yeni_kayit["ceviri_lisans_adi"] = lisanslar[ceviri_lisans]

    yeni_kayit["ceviri_lisans_url"] = (
        "https://creativecommons.org/licenses/by-sa/"
        + ("3.0/" if ceviri_lisans == 1 else "4.0/")
    )

    yeni_kayit["degisiklik"] = (
        "Turkcelestirme ve alan eslestirmesi"
    )

    yeni_kayit["kontrol_durumu"] = "kaynak_kontrolu_tamam"

    birlesmis_veriler.append(yeni_kayit)

    print(
        egzersiz["ad"],
        "| Egzersiz:", kaynak["lisans"],
        "| Ceviri:", lisanslar[ceviri_lisans],
        "| UYGUN"
    )


# Birlesmis verileri yeni dosyaya kaydet
with open(
    klasor / "egzersizler_kaynakli.json",
    "w",
    encoding="utf-8"
) as dosya:

    json.dump(
        birlesmis_veriler,
        dosya,
        ensure_ascii=False,
        indent=4
    )


print("\nGENEL SONUC")
print("=" * 60)

print("Toplam egzersiz:", len(egzersizler))
print("Birlestirilen egzersiz:", len(birlesmis_veriler))
print("Inceleme gereken:", len(hatalar))

print("Mevcut dosyalar degistirilmedi.")
print("Veritabaninda degisiklik yapilmadi.")