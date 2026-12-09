import psycopg2
import os
import certifi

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