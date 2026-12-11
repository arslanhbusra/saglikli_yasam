from aktarim_ortak import kayit_id_getir
from aktarim_ortak import kayit_getir_veya_ekle
from miktar_donustur import isim_duzenle


# Egzersizi ve iliskilerini veritabanina ekle
def egzersiz_ekle(cursor, kayit):

    # API kayitlari henuz aktarima onaylanmadi
    if kayit["kaynak_kaydi"]["kaynak"] != "bebu_web":
        raise ValueError("API kaydi aktarim onayi bekliyor.")

    # Spor turunun ID degerini bul
    spor_id = kayit_id_getir(
        cursor,
        "spor_turu",
        kayit["spor_turu"]
    )

    if spor_id is None:
        raise ValueError("Spor turu bulunamadi.")

    # Ayni isimli egzersiz var mi kontrol et
    cursor.execute("""
        SELECT ad
        FROM public.egzersiz;
    """)

    for satir in cursor.fetchall():

        if isim_duzenle(satir[0]) == isim_duzenle(kayit["ad"]):
            raise ValueError(
                "Egzersiz zaten mevcut: " + kayit["ad"]
            )

    # Ana egzersiz kaydini ekle
    cursor.execute("""
        INSERT INTO public.egzersiz
            (spor_id, ad, aciklama)
        VALUES (%s, %s, %s)
        RETURNING egzersiz_id;
    """, (
        spor_id,
        kayit["ad"],
        kayit["aciklama"]
    ))

    egzersiz_id = cursor.fetchone()[0]

    # Kas grubu iliskilerini ekle
    for kas in kayit["kaslar"]:

        kas_id = kayit_getir_veya_ekle(
            cursor,
            "kas_grubu",
            kas,
            deneme=False
        )

        if kas_id is None:
            raise ValueError("Kas grubu bulunamadi: " + kas)

        cursor.execute("""
            INSERT INTO public.egzersiz_kas
                (egzersiz_id, kas_id)
            VALUES (%s, %s)
            ON CONFLICT (egzersiz_id, kas_id)
            DO NOTHING;
        """, (egzersiz_id, kas_id))

    # Ekipman iliskilerini ekle
    for ekipman in kayit["ekipmanlar"]:

        ekipman_id = kayit_id_getir(
            cursor,
            "ekipman",
            ekipman
        )

        if ekipman_id is None:
            raise ValueError(
                "Ekipman bulunamadi: " + ekipman
            )

        cursor.execute("""
            INSERT INTO public.egzersiz_ekipman
                (egzersiz_id, ekipman_id)
            VALUES (%s, %s)
            ON CONFLICT (egzersiz_id, ekipman_id)
            DO NOTHING;
        """, (egzersiz_id, ekipman_id))

    return egzersiz_id