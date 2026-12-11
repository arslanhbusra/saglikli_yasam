import json


# Kaynak bilgilerini SQL icin hazirla
def kaynak_hazirla(kayit):

    kaynak = kayit.get("kaynak")
    kaynak_id = kayit.get("kaynak_id")

    if not kaynak or kaynak_id is None:
        raise ValueError("Kaynak bilgisi eksik.")

    kaynak_id = str(kaynak_id).strip()

    if not kaynak_id:
        raise ValueError("Kaynak ID bos olamaz.")

    lisans = kayit.get("lisans")
    yazar_gecmisi = kayit.get("yazar_gecmisi")

    # wger kaynak bilgilerini hazirla
    if kaynak == "wger":

        if kayit.get("kontrol_durumu") != "kaynak_kontrolu_tamam":
            raise ValueError("Kaynak kontrolu tamamlanmamis.")

        gerekli_alanlar = [
            "kaynak_url",
            "lisans_adi",
            "lisans_url",
            "yazar",
            "ceviri_kaynagi",
            "ceviri_lisans_adi",
            "ceviri_lisans_url",
            "degisiklik"
        ]

        for alan in gerekli_alanlar:

            if not kayit.get(alan):
                raise ValueError("Eksik kaynak alani: " + alan)

        lisans = (
            kayit["lisans_adi"]
            + " | "
            + kayit["lisans_url"]
        )

        yazar_gecmisi = {
            "orijinal_ad": kayit.get("orijinal_ad"),
            "lisans_id": kayit.get("lisans"),
            "yazar_gecmisi": kayit.get("yazar_gecmisi"),
            "ceviri_kaynagi": kayit.get("ceviri_kaynagi"),
            "ceviri_lisans_adi": kayit.get("ceviri_lisans_adi"),
            "ceviri_lisans_url": kayit.get("ceviri_lisans_url"),
            "degisiklik": kayit.get("degisiklik")
        }

    if lisans is not None:
        lisans = str(lisans)

    if yazar_gecmisi is not None:

        yazar_gecmisi = json.dumps(
            yazar_gecmisi,
            ensure_ascii=False
        )

    return {
        "kaynak": kaynak,
        "kaynak_id": kaynak_id,
        "kaynak_url": kayit.get("kaynak_url"),
        "lisans": lisans,
        "yazar": kayit.get("yazar"),
        "yazar_gecmisi": yazar_gecmisi,
        "ekipman_durumu": kayit.get("ekipman_durumu")
    }


# Egzersizin aktarim iznini kontrol et
def egzersiz_aktarim_izni(cursor, kayit, api_test=False):

    kaynak = kayit["kaynak_kaydi"]

    if kaynak.get("kaynak") == "bebu_web":
        return

    if kaynak.get("kaynak") != "wger":
        raise ValueError("Desteklenmeyen egzersiz kaynagi.")

    if not api_test:
        raise ValueError("API aktarim izni verilmemis.")

    test_host = (
        "ep-lucky-rain-bjxg4gh4.c-3.eu-west-2.aws.neon.tech"
    )

    if cursor.connection.info.host != test_host:
        raise ValueError(
            "API aktarimi sadece test ortaminda yapilabilir."
        )

    if kaynak.get("kontrol_durumu") != "kaynak_kontrolu_tamam":
        raise ValueError("Kaynak kontrolu tamamlanmamis.")

    if kaynak.get("aktarim_durumu") != "test_adayi":
        raise ValueError("Egzersiz aktarim icin hazir degil.")

    if kaynak.get("kontrol_notlari"):
        raise ValueError("Egzersiz inceleme bekliyor.")

    # Aktarim testine ayirdigimiz 12 egzersiz
    izinli_idler = [
        9, 20, 43, 46, 50, 56,
        73, 75, 76, 79, 81, 83
    ]

    if str(kaynak.get("kaynak_id")) not in [
        str(i) for i in izinli_idler
    ]:
        raise ValueError("Egzersiz test listesinde bulunmuyor.")

    kaynak_hazirla(kaynak)


