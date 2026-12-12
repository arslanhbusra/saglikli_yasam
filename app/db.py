
import os
import psycopg2
import certifi

from data_import.db_connection import baglanti_kur
from data_import.db_connection import test_baglantisi_kur


# Test veritabaninin sunucu adresi
TEST_HOST = "ep-lucky-rain-bjxg4gh4.c-3.eu-west-2.aws.neon.tech"


# Render sunum veritabanina baglan
def sunum_baglantisi_kur():

    host = os.environ["BEBU_SUNUM_HOST"]

    if host == TEST_HOST:
        raise ValueError("Sunum ve test sunucusu ayni olamaz.")

    baglanti = psycopg2.connect(
        host=host,
        port=5432,
        dbname="saglikli_yasam",
        user="bebu_sunum_app",
        password=os.environ["BEBU_SUNUM_PASSWORD"],
        sslmode="verify-full",
        sslrootcert=certifi.where(),
        connect_timeout=15
    )

    return baglanti


# Calisma ortamina gore baglanti sec
def ortam_baglantisi_kur():

    ortam = os.getenv("BEBU_DB_MODE", "ana")

    # Render yayin ortami
    if os.getenv("BEBU_YAYIN_ADRESI"):

        if ortam != "test":
            raise ValueError("Yayin ortami ayari hatali.")

        return sunum_baglantisi_kur()

    # Yerel test ortami
    if ortam == "test":

        return test_baglantisi_kur(TEST_HOST)

    # Ana veritabani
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

    # Ana veritabanina yazmayi engelle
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
