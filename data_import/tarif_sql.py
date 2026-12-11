from aktarim_ortak import kayit_id_getir
from aktarim_ortak import kayit_getir_veya_ekle
from miktar_donustur import isim_duzenle
from kaynak_sql import tarif_aktarim_izni


# Tarifi veritabanina ekle
def tarif_ekle(cursor, kayit, api_test=False):

    # Tarifin aktarim iznini kontrol et
    tarif_aktarim_izni(cursor, kayit, api_test)

    kaynak = kayit["kaynak_kaydi"]

    # Kategori ID degerini bul
    kategori_id = kayit_id_getir(
        cursor,
        "tarif_kategorisi",
        kayit["kategori"]
    )

    if kategori_id is None:
        raise ValueError("Tarif kategorisi bulunamadi.")

    # Mutfak ID degerini bul
    mutfak_id = None

    if kayit["mutfak"] is not None:

        mutfak_id = kayit_getir_veya_ekle(
            cursor,
            "mutfak",
            kayit["mutfak"],
            deneme=False
        )

        if mutfak_id is None:
            raise ValueError("Mutfak bulunamadi.")

    # Mevcut tarifleri kontrol et
    cursor.execute("""
        SELECT tarif_id, tarif_adi, yapilis,
               kategori_id, mutfak_id
        FROM public.tarif;
    """)

    mevcut_tarifler = []

    for satir in cursor.fetchall():

        if isim_duzenle(satir[1]) == isim_duzenle(
            kayit["tarif_adi"]
        ):

            mevcut_tarifler.append(satir)

    if len(mevcut_tarifler) > 1:
        raise ValueError("Ayni isimde birden fazla tarif var.")

    # Tarif zaten mevcutsa
    if len(mevcut_tarifler) == 1:

        mevcut = mevcut_tarifler[0]

        eski_yapilis = " ".join(mevcut[2].split())

        yeni_yapilis = " ".join(
            kayit["yapilis"].split()
        )

        # Yalnizca dogrulanan mercimek corbasini kullan
        if (
            kaynak["kaynak"] == "bebu_web"
            and isim_duzenle(kayit["tarif_adi"]) == "mercimek çorbası"
            and str(kaynak["kaynak_id"]) == "1"
            and eski_yapilis == yeni_yapilis
            and mevcut[3] == kategori_id
            and mevcut[4] == mutfak_id
        ):

            print("Mevcut tarif kullanildi:", mevcut[1])

            return mevcut[0]

        raise ValueError(
            "Tarif cakismasi: " + kayit["tarif_adi"]
        )

    # Yeni tarif kaydini ekle
    cursor.execute("""
        INSERT INTO public.tarif
            (tarif_adi, yapilis, kategori_id,
             mutfak_id, gorsel_url)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING tarif_id;
    """, (
        kayit["tarif_adi"],
        kayit["yapilis"],
        kategori_id,
        mutfak_id,
        kayit["gorsel_url"]
    ))

    tarif_id = cursor.fetchone()[0]

    print("Yeni tarif eklendi:", kayit["tarif_adi"])

    return tarif_id
