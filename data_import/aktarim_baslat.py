from tarif_aktar import json_oku
from tarif_aktar import tarif_hazirla
from egzersiz_aktar import egzersiz_hazirla
from db_connection import baglanti_kur

from tarif_sql import tarif_ekle
from egzersiz_sql import egzersiz_ekle

from tarif_iliskileri import tarif_malzemelerini_ekle
from tarif_iliskileri import tarif_beslenmelerini_ekle
from tarif_iliskileri import malzeme_proteinlerini_ekle

from kaynak_sql import tarif_kaynagini_ekle
from kaynak_sql import egzersiz_kaynagini_ekle

from aktarim_kontrol import sema_kontrol

from aktarim_kisit_kontrol import veri_tipi_kontrol
from aktarim_kisit_kontrol import anahtar_kontrol
from aktarim_kisit_kontrol import foreign_key_kontrol


# Web verilerini aktarima hazirla
def verileri_hazirla():

    web_tarifler = json_oku("web_tarifler.json")
    web_egzersizler = json_oku("web_egzersizler.json")

    tarifler = []
    egzersizler = []

    for tarif in web_tarifler:
        tarifler.append(tarif_hazirla(tarif))

    for egzersiz in web_egzersizler:
        egzersizler.append(egzersiz_hazirla(egzersiz))

    return tarifler, egzersizler


# Tarifleri ve iliskilerini aktar
def tarifleri_aktar(cursor, tarifler):

    toplam_tarif = 0

    for kayit in tarifler:

        print("\nTarif:", kayit["tarif_adi"])

        tarif_id = tarif_ekle(cursor, kayit)

        tarif_malzemelerini_ekle(
            cursor, tarif_id, kayit
        )

        tarif_beslenmelerini_ekle(
            cursor, tarif_id, kayit
        )

        malzeme_proteinlerini_ekle(
            cursor, kayit
        )

        tarif_kaynagini_ekle(
            cursor, tarif_id, kayit
        )

        toplam_tarif += 1

    return toplam_tarif


# Egzersizleri ve iliskilerini aktar
def egzersizleri_aktar(cursor, egzersizler):

    toplam_egzersiz = 0

    for kayit in egzersizler:

        print("\nEgzersiz:", kayit["ad"])

        egzersiz_id = egzersiz_ekle(cursor, kayit)

        egzersiz_kaynagini_ekle(
            cursor, egzersiz_id, kayit
        )

        toplam_egzersiz += 1

    return toplam_egzersiz

# Aktarim oncesi tum kontrolleri yap
def aktarim_on_kontrol(cursor):

    print("\nAKTARIM ONCESI GUVENLIK KONTROLU")
    print("=" * 60)

    hatalar = sema_kontrol(cursor)

    hatalar.extend(veri_tipi_kontrol(cursor))

    hatalar.extend(anahtar_kontrol(cursor))

    hatalar.extend(foreign_key_kontrol(cursor))

    if hatalar:

        raise ValueError(
            "Veritabani semasi aktarima uygun degil."
        )

    print("\nTum sema kontrolleri basarili.")
    print("Veritabani semasi aktarima uygun.")

# Transaction islemlerini yonet
def aktarimi_calistir(tarifler, egzersizler, kalici=False):

    baglanti = baglanti_kur()

    try:

        baglanti.set_session(
            readonly=False,
            autocommit=False
        )

        with baglanti.cursor() as cursor:

            # Once guvenlik kontrollerini yap
            aktarim_on_kontrol(cursor)

            print("\nVeri aktarimi baslatildi.")

            toplam_tarif = tarifleri_aktar(
                cursor, tarifler
            )

            toplam_egzersiz = egzersizleri_aktar(
                cursor, egzersizler
            )

        if kalici:

            baglanti.commit()
            print("COMMIT: Veriler kaydedildi.")

        else:

            baglanti.rollback()
            print("ROLLBACK: Deneme kayitlari geri alindi.")

        print("\nAKTARIM SONUCU")
        print("=" * 60)

        print("Islenen tarif:", toplam_tarif)
        print("Islenen egzersiz:", toplam_egzersiz)

    except Exception as hata:

        baglanti.rollback()

        print("\nAKTARIM HATASI:", hata)
        print("ROLLBACK: Kayit degisiklikleri geri alindi.")

        raise

    finally:

        baglanti.close()
        print("Veritabani baglantisi kapatildi.")

# Ana program - simdilik sadece deneme
if __name__ == "__main__":

    tarifler, egzersizler = verileri_hazirla()

    print("\nANA VERI AKTARIM PLANI")
    print("=" * 60)

    print("\nTARIFLER")
    print("-" * 60)

    for tarif in tarifler:
        print("-", tarif["tarif_adi"])

    print("\nEGZERSIZLER")
    print("-" * 60)

    for egzersiz in egzersizler:
        print("-", egzersiz["ad"])

    print("\nGENEL KONTROL SONUCU")
    print("=" * 60)

    print("Hazirlanan web tarifi:", len(tarifler))
    print("Hazirlanan web egzersizi:", len(egzersizler))
    print("Toplam hazirlanan kayit:",
          len(tarifler) + len(egzersizler))

    print("\nAPI aktarimi henuz etkin degil.")
    print("Deneme modu tamamlandi.")
    print("Veritabaninda degisiklik yapilmadi.")