# Tarifin aktarim iznini kontrol et
def tarif_aktarim_izni(cursor, kayit, api_test=False):

    kaynak = kayit["kaynak_kaydi"]

    if kaynak.get("kaynak") == "bebu_web":
        return

    if kaynak.get("kaynak") != "TheMealDB":
        raise ValueError("Desteklenmeyen tarif kaynagi.")

    if not api_test:
        raise ValueError("API tarif aktarim izni verilmemis.")

    test_host = (
        "ep-lucky-rain-bjxg4gh4.c-3.eu-west-2.aws.neon.tech"
    )

    if cursor.connection.info.host != test_host:
        raise ValueError(
            "API tarif aktarimi sadece test ortaminda yapilabilir."
        )

    if kaynak.get("kontrol_durumu") != "ozgun_metin_hazir":
        raise ValueError("Tarif metni hazir degil.")

    if kaynak.get("aktarim_durumu") != "test_adayi":
        raise ValueError("Tarif aktarim icin hazir degil.")

    izinli_idler = [
        "52771", "53491", "53467",
        "52854", "53080", "52855"
    ]

    if str(kaynak.get("kaynak_id")) not in izinli_idler:
        raise ValueError("Tarif test listesinde bulunmuyor.")

    if kaynak.get("gorsel_url") or kayit.get("gorsel_url"):
        raise ValueError("Gorsel kullanim hakki dogrulanmamis.")

    if not kaynak.get("kaynak_url"):
        raise ValueError("Kaynak URL eksik.")

    if not isinstance(kayit.get("yapilis"), str) or not kayit["yapilis"].strip():
        raise ValueError("Tarif yapilis metni eksik.")

    kaynak_hazirla(kaynak)


# Tarif kaynak bilgisini ekle
def tarif_kaynagini_ekle(cursor, tarif_id, kayit, api_test=False):

    tarif_aktarim_izni(cursor, kayit, api_test)

    kaynak = kaynak_hazirla(kayit["kaynak_kaydi"])

    cursor.execute("""
        INSERT INTO public.tarif_kaynak
            (tarif_id, kaynak, kaynak_id,
             kaynak_url, lisans, yazar)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON CONFLICT (kaynak, kaynak_id)
        DO NOTHING
        RETURNING id;
    """, (
        tarif_id,
        kaynak["kaynak"],
        kaynak["kaynak_id"],
        kaynak["kaynak_url"],
        kaynak["lisans"],
        kaynak["yazar"]
    ))

    sonuc = cursor.fetchone()

    if sonuc is None:
        raise ValueError("Tarif kaynak kaydi zaten mevcut.")

    return sonuc[0]


# Egzersiz kaynak bilgisini ekle
def egzersiz_kaynagini_ekle(
    cursor, egzersiz_id, kayit, api_test=False
):

    egzersiz_aktarim_izni(cursor, kayit, api_test)

    kaynak = kaynak_hazirla(kayit["kaynak_kaydi"])

    cursor.execute("""
        INSERT INTO public.egzersiz_kaynak
            (egzersiz_id, kaynak, kaynak_id,
             kaynak_url, lisans, yazar,
             yazar_gecmisi, ekipman_durumu)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (kaynak, kaynak_id)
        DO NOTHING
        RETURNING id;
    """, (
        egzersiz_id,
        kaynak["kaynak"],
        kaynak["kaynak_id"],
        kaynak["kaynak_url"],
        kaynak["lisans"],
        kaynak["yazar"],
        kaynak["yazar_gecmisi"],
        kaynak["ekipman_durumu"]
    ))

    sonuc = cursor.fetchone()

    if sonuc is None:
        raise ValueError("Egzersiz kaynak kaydi zaten mevcut.")

    return sonuc[0]
