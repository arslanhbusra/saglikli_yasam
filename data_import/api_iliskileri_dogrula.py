
import json

from db_connection import test_baglantisi_kur
from api_egzersiz_hazirla import api_egzersizlerini_hazirla
from kaynak_sql import kaynak_hazirla
from api_rollback_test import test_host


# Egzersiz iliskilerini getir
def iliskileri_getir(cursor, sorgu, egzersiz_id):

    cursor.execute(sorgu, (egzersiz_id,))

    return set(satir[0] for satir in cursor.fetchall())


# Tek bir API egzersizini kontrol et
def egzersizi_dogrula(cursor, kayit):

    hatalar = []

    kaynak = kaynak_hazirla(kayit["kaynak_kaydi"])

    cursor.execute("""
        SELECT
            e.egzersiz_id,
            e.ad,
            e.aciklama,
            s.ad,
            k.kaynak_url,
            k.lisans,
            k.yazar,
            k.yazar_gecmisi,
            k.ekipman_durumu
        FROM public.egzersiz e
        JOIN public.spor_turu s
            ON e.spor_id = s.spor_id
        JOIN public.egzersiz_kaynak k
            ON e.egzersiz_id = k.egzersiz_id
        WHERE k.kaynak = 'wger'
            AND k.kaynak_id = %s;
    """, (kaynak["kaynak_id"],))

    sonuc = cursor.fetchone()

    if sonuc is None:
        return ["Egzersiz veya kaynak kaydi bulunamadi."]

    egzersiz_id = sonuc[0]

    # Temel egzersiz bilgilerini kontrol et
    if sonuc[1] != kayit["ad"]:
        hatalar.append("Egzersiz adi")

    if sonuc[2] != kayit["aciklama"]:
        hatalar.append("Aciklama")

    if sonuc[3] != kayit["spor_turu"]:
        hatalar.append("Spor turu")

    # Kaynak bilgilerini kontrol et
    if sonuc[4] != kaynak["kaynak_url"]:
        hatalar.append("Kaynak URL")

    if sonuc[5] != kaynak["lisans"]:
        hatalar.append("Lisans")

    if sonuc[6] != kaynak["yazar"]:
        hatalar.append("Yazar")

    if sonuc[7] is None:

        hatalar.append("Yazar ve ceviri bilgileri eksik")

    else:

        try:

            mevcut_gecmis = json.loads(sonuc[7])

            beklenen_gecmis = json.loads(
                kaynak["yazar_gecmisi"]
            )

            if mevcut_gecmis != beklenen_gecmis:
                hatalar.append("Yazar ve ceviri bilgileri")

        except (ValueError, TypeError):

            hatalar.append("Yazar gecmisi JSON hatasi")

    if sonuc[8] != kaynak["ekipman_durumu"]:
        hatalar.append("Ekipman durumu")

    # Kas grubu iliskilerini kontrol et
    mevcut_kaslar = iliskileri_getir(
        cursor,
        """
        SELECT k.ad
        FROM public.egzersiz_kas ek
        JOIN public.kas_grubu k
            ON ek.kas_id = k.kas_id
        WHERE ek.egzersiz_id = %s;
        """,
        egzersiz_id
    )

    if mevcut_kaslar != set(kayit["kaslar"]):
        hatalar.append("Kas grubu iliskileri")

    # Ekipman iliskilerini kontrol et
    mevcut_ekipmanlar = iliskileri_getir(
        cursor,
        """
        SELECT e.ad
        FROM public.egzersiz_ekipman ee
        JOIN public.ekipman e
            ON ee.ekipman_id = e.ekipman_id
        WHERE ee.egzersiz_id = %s;
        """,
        egzersiz_id
    )

    if mevcut_ekipmanlar != set(kayit["ekipmanlar"]):
        hatalar.append("Ekipman iliskileri")

    return hatalar


# Ana program
if __name__ == "__main__":

    hazir, bekleyen = api_egzersizlerini_hazirla()

    if len(hazir) != 12:
        raise ValueError("Beklenen API kayit sayisi 12.")

    baglanti = test_baglantisi_kur(test_host)

    hatali_kayit = 0
    genel_hatalar = []

    try:

        baglanti.set_session(readonly=True)

        with baglanti.cursor() as cursor:

            print("\nAPI EGZERSIZ ILISKI KONTROLU")
            print("=" * 60)

            for kayit in hazir:

                hatalar = egzersizi_dogrula(
                    cursor, kayit
                )

                if hatalar:

                    hatali_kayit += 1

                    print(kayit["ad"], "-> UYUMSUZ")

                    for hata in hatalar:
                        print("  Hata:", hata)

                else:

                    print(kayit["ad"], "-> UYGUN")

            # Veritabanindaki API kaynak ID degerleri
            cursor.execute("""
                SELECT kaynak_id
                FROM public.egzersiz_kaynak
                WHERE kaynak = 'wger';
            """)

            mevcut_idler = set(
                satir[0] for satir in cursor.fetchall()
            )

            beklenen_idler = set()

            for kayit in hazir:

                beklenen_idler.add(
                    str(kayit["kaynak_kaydi"]["kaynak_id"])
                )

            if mevcut_idler != beklenen_idler:

                genel_hatalar.append(
                    "API kaynak ID listesi uyusmuyor."
                )

            # Inceleme bekleyen kayitlar aktarilmis mi?
            bekleyen_idler = set()

            for kayit in bekleyen:

                bekleyen_idler.add(
                    str(kayit["kaynak_id"])
                )

            izinsiz_idler = mevcut_idler & bekleyen_idler

            if izinsiz_idler:

                genel_hatalar.append(
                    "Inceleme bekleyen kayitlar aktarilmis."
                )

        print("\nGENEL KONTROL SONUCU")
        print("=" * 60)

        print("Kontrol edilen API egzersizi:", len(hazir))
        print("Uygun egzersiz:", len(hazir) - hatali_kayit)
        print("Hatali egzersiz:", hatali_kayit)
        print("Veritabanindaki API kaydi:", len(mevcut_idler))
        print("Izinsiz aktarilan kayit:", len(izinsiz_idler))
        print("Genel kontrol hatasi:", len(genel_hatalar))

        for hata in genel_hatalar:
            print("-", hata)

        if hatali_kayit or genel_hatalar:
            raise ValueError("API iliski kontrolu basarisiz.")

        print("Tum API kayitlari ve iliskileri uygun.")

    finally:

        baglanti.close()

        print("Veritabaninda degisiklik yapilmadi.")
