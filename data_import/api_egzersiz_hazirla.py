from egzersiz_aktar import json_oku
from egzersiz_aktar import egzersiz_hazirla
from kaynak_sql import kaynak_hazirla


# API egzersizlerini aktarima hazirla
def api_egzersizlerini_hazirla():

    egzersizler = json_oku(
        "egzersizler_kaynakli.json"
    )

    hazir_egzersizler = []
    bekleyen_egzersizler = []

    for egzersiz in egzersizler:

        # Kontrol notu bulunan kayitlari beklet
        if egzersiz.get("kontrol_notlari"):

            bekleyen_egzersizler.append(egzersiz)
            continue

        # Kaynak bilgilerini kontrol et
        kaynak_hazirla(egzersiz)

        yeni_kayit = egzersiz.copy()

        yeni_kayit["aktarim_durumu"] = "test_adayi"

        # SQL alanlarina uygun hale getir
        kayit = egzersiz_hazirla(yeni_kayit)

        hazir_egzersizler.append(kayit)

    return hazir_egzersizler, bekleyen_egzersizler


# Ana program
if __name__ == "__main__":

    hazir, bekleyen = api_egzersizlerini_hazirla()

    print("\nAKTARIM TESTINE HAZIR EGZERSIZLER")
    print("=" * 60)

    for egzersiz in hazir:

        print("-", egzersiz["ad"])

    print("\nINCELEME BEKLEYEN EGZERSIZLER")
    print("=" * 60)

    for egzersiz in bekleyen:

        print("-", egzersiz["ad"])

        for not_bilgisi in egzersiz["kontrol_notlari"]:

            print("  Not:", not_bilgisi)

    print("\nGENEL SONUC")
    print("=" * 60)

    print("Toplam egzersiz:", len(hazir) + len(bekleyen))
    print("Aktarim testine hazir:", len(hazir))
    print("Inceleme bekleyen:", len(bekleyen))

    print("Veritabaninda degisiklik yapilmadi.")