import json
from pathlib import Path

klasor = Path(__file__).parent

dosyalar = [
    ("tarifler_duzenlenmis.json", "tarif"),
    ("web_tarifler.json", "tarif"),
    ("egzersizler.json", "egzersiz"),
    ("web_egzersizler.json", "egzersiz")
]

toplam_kayit = 0
bekleyen_kayit = 0
eksik_kaynak = 0
eksik_lisans = 0
eksik_yazar = 0
tekrar_sayisi = 0

lisans_sayilari = {}
kaynak_kimlikleri = set()

print("KAYNAK BILGISI KONTROLU")
print("=" * 60)

for dosya_adi, kayit_turu in dosyalar:

    with open(
        klasor / dosya_adi,
        "r",
        encoding="utf-8"
    ) as dosya:

        kayitlar = json.load(dosya)

    print("\nDosya:", dosya_adi)
    print("Kayit sayisi:", len(kayitlar))

    for kayit in kayitlar:

        toplam_kayit += 1

        kaynak = kayit.get("kaynak")
        kaynak_id = kayit.get("kaynak_id")

        if kayit.get("kontrol_durumu") == "aktarim_bekliyor":
            bekleyen_kayit += 1

        if not kaynak or kaynak_id is None or kaynak_id == "":
            eksik_kaynak += 1
            continue

        # Kaynak kimliginin tekrarini kontrol et
        kimlik = (kayit_turu, kaynak, str(kaynak_id))

        if kimlik in kaynak_kimlikleri:
            tekrar_sayisi += 1
        else:
            kaynak_kimlikleri.add(kimlik)

        # wger lisans ve yazar bilgileri
        if kaynak == "wger":

            lisans = kayit.get("lisans")
            yazar = kayit.get("yazar")

            if lisans is None:
                eksik_lisans += 1
            else:
                if lisans not in lisans_sayilari:
                    lisans_sayilari[lisans] = 0

                lisans_sayilari[lisans] += 1

            if not yazar:
                eksik_yazar += 1


print("\nLISANS DAGILIMI")
print("=" * 60)

for lisans, sayi in sorted(lisans_sayilari.items()):
    print("Lisans ID:", lisans, "| Kayit:", sayi)


print("\nGENEL KONTROL SONUCU")
print("=" * 60)

print("Toplam kaynak kaydi:", toplam_kayit)
print("Bekletilen kayit:", bekleyen_kayit)
print("Eksik kaynak bilgisi:", eksik_kaynak)
print("Tekrarlanan kaynak kimligi:", tekrar_sayisi)
print("wger eksik lisans:", eksik_lisans)
print("wger eksik yazar:", eksik_yazar)