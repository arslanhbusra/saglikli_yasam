
import os
import secrets

from flask import session, jsonify, request


# Kullanicinin oturumunu ve yetkisini kontrol et
def kullanici_kontrol(baglanti, gerekli_tur=None):

    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return None, (jsonify({
            "mesaj": "Kullanici islemleri su anda kapali."
        }), 403)

    kullanici_id = session.get("kullanici_id")

    if kullanici_id is None:

        return None, (jsonify({
            "mesaj": "Giris yapmaniz gerekiyor."
        }), 401)

    with baglanti.cursor() as cursor:

        cursor.execute("""
            SELECT
                k.kullanici_id,
                k.ad,
                k.soyad,
                k.kullanici_turu,

                EXISTS (
                    SELECT 1
                    FROM public.uye u
                    WHERE u.kullanici_id = k.kullanici_id
                ) AS uye_mi,

                EXISTS (
                    SELECT 1
                    FROM public.yonetici y
                    WHERE y.kullanici_id = k.kullanici_id
                ) AS yonetici_mi

            FROM public.kullanici k

            WHERE k.kullanici_id = %s;

        """, (kullanici_id,))

        sonuc = cursor.fetchone()

    # Kullanici artik mevcut degilse
    if sonuc is None:

        session.clear()

        return None, (jsonify({
            "mesaj": "Kullanici bulunamadi."
        }), 401)

    kullanici = {
        "kullanici_id": sonuc[0],
        "ad": sonuc[1],
        "soyad": sonuc[2],
        "kullanici_turu": sonuc[3],
        "uye_mi": sonuc[4],
        "yonetici_mi": sonuc[5]
    }

    # Kullanici rolu ile alt tablolar uyumlu mu?
    gecerli_uye = (
        kullanici["kullanici_turu"] == "uye"
        and kullanici["uye_mi"]
        and not kullanici["yonetici_mi"]
    )

    gecerli_yonetici = (
        kullanici["kullanici_turu"] == "yonetici"
        and kullanici["yonetici_mi"]
        and not kullanici["uye_mi"]
    )

    if not gecerli_uye and not gecerli_yonetici:

        return None, (jsonify({
            "mesaj": "Kullanici rolu tutarsiz."
        }), 403)

    # Gerekli kullanici turunu kontrol et
    if gerekli_tur is not None:

        if kullanici["kullanici_turu"] != gerekli_tur:

            return None, (jsonify({
                "mesaj": "Bu islem icin yetkiniz yok."
            }), 403)

    return kullanici, None


# Veri degistiren isteklerde CSRF kontrolu
def csrf_kontrol():

    token = request.headers.get("X-CSRF-Token", "")

    oturum_token = session.get("csrf_token", "")

    if not oturum_token or not secrets.compare_digest(
        token.encode("utf-8"),
        oturum_token.encode("utf-8")
    ):

        return jsonify({
            "mesaj": "Gecersiz guvenlik anahtari."
        }), 403

    return None
