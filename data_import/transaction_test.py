from unittest.mock import MagicMock, patch
from aktarim_baslat import aktarimi_calistir


# Transaction davranisini test et
def transaction_test(kalici, hata_olussun):

    baglanti = MagicMock()

    with patch("aktarim_baslat.baglanti_kur",
               return_value=baglanti):

        with patch("aktarim_baslat.aktarim_on_kontrol"):

            with patch("aktarim_baslat.tarifleri_aktar",
                       return_value=6):

                with patch(
                    "aktarim_baslat.egzersizleri_aktar",
                    return_value=8
                ) as egzersiz_aktar:

                    if hata_olussun:

                        egzersiz_aktar.side_effect = ValueError(
                            "Ornek egzersiz aktarim hatasi"
                        )

                    hata_alindi = False

                    try:

                        aktarimi_calistir(
                            [], [], kalici=kalici
                        )

                    except ValueError:

                        hata_alindi = True

    assert hata_alindi == hata_olussun

    if kalici and not hata_olussun:

        baglanti.commit.assert_called_once()
        baglanti.rollback.assert_not_called()

    else:

        baglanti.rollback.assert_called_once()
        baglanti.commit.assert_not_called()

    baglanti.close.assert_called_once()

    print("TEST BASARILI")


# Ana program
if __name__ == "__main__":

    print("\nTEST 1 - DENEME AKTARIMI")
    print("=" * 50)

    transaction_test(False, False)

    print("\nTEST 2 - KALICI AKTARIM")
    print("=" * 50)

    transaction_test(True, False)

    print("\nTEST 3 - HATALI AKTARIM")
    print("=" * 50)

    transaction_test(True, True)

    print("\nGENEL TEST SONUCU")
    print("=" * 50)

    print("Basarili test: 3/3")
    print("Gercek veritabanina baglanilmadi.")