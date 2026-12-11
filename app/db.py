
import os

from data_import.db_connection import baglanti_kur
from data_import.db_connection import test_baglantisi_kur


# Test veritabaninin sunucu adresi
TEST_HOST = "ep-lucky-rain-bjxg4gh4.c-3.eu-west-2.aws.neon.tech"


# Calisma ortamina gore baglanti sec
def ortam_baglantisi_kur():

    ortam = os.getenv("BEBU_DB_MODE", "ana")

    if ortam == "test":

        return test_baglantisi_kur(TEST_HOST)

    elif ortam == "ana":

        return baglanti_kur()

    else:

        raise ValueError("Gecersiz veritabani ortami.")


# Salt okunur veritabani baglantisi
def okuma_baglantisi_kur():

    baglanti = ortam_baglantisi_kur()

    try:

        baglanti.set_session(
            readonly=True,
            autocommit=False
        )

        return baglanti

    except Exception:

        baglanti.close()
        raise


# Veritabanina yazma baglantisi
def yazma_baglantisi_kur():

    ortam = os.getenv("BEBU_DB_MODE", "ana")

    # Ana veritabanina yazmayi simdilik engelle
    if ortam != "test":

        raise RuntimeError(
            "Yazma islemleri sadece test ortaminda yapilabilir."
        )

    baglanti = ortam_baglantisi_kur()

    try:

        baglanti.set_session(
            readonly=False,
            autocommit=False
        )

        return baglanti

    except Exception:

        baglanti.close()
        raise
