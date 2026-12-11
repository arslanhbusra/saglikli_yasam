import json
from pathlib import Path

from db_connection import baglanti_kur
from aktarim_ortak import kayit_id_getir
from aktarim_ortak import kayit_getir_veya_ekle

from eslestirmeler import web_spor_turleri
from eslestirmeler import api_spor_turleri
from eslestirmeler import kas_grubu_eslestirme
from eslestirmeler import ekipman_eslestirme

from miktar_donustur import isim_duzenle


# JSON dosyasini oku
def json_oku(dosya_adi):

    yol = Path(__file__).parent / dosya_adi

    with open(yol, "r", encoding="utf-8") as dosya:
        return json.load(dosya)


# Egzersiz bilgilerini SQL aktarimina hazirla
def egzersiz_hazirla(egzersiz):

    kaynak = egzersiz["kaynak"]
    ad = isim_duzenle(egzersiz["ad"])

    kaslar = []
    ekipmanlar = []

    if kaynak == "bebu_web":

        spor = web_spor_turleri[ad]

        for kas in egzersiz["kas_gruplari"]:
            kaslar.append(isim_duzenle(kas))

        ekipmanlar = egzersiz["ekipmanlar"]

    elif kaynak == "wger":

        kaynak_id = int(egzersiz["kaynak_id"])
        spor = api_spor_turleri[kaynak_id]

        for kas in egzersiz["kas_gruplari"]:
            kaslar.append(kas_grubu_eslestirme[kas])

        for ekipman in egzersiz["ekipmanlar"]:
            ekipmanlar.append(
                ekipman_eslestirme[ekipman]
            )

    else:

        raise ValueError("Bilinmeyen kaynak: " + kaynak)

    return {
        "ad": egzersiz["ad"],
        "aciklama": egzersiz["aciklama"],
        "spor_turu": spor,
        "kaslar": list(dict.fromkeys(kaslar)),
        "ekipmanlar": list(dict.fromkeys(ekipmanlar)),
        "kaynak_kaydi": egzersiz
    }


if __name__ == "__main__":

    web_egzersizler = json_oku("web_egzersizler.json")
    api_egzersizler = json_oku("egzersizler.json")

    tum_egzersizler = web_egzersizler + api_egzersizler

    baglanti = baglanti_kur()
    baglanti.set_session(readonly=True)

    cursor = baglanti.cursor()

    kas_sayisi = 0
    ekipman_sayisi = 0

    yeni_kaslar = set()

    eksik_sporlar = set()
    eksik_ekipmanlar = set()

    hazirlananlar = []

    print("EGZERSIZ AKTARIM PLANI")
    print("=" * 60)

    for egzersiz in tum_egzersizler:

        kayit = egzersiz_hazirla(egzersiz)

        spor_id = kayit_id_getir(
            cursor,
            "spor_turu",
            kayit["spor_turu"]
        )

        if spor_id is None:
            eksik_sporlar.add(kayit["spor_turu"])

        hazirlananlar.append(kayit)

        kas_sayisi += len(kayit["kaslar"])
        ekipman_sayisi += len(kayit["ekipmanlar"])

        print("\nEgzersiz:", kayit["ad"])
        print("Spor ID:", spor_id)
        print("Kaslar:", kayit["kaslar"])
        print("Ekipmanlar:", kayit["ekipmanlar"])

    # Benzersiz kas ve ekipmanlari topla
    tum_kaslar = set()
    tum_ekipmanlar = set()

    for kayit in hazirlananlar:

        tum_kaslar.update(kayit["kaslar"])
        tum_ekipmanlar.update(kayit["ekipmanlar"])

    # Kas gruplarini kontrol et
    print("\nYENI KAS GRUPLARI")
    print("-" * 60)

    for kas in sorted(tum_kaslar):

        kas_id = kayit_getir_veya_ekle(
            cursor,
            "kas_grubu",
            kas,
            deneme=True
        )

        if kas_id is None:
            yeni_kaslar.add(kas)

    # Ekipmanlari kontrol et
    for ekipman in tum_ekipmanlar:

        ekipman_id = kayit_id_getir(
            cursor,
            "ekipman",
            ekipman
        )

        if ekipman_id is None:
            eksik_ekipmanlar.add(ekipman)

    # Mevcut egzersizleri kontrol et
    cursor.execute("""
        SELECT ad
        FROM public.egzersiz;
    """)

    mevcut_egzersizler = set()

    for satir in cursor.fetchall():
        mevcut_egzersizler.add(
            isim_duzenle(satir[0])
        )

    cakisan_egzersizler = []

    for kayit in hazirlananlar:

        if isim_duzenle(kayit["ad"]) in mevcut_egzersizler:
            cakisan_egzersizler.append(kayit["ad"])

    print("\nGENEL AKTARIM PLANI")
    print("=" * 60)

    print("Web egzersizi:", len(web_egzersizler))
    print("API egzersizi:", len(api_egzersizler))
    print("Toplam egzersiz:", len(hazirlananlar))
    print("Kas iliskisi:", kas_sayisi)
    print("Ekipman iliskisi:", ekipman_sayisi)
    print("Yeni kas grubu:", len(yeni_kaslar))
    print("Eksik spor turu:", len(eksik_sporlar))
    print("Eksik ekipman:", len(eksik_ekipmanlar))
    print("Mevcut egzersizle cakisma:", len(cakisan_egzersizler))

    for ad in cakisan_egzersizler:
        print("Cakisan egzersiz:", ad)

    cursor.close()
    baglanti.close()

    print("\nVeritabaninda degisiklik yapilmadi.")