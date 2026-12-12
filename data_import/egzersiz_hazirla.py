from db_connection import baglanti_kur

from eslestirmeler import web_spor_turleri
from eslestirmeler import api_spor_turleri
from eslestirmeler import ekipman_eslestirme
from eslestirmeler import kas_grubu_eslestirme

baglanti = baglanti_kur()
baglanti.set_session(readonly=True)

cursor = baglanti.cursor()

# Mevcut spor turlerini getir
cursor.execute("""
    SELECT ad, spor_id
    FROM public.spor_turu;
""")

spor_idleri = dict(cursor.fetchall())

# Mevcut ekipmanlari getir
cursor.execute("""
    SELECT ad, ekipman_id
    FROM public.ekipman;
""")

ekipman_idleri = dict(cursor.fetchall())

# Mevcut kas gruplarini getir
cursor.execute("""
    SELECT ad, kas_id
    FROM public.kas_grubu;
""")

kas_idleri = dict(cursor.fetchall())


# Spor turlerini kontrol et
print("\nSPOR TURU KONTROLU")
print("-" * 50)

spor_turleri = set(web_spor_turleri.values())
spor_turleri.update(api_spor_turleri.values())

eksik_spor = 0

for spor in sorted(spor_turleri):

    if spor in spor_idleri:
        print(spor, "-> ID:", spor_idleri[spor])
    else:
        print(spor, "-> BULUNAMADI")
        eksik_spor += 1


# Ekipmanlari kontrol et
print("\nEKIPMAN KONTROLU")
print("-" * 50)

eksik_ekipman = 0

for ekipman in ekipman_eslestirme.values():

    if ekipman in ekipman_idleri:
        print(ekipman, "-> ID:", ekipman_idleri[ekipman])
    else:
        print(ekipman, "-> BULUNAMADI")
        eksik_ekipman += 1


# Kas gruplarini kontrol et
print("\nKAS GRUBU KONTROLU")
print("-" * 50)

yeni_kaslar = []

for kas in kas_grubu_eslestirme.values():

    if kas in kas_idleri:
        print(kas, "-> ID:", kas_idleri[kas])
    else:
        print(kas, "-> YENI KAYIT GEREKLI")
        yeni_kaslar.append(kas)


print("\nGENEL KONTROL SONUCU")
print("=" * 50)

print("Eksik spor turu:", eksik_spor)
print("Eksik ekipman:", eksik_ekipman)
print("Eklenecek kas grubu:", len(yeni_kaslar))

cursor.close()
baglanti.close()