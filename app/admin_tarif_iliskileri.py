
import re
from decimal import Decimal


# ID degerini kontrol et
def id_kontrol(id_degeri):

    if type(id_degeri) is not int:
        raise ValueError("Gecersiz ID.")

    if not 1 <= id_degeri <= 2147483647:
        raise ValueError("Gecersiz ID.")

    return id_degeri


# Malzeme miktarini kontrol et
def miktar_kontrol(miktar):

    if miktar is None:
        return None

    if not re.fullmatch(
        r"[0-9]{1,8}(\.[0-9]{1,2})?",
        str(miktar)
    ):
        raise ValueError("Gecersiz malzeme miktari.")

    miktar = Decimal(str(miktar))

    if miktar <= 0:
        raise ValueError("Miktar sifirdan buyuk olmalidir.")

    return miktar


# Tarifin malzemelerini kaydet
def tarif_malzemelerini_kaydet(cursor, tarif_id, malzemeler):

    if not isinstance(malzemeler, list):
        raise ValueError("Gecersiz malzeme listesi.")

    if len(malzemeler) > 100:
        raise ValueError("Cok fazla malzeme girildi.")

    kayitlar = []
    kullanilan_idler = []

    for malzeme in malzemeler:

        if not isinstance(malzeme, dict):
            raise ValueError("Gecersiz malzeme.")

        malzeme_id = id_kontrol(
            malzeme.get("malzeme_id")
        )

        if malzeme_id in kullanilan_idler:
            raise ValueError("Ayni malzeme tekrar eklenemez.")

        kullanilan_idler.append(malzeme_id)

        miktar = miktar_kontrol(
            malzeme.get("miktar")
        )

        birim = malzeme.get("birim")

        if birim is not None:

            if not isinstance(birim, str):
                raise ValueError("Gecersiz birim.")

            birim = birim.strip()

            if len(birim) > 100 or "\x00" in birim:
                raise ValueError("Gecersiz birim.")

            if not birim:
                birim = None

        # Malzeme veritabaninda mevcut mu?
        cursor.execute("""
            SELECT malzeme_id
            FROM public.malzeme
            WHERE malzeme_id = %s;
        """, (malzeme_id,))

        if cursor.fetchone() is None:
            raise ValueError("Malzeme bulunamadi.")

        kayitlar.append((
            tarif_id,
            malzeme_id,
            miktar,
            birim
        ))

    # Once eski baglantilari kaldir
    cursor.execute("""
        DELETE FROM public.tarif_malzeme
        WHERE tarif_id = %s;
    """, (tarif_id,))

    # Yeni malzeme baglantilarini ekle
    for kayit in kayitlar:

        cursor.execute("""
            INSERT INTO public.tarif_malzeme (
                tarif_id,
                malzeme_id,
                miktar,
                birim
            )
            VALUES (%s, %s, %s, %s);
        """, kayit)


# Tarifin beslenme turlerini kaydet
def tarif_beslenmelerini_kaydet(
    cursor, tarif_id, beslenme_idleri
):

    if not isinstance(beslenme_idleri, list):
        raise ValueError("Gecersiz beslenme listesi.")

    if len(beslenme_idleri) > 100:
        raise ValueError("Cok fazla beslenme turu.")

    secilen_idler = []
    vegan_secildi = False

    for beslenme_id in beslenme_idleri:

        beslenme_id = id_kontrol(beslenme_id)

        if beslenme_id in secilen_idler:
            raise ValueError("Beslenme turu tekrar edemez.")

        cursor.execute("""
            SELECT ad
            FROM public.beslenme_turu
            WHERE beslenme_id = %s;
        """, (beslenme_id,))

        sonuc = cursor.fetchone()

        if sonuc is None:
            raise ValueError("Beslenme turu bulunamadi.")

        if sonuc[0].strip().lower() == "vegan":
            vegan_secildi = True

        secilen_idler.append(beslenme_id)

    # Vegan tarif ayni zamanda vejetaryendir
    if vegan_secildi:

        cursor.execute("""
            SELECT beslenme_id
            FROM public.beslenme_turu
            WHERE LOWER(ad) = 'vejetaryen';
        """)

        sonuc = cursor.fetchone()

        if sonuc is None:
            raise ValueError("Vejetaryen turu bulunamadi.")

        vejetaryen_id = sonuc[0]

        if vejetaryen_id not in secilen_idler:
            secilen_idler.append(vejetaryen_id)

    # Eski baglantilari kaldir
    cursor.execute("""
        DELETE FROM public.tarif_beslenme
        WHERE tarif_id = %s;
    """, (tarif_id,))

    # Yeni baglantilari ekle
    for beslenme_id in secilen_idler:

        cursor.execute("""
            INSERT INTO public.tarif_beslenme (
                tarif_id,
                beslenme_id
            )
            VALUES (%s, %s);
        """, (tarif_id, beslenme_id))


# Tarifin tum iliskilerini yonet
def tarif_iliskilerini_kaydet(cursor, tarif_id, veri):

    if "malzemeler" in veri:

        tarif_malzemelerini_kaydet(
            cursor,
            tarif_id,
            veri["malzemeler"]
        )

    if "beslenme_idleri" in veri:

        tarif_beslenmelerini_kaydet(
            cursor,
            tarif_id,
            veri["beslenme_idleri"]
        )
