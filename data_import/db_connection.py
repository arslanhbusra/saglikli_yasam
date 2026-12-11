import psycopg2
import os
import certifi
import psycopg2
from pathlib import Path
from dotenv import dotenv_values
from pathlib import Path
from dotenv import load_dotenv


# .env dosyasini okuma
env_yolu = Path(__file__).parent.parent / ".env"

load_dotenv(env_yolu)


# Veritabanina baglanma
def baglanti_kur():

    baglanti = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode="verify-full",
        sslrootcert=certifi.where(),
        connect_timeout=15
    )

    return baglanti


# Baglanti testi
if __name__ == "__main__":

    baglanti = baglanti_kur()

    baglanti.set_session(readonly=True)

    cursor = baglanti.cursor()

    cursor.execute("SELECT current_database();")

    sonuc = cursor.fetchone()

    print("Veritabani baglantisi basarili!")
    print("Veritabani:", sonuc[0])

    cursor.close()
    baglanti.close()

    # Test veritabanina baglan
def test_baglantisi_kur(beklenen_host):

    proje_klasoru = Path(__file__).resolve().parent.parent

    ana = dotenv_values(proje_klasoru / ".env")
    test = dotenv_values(proje_klasoru / ".env.test")

    gerekli_alanlar = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD"
    ]

    for alan in gerekli_alanlar:

        if not ana.get(alan) or not test.get(alan):
            raise ValueError("Eksik baglanti bilgisi: " + alan)

    if ana["DB_HOST"] == test["DB_HOST"]:

        raise ValueError(
            "Ana veritabaninda test yapilamaz."
        )

    if test["DB_HOST"] != beklenen_host:

        raise ValueError(
            "Test sunucusu adresi hatali."
        )

    if test["DB_NAME"] != "saglikli_yasam":

        raise ValueError(
            "Test veritabani adi hatali."
        )

    baglanti = psycopg2.connect(
        host=test["DB_HOST"],
        port=test["DB_PORT"],
        dbname=test["DB_NAME"],
        user=test["DB_USER"],
        password=test["DB_PASSWORD"],
        sslmode="require",
        connect_timeout=10
    )

    if baglanti.info.host != beklenen_host:

        baglanti.close()

        raise ValueError("Yanlis sunucuya baglanildi.")

    return baglanti