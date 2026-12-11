from aktarim_ortak import kayit_getir_veya_ekle
from aktarim_ortak import kayit_id_getir
from protein_eslestir import protein_eslestirme

# Tarif ile malzeme arasindaki iliskileri ekle
def tarif_malzemelerini_ekle(cursor, tarif_id, kayit):

    if kayit["kaynak_kaydi"]["kaynak"] != "bebu_web":
        raise ValueError("API tarifi aktarim onayi bekliyor.")

    eklenen_sayisi = 0

    for malzeme in kayit["malzemeler"]:

        ad = malzeme["ad"]
        miktar = malzeme["miktar"]
        birim = malzeme["birim"]

        # Malzemenin ID degerini al
        malzeme_id = kayit_getir_veya_ekle(
            cursor,
            "malzeme",
            ad,
            deneme=False
        )

        if malzeme_id is None:
            raise ValueError("Malzeme bulunamadi: " + ad)

        # Tarif ve malzeme iliskisini ekle
        cursor.execute("""
            INSERT INTO public.tarif_malzeme
                (tarif_id, malzeme_id, miktar, birim)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (tarif_id, malzeme_id)
            DO NOTHING
            RETURNING malzeme_id;
        """, (
            tarif_id,
            malzeme_id,
            miktar,
            birim
        ))

        sonuc = cursor.fetchone()

        if sonuc is not None:

            eklenen_sayisi += 1
            print("Malzeme iliskisi eklendi:", ad)

        else:

            # Mevcut iliskinin bilgilerini kontrol et
            cursor.execute("""
                SELECT miktar, birim
                FROM public.tarif_malzeme
                WHERE tarif_id = %s
                AND malzeme_id = %s;
            """, (tarif_id, malzeme_id))

            mevcut = cursor.fetchone()

            if mevcut == (miktar, birim):

                print("Mevcut iliski korundu:", ad)

            else:

                raise ValueError(
                    "Malzeme miktari veya birimi farkli: " + ad
                )

    return eklenen_sayisi

# Tarif ile beslenme turu arasindaki iliskileri ekle
def tarif_beslenmelerini_ekle(cursor, tarif_id, kayit):

    if kayit["kaynak_kaydi"]["kaynak"] != "bebu_web":
        raise ValueError("API tarifi aktarim onayi bekliyor.")

    eklenen_sayisi = 0

    for beslenme in kayit["beslenme_turleri"]:

        # Beslenme turunun ID degerini bul
        beslenme_id = kayit_id_getir(
            cursor,
            "beslenme_turu",
            beslenme
        )

        if beslenme_id is None:
            raise ValueError(
                "Beslenme turu bulunamadi: " + beslenme
            )

        # Tarif ve beslenme turu iliskisini ekle
        cursor.execute("""
            INSERT INTO public.tarif_beslenme
                (tarif_id, beslenme_id)
            VALUES (%s, %s)
            ON CONFLICT (tarif_id, beslenme_id)
            DO NOTHING
            RETURNING beslenme_id;
        """, (tarif_id, beslenme_id))

        sonuc = cursor.fetchone()

        if sonuc is not None:

            eklenen_sayisi += 1
            print("Beslenme iliskisi eklendi:", beslenme)

        else:

            print("Mevcut beslenme iliskisi korundu:", beslenme)

    return eklenen_sayisi

# Malzeme ile protein turu arasindaki iliskileri ekle
def malzeme_proteinlerini_ekle(cursor, kayit):

    if kayit["kaynak_kaydi"]["kaynak"] != "bebu_web":
        raise ValueError("API tarifi aktarim onayi bekliyor.")

    eklenen_sayisi = 0

    for malzeme in kayit["malzemeler"]:

        ad = malzeme["ad"]

        # Protein eslestirmesi yoksa malzemeyi atla
        if ad not in protein_eslestirme:
            continue

        protein = protein_eslestirme[ad]

        # Malzeme ID degerini bul
        malzeme_id = kayit_id_getir(
            cursor,
            "malzeme",
            ad
        )

        if malzeme_id is None:
            raise ValueError("Malzeme bulunamadi: " + ad)

        # Protein turunun ID degerini bul
        protein_id = kayit_id_getir(
            cursor,
            "protein_turu",
            protein
        )

        if protein_id is None:
            raise ValueError("Protein turu bulunamadi: " + protein)

        # Malzeme ve protein iliskisini ekle
        cursor.execute("""
            INSERT INTO public.malzeme_protein
                (malzeme_id, protein_id)
            VALUES (%s, %s)
            ON CONFLICT (malzeme_id, protein_id)
            DO NOTHING
            RETURNING protein_id;
        """, (malzeme_id, protein_id))

        sonuc = cursor.fetchone()

        if sonuc is not None:

            eklenen_sayisi += 1
            print("Protein iliskisi eklendi:", ad, "-", protein)

        else:

            print("Mevcut protein iliskisi korundu:", ad)

    return eklenen_sayisi