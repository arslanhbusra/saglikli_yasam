import json
from pathlib import Path

from db_connection import baglanti_kur

# Duzenlenmis tarifleri oku
dosya_yolu = Path(__file__).parent / "tarifler_duzenlenmis.json"

with open(dosya_yolu, "r", encoding="utf-8") as dosya:
    tarifler = json.load(dosya)

# Veritabanina salt okunur baglan
baglanti = baglanti_kur()
baglanti.set_session(readonly=True)

cursor = baglanti.cursor()

# Mevcut kategorileri getir
cursor.execute("""
    SELECT kategori_adi, kategori_id
    FROM public.tarif_kategorisi;
""")

kategori_idleri = dict(cursor.fetchall())

# Mevcut mutfaklari getir
cursor.execute("""
    SELECT ad, mutfak_id
    FROM public.mutfak;
""")

mutfak_idleri = dict(cursor.fetchall())

# Mevcut beslenme turlerini getir
cursor.execute("""
    SELECT ad, beslenme_id
    FROM public.beslenme_turu;
""")

beslenme_idleri = dict(cursor.fetchall())

eksik_kategoriler = set()
yeni_mutfaklar = set()
eksik_beslenme = set()

mutfagi_belirsiz = 0
aday_tarif = 0
bekleyen_tarif = 0

print("TARIF REFERANS KONTROLU")
print("=" * 60)

for tarif in tarifler:

    print("\nTarif:", tarif["tarif_adi"])

    # Bekletilen tarifleri atla
    if tarif["kontrol_durumu"] == "aktarim_bekliyor":

        print("Durum: AKTARIM BEKLIYOR")
        bekleyen_tarif += 1
        continue

    aday_tarif += 1

    kategori = tarif["kategori"]
    mutfak = tarif["mutfak"]

    # Kategori kontrolu
    if kategori in kategori_idleri:
        print("Kategori ID:", kategori_idleri[kategori])
    else:
        print("Eksik kategori:", kategori)
        eksik_kategoriler.add(kategori)

    # Mutfak kontrolu
    if mutfak is None:

        print("Mutfak: NULL")
        mutfagi_belirsiz += 1

    elif mutfak in mutfak_idleri:

        print("Mutfak ID:", mutfak_idleri[mutfak])

    else:

        print("Yeni mutfak gerekli:", mutfak)
        yeni_mutfaklar.add(mutfak)

    # Beslenme turu kontrolu
    for beslenme in tarif["beslenme_turleri"]:

        if beslenme in beslenme_idleri:

            print(
                "Beslenme:", beslenme,
                "ID:", beslenme_idleri[beslenme]
            )

        else:

            print("Eksik beslenme turu:", beslenme)
            eksik_beslenme.add(beslenme)

    print("-" * 60)

print("\nGENEL KONTROL SONUCU")
print("=" * 60)

print("Toplam API tarifi:", len(tarifler))
print("Aktarim adayi tarif:", aday_tarif)
print("Bekletilen tarif:", bekleyen_tarif)
print("Eksik kategori:", len(eksik_kategoriler))
print("Eksik beslenme turu:", len(eksik_beslenme))
print("Eklenecek mutfak:", len(yeni_mutfaklar))
print("Mutfagi belirtilmemis tarif:", mutfagi_belirsiz)

print("\nYENI MUTFAKLAR")

for mutfak in sorted(yeni_mutfaklar):
    print("-", mutfak)

cursor.close()
baglanti.close()