from db_connection import baglanti_kur

baglanti = baglanti_kur()
baglanti.set_session(readonly=True)

cursor = baglanti.cursor()

sorgular = [
    ("TARIF KATEGORILERI",
     "SELECT kategori_id, kategori_adi FROM public.tarif_kategorisi"),

    ("MUTFAKLAR",
     "SELECT mutfak_id, ad FROM public.mutfak"),

    ("BESLENME TURLERI",
     "SELECT beslenme_id, ad FROM public.beslenme_turu"),

    ("MALZEMELER",
     "SELECT malzeme_id, ad FROM public.malzeme"),

    ("PROTEIN TURLERI",
     "SELECT protein_id, ad FROM public.protein_turu"),

    ("SPOR TURLERI",
     "SELECT spor_id, ad, ust_spor_id FROM public.spor_turu"),

    ("KAS GRUPLARI",
     "SELECT kas_id, ad FROM public.kas_grubu"),

    ("EKIPMANLAR",
     "SELECT ekipman_id, ad FROM public.ekipman"),

    ("TARIFLER",
     "SELECT tarif_id, tarif_adi, kategori_id, mutfak_id FROM public.tarif"),

    ("EGZERSIZLER",
     "SELECT egzersiz_id, ad, spor_id FROM public.egzersiz")
]

for baslik, sorgu in sorgular:

    cursor.execute(sorgu + " ORDER BY 1;")
    kayitlar = cursor.fetchall()

    print("\n" + "=" * 50)
    print(baslik)
    print("=" * 50)

    if len(kayitlar) == 0:
        print("Kayit bulunamadi.")

    else:
        for kayit in kayitlar:
            print(kayit)

    print("Toplam kayit:", len(kayitlar))

# Mevcut tariflerin detaylarini getir
cursor.execute("""
    SELECT tarif_id, tarif_adi, yapilis, gorsel_url
    FROM public.tarif
    ORDER BY tarif_id;
""")

tarifler = cursor.fetchall()

print("\nMEVCUT TARIF DETAYLARI")
print("=" * 50)

for tarif in tarifler:
    print("ID:", tarif[0])
    print("Tarif adi:", tarif[1])
    print("Yapilis:", tarif[2])
    print("Gorsel:", tarif[3])
    print("-" * 50)

cursor.close()
baglanti.close()