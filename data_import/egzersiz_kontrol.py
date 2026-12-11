import json
from pathlib import Path

from eslestirmeler import api_spor_turleri
from eslestirmeler import ekipman_eslestirme
from eslestirmeler import kas_grubu_eslestirme

# JSON dosyasini oku
dosya_yolu = Path(__file__).parent / "egzersizler.json"

with open(dosya_yolu, "r", encoding="utf-8") as dosya:
    egzersizler = json.load(dosya)

hata_sayisi = 0
basarili_sayisi = 0

print("EGZERSIZ ESLESTIRME KONTROLU")
print("=" * 60)

for egzersiz in egzersizler:

    kaynak_id = egzersiz["kaynak_id"]
    ad = egzersiz["ad"]

    print("\nEgzersiz:", ad)

    hatalar = []

    # Spor turunu kontrol et
    spor_turu = api_spor_turleri.get(kaynak_id)

    if spor_turu is None:
        hatalar.append("Spor turu eslesmedi.")

    print("Spor turu:", spor_turu)

    # Kas gruplarini kontrol et
    kaslar = []

    for kas in egzersiz["kas_gruplari"]:

        if kas in kas_grubu_eslestirme:
            kaslar.append(kas_grubu_eslestirme[kas])
        else:
            hatalar.append("Eslesmeyen kas: " + kas)

    print("Kas gruplari:", kaslar)

    # Ekipmanlari kontrol et
    ekipmanlar = []

    for ekipman in egzersiz["ekipmanlar"]:

        if ekipman in ekipman_eslestirme:
            ekipmanlar.append(ekipman_eslestirme[ekipman])
        else:
            hatalar.append("Eslesmeyen ekipman: " + ekipman)

    print("Ekipmanlar:", ekipmanlar)
    print("Ekipman durumu:", egzersiz["ekipman_durumu"])

    if len(hatalar) == 0:
        print("Sonuc: BASARILI")
        basarili_sayisi += 1
    else:
        for hata in hatalar:
            print("HATA:", hata)

        hata_sayisi += 1

    print("-" * 60)

print("\nGENEL KONTROL SONUCU")
print("=" * 60)
print("Toplam egzersiz:", len(egzersizler))
print("Basarili egzersiz:", basarili_sayisi)
print("Eslesme hatasi bulunan egzersiz:", hata_sayisi)