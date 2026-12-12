import json
from pathlib import Path

klasor = Path(__file__).parent

# Orijinal JSON dosyasini oku
with open(klasor / "tarifler.json", "r", encoding="utf-8") as dosya:
    tarifler = json.load(dosya)

for tarif in tarifler:

    kaynak_id = str(tarif["kaynak_id"])

    # Acili penne makarna
    if kaynak_id == "52771":

        tarif["malzemeler"].append({
            "ad": "tuz",
            "miktar": "damak tadına göre",
            "birim": None
        })

        tarif["malzemeler"].append({
            "ad": "karabiber",
            "miktar": "damak tadına göre",
            "birim": None
        })

        print("Duzenlendi:", tarif["tarif_adi"])

    # Cin usulu yumurtali corba
    elif kaynak_id == "52955":

        tarif["malzemeler"].append({
            "ad": "yumurta",
            "miktar": "1",
            "birim": "adet"
        })

        print("Duzenlendi:", tarif["tarif_adi"])

    # Klasik pankek
    elif kaynak_id == "52854":

        tarif["malzemeler"].append({
            "ad": "tuz",
            "miktar": "bir tutam",
            "birim": None
        })

        tarif["malzemeler"].append({
            "ad": "limon",
            "miktar": "isteğe bağlı",
            "birim": None
        })

        print("Duzenlendi:", tarif["tarif_adi"])

    # Blini pankek
    elif kaynak_id == "53080":

        for malzeme in tarif["malzemeler"]:

            if malzeme["ad"] == "karabuğday":
                malzeme["ad"] = "karabuğday unu"

        print("Duzenlendi:", tarif["tarif_adi"])

    # Muzlu pankek
    elif kaynak_id == "52855":

        tarif["tarif_adi"] = "Pekan cevizli muzlu pankek"

        print("Duzenlendi:", tarif["tarif_adi"])

    # Kaynak bilgileri tutarsiz olan tarif
    elif kaynak_id == "52941":

        tarif["kontrol_durumu"] = "aktarim_bekliyor"

        print("Bekletildi:", tarif["tarif_adi"])


# Duzenlenen verileri ayri dosyaya kaydet
with open(
    klasor / "tarifler_duzenlenmis.json",
    "w",
    encoding="utf-8"
) as dosya:

    json.dump(
        tarifler,
        dosya,
        ensure_ascii=False,
        indent=4
    )

print("\nToplam tarif:", len(tarifler))
print("Duzenlenen JSON dosyasi olusturuldu.")