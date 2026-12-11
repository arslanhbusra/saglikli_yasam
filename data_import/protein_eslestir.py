from db_connection import baglanti_kur


# Malzemelerin protein turleri
protein_eslestirme = {
    "bezelye": "bitkisel",
    "haşlanmış nohut": "bitkisel",
    "kavrulmuş yer fıstığı": "bitkisel",
    "kırmızı mercimek": "bitkisel",
    "nohut": "bitkisel",
    "pekan cevizi": "bitkisel",

    "bacon (domuz pastırması)": "hayvansal",
    "beyaz peynir": "hayvansal",
    "feta peyniri": "hayvansal",
    "parmigiano-reggiano peyniri": "hayvansal",
    "süt": "hayvansal",
    "yumurta": "hayvansal"
}


if __name__ == "__main__":

    # Veritabanina salt okunur baglan
    baglanti = baglanti_kur()
    baglanti.set_session(readonly=True)

    cursor = baglanti.cursor()

    # Mevcut protein turlerini getir
    cursor.execute("""
        SELECT ad, protein_id
        FROM public.protein_turu;
    """)

    protein_idleri = dict(cursor.fetchall())

    bitkisel_sayisi = 0
    hayvansal_sayisi = 0
    hata_sayisi = 0

    print("PROTEIN TURU ESLESTIRMELERI")
    print("=" * 60)

    for malzeme, protein in protein_eslestirme.items():

        if protein not in protein_idleri:

            print("HATA:", protein, "bulunamadi.")
            hata_sayisi += 1
            continue

        protein_id = protein_idleri[protein]

        print(
            malzeme,
            "->", protein,
            "| ID:", protein_id
        )

        if protein == "bitkisel":
            bitkisel_sayisi += 1

        elif protein == "hayvansal":
            hayvansal_sayisi += 1

    print("\nGENEL KONTROL SONUCU")
    print("=" * 60)

    print("Bitkisel protein:", bitkisel_sayisi)
    print("Hayvansal protein:", hayvansal_sayisi)
    print("Toplam eslestirme:", len(protein_eslestirme))
    print("Eslesme hatasi:", hata_sayisi)

    cursor.close()
    baglanti.close()