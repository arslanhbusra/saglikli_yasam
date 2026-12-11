
from data_import.db_connection import baglanti_kur


# Salt okunur veritabani baglantisi
def okuma_baglantisi_kur():

    baglanti = baglanti_kur()

    try:

        baglanti.set_session(
            readonly=True,
            autocommit=False
        )

        return baglanti

    except Exception:

        baglanti.close()
        raise
