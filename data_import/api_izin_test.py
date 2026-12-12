
from unittest.mock import MagicMock
from copy import deepcopy

from api_egzersiz_hazirla import api_egzersizlerini_hazirla
from kaynak_sql import egzersiz_aktarim_izni


test_host = (
    "ep-lucky-rain-bjxg4gh4.c-3.eu-west-2.aws.neon.tech"
)


# Bir izin senaryosunu test et
def izin_testi(ad, cursor, kayit, api_test, beklenen):

    try:

        egzersiz_aktarim_izni(
            cursor,
            kayit,
            api_test
        )

        sonuc = True

    except ValueError:

        sonuc = False

    if sonuc == beklenen:

        print(ad, "-> BASARILI")
        return True

    print(ad, "-> BASARISIZ")
    return False


if __name__ == "__main__":

    hazir, bekleyen = api_egzersizlerini_hazirla()

    # Sahte test veritabani baglantisi
    test_cursor = MagicMock()

    test_cursor.connection.info.host = test_host

    # Sahte ana veritabani baglantisi
    ana_cursor = MagicMock()

    ana_cursor.connection.info.host = "production-host"

    # Teste hazir bir API egzersizi
    api_kaydi = hazir[0]

    # Web kaynakli ornek kayit
    web_kaydi = {
        "kaynak_kaydi": {
            "kaynak": "bebu_web"
        }
    }

    # Kaynak kontrolu tamamlanmamis kayit
    kaynak_eksik = deepcopy(api_kaydi)

    kaynak_eksik["kaynak_kaydi"]["kontrol_durumu"] = (
        "inceleme_gerekli"
    )

    # Aktarim adayi olmayan kayit
    aday_olmayan = deepcopy(api_kaydi)

    aday_olmayan["kaynak_kaydi"]["aktarim_durumu"] = (
        "bekliyor"
    )

    # Inceleme notu bulunan kayit
    inceleme_kaydi = deepcopy(api_kaydi)

    inceleme_kaydi["kaynak_kaydi"]["kontrol_notlari"] = [
        "Inceleme gerekli."
    ]

    # Izin listesinde bulunmayan kayit
    izinsiz_kayit = deepcopy(api_kaydi)

    izinsiz_kayit["kaynak_kaydi"]["kaynak_id"] = 99999

    # Desteklenmeyen kaynak
    bilinmeyen_kayit = deepcopy(api_kaydi)

    bilinmeyen_kayit["kaynak_kaydi"]["kaynak"] = "bilinmeyen"

    # Test senaryolari
    testler = [
        (
            "Web kaydi",
            test_cursor, web_kaydi, False, True
        ),
        (
            "Onayli API kaydi",
            test_cursor, api_kaydi, True, True
        ),
        (
            "API test izni kapali",
            test_cursor, api_kaydi, False, False
        ),
        (
            "Ana veritabani engeli",
            ana_cursor, api_kaydi, True, False
        ),
        (
            "Kaynak kontrolu eksik",
            test_cursor, kaynak_eksik, True, False
        ),
        (
            "Aktarim adayi degil",
            test_cursor, aday_olmayan, True, False
        ),
        (
            "Inceleme bekleyen kayit",
            test_cursor, inceleme_kaydi, True, False
        ),
        (
            "Izinsiz kaynak ID",
            test_cursor, izinsiz_kayit, True, False
        ),
        (
            "Desteklenmeyen kaynak",
            test_cursor, bilinmeyen_kayit, True, False
        )
    ]

    basarili = 0

    print("\nAPI AKTARIM IZIN TESTLERI")
    print("=" * 60)

    for test in testler:

        if izin_testi(*test):
            basarili += 1

    print("\nGENEL SONUC")
    print("=" * 60)

    print("Toplam test:", len(testler))
    print("Basarili test:", basarili)
    print("Basarisiz test:", len(testler) - basarili)

    print("Gercek veritabani baglantisi kurulmadi.")
    print("Veritabaninda degisiklik yapilmadi.")
