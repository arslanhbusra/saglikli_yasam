from decimal import Decimal, InvalidOperation


# Malzeme isimlerini standart hale getir
def isim_duzenle(ad):

    ad = ad.strip()
    ad = ad.replace("İ", "i").replace("I", "ı")
    ad = ad.lower()
    ad = ad.replace("i\u0307", "i")
    ad = " ".join(ad.split())

    return ad


# Malzeme miktarlarini sayiya donustur
def miktar_donustur(miktar, birim):

    if miktar is None:
        return None, birim

    miktar = str(miktar).strip().lower()

    if miktar == "bir tutam":
        return Decimal("1"), "tutam"

    try:

        # Kesirli miktarlar
        if "/" in miktar:
            pay, payda = miktar.split("/")
            sayi = Decimal(pay) / Decimal(payda)

        # Tam ve ondalikli sayilar
        else:
            sayi = Decimal(miktar.replace(",", "."))

        if not sayi.is_finite() or sayi <= 0:
            raise ValueError("Gecersiz miktar: " + miktar)

        return sayi, birim

    except InvalidOperation:

        if birim is None:
            return None, miktar

        return None, miktar + " " + birim


# Tekrarlanan malzemeleri birlestir
def malzemeleri_birlestir(malzemeler):

    gruplar = {}

    for malzeme in malzemeler:

        ad = isim_duzenle(malzeme["ad"])

        if ad not in gruplar:
            gruplar[ad] = []

        gruplar[ad].append(malzeme)

    yeni_malzemeler = []

    for ad, grup in gruplar.items():

        # Tekrarlanmayan malzemeler
        if len(grup) == 1:

            malzeme = grup[0].copy()
            malzeme["ad"] = ad

            yeni_malzemeler.append(malzeme)

        # Tekrarlanan malzemeler
        else:

            olculer = []

            for malzeme in grup:

                miktar = malzeme["miktar"]
                birim = malzeme["birim"]

                olcu = ""

                if miktar is not None:
                    olcu = str(miktar)

                if birim is not None:
                    olcu += " " + birim

                olculer.append(olcu.strip())

            yeni_malzemeler.append({
                "ad": ad,
                "miktar": None,
                "birim": " + ".join(olculer)
            })

    return yeni_malzemeler


# Fonksiyonlari test et
if __name__ == "__main__":

    testler = [
        ("250", "gram"),
        ("1.5", "litre"),
        ("1/2", "çay kaşığı"),
        ("1/4", "cup"),
        ("1/3", "cup"),
        ("bir tutam", None),
        ("servis için", None),
        ("damak tadına göre", None),
        ("az miktarda", None)
    ]

    print("MIKTAR DONUSTURME TESTI")
    print("-" * 60)

    for miktar, birim in testler:

        yeni_miktar, yeni_birim = miktar_donustur(
            miktar, birim
        )

        print(
            miktar, "->",
            yeni_miktar, "|",
            yeni_birim
        )