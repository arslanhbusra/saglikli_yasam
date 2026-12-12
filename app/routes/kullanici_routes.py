import os
import re
import secrets

from flask import Blueprint, jsonify, request, session
from flask import current_app

from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash

from app.db import yazma_baglantisi_kur
from app.db import okuma_baglantisi_kur

from app.auth import kullanici_kontrol
from app.auth import csrf_kontrol


# Kullanici API'lerini gruplandir
kullanici_bp = Blueprint("kullanici", __name__)


# Yeni kullanici kaydi
@kullanici_bp.route("/api/kayit", methods=["POST"])
def kullanici_kaydet():

    # Kayit islemini simdilik test ortamiyla sinirla
    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return jsonify({
            "mesaj": "Kayit islemi su anda kapali."
        }), 403

    veri = request.get_json(silent=True)

    if not isinstance(veri, dict):

        return jsonify({
            "mesaj": "Gecersiz veri."
        }), 400

    # Gerekli alanlari kontrol et
    alanlar = ["ad", "soyad", "email", "sifre"]

    for alan in alanlar:

        if not isinstance(veri.get(alan), str):

            return jsonify({
                "mesaj": "Tum alanlari doldurunuz."
            }), 400

    ad = veri["ad"].strip()
    soyad = veri["soyad"].strip()
    email = veri["email"].strip().lower()
    sifre = veri["sifre"]

    # Bos alan kontrolu
    if not ad or not soyad or not email or not sifre.strip():

        return jsonify({
            "mesaj": "Tum alanlari doldurunuz."
        }), 400

    # Ad ve soyad uzunluk kontrolu
    if len(ad) > 100 or len(soyad) > 100:

        return jsonify({
            "mesaj": "Ad veya soyad cok uzun."
        }), 400

    # E-posta bicimini kontrol et
    if len(email) > 254 or not re.fullmatch(
        r"[^@\s]+@[^@\s]+\.[^@\s]+", email
    ):

        return jsonify({
            "mesaj": "Gecersiz e-posta adresi."
        }), 400

    # Sifre uzunlugunu kontrol et
    if len(sifre) < 8 or len(sifre) > 128:

        return jsonify({
            "mesaj": "Sifre 8-128 karakter olmalidir."
        }), 400

    # Disaridan yonetici kaydi yapilmasini engelle
    if veri.get("kullanici_turu", "uye") != "uye":

        return jsonify({
            "mesaj": "Gecersiz kullanici turu."
        }), 400

    baglanti = None

    try:

        # Sifreyi hashle
        sifre_hash = generate_password_hash(
            sifre,
            method="pbkdf2:sha256:1000000"
        )

        baglanti = yazma_baglantisi_kur()

        with baglanti.cursor() as cursor:

            # E-posta daha once kullanilmis mi?
            cursor.execute("""
                SELECT kullanici_id
                FROM public.kullanici
                WHERE LOWER(email) = %s;
            """, (email,))

            if cursor.fetchone() is not None:

                baglanti.rollback()

                return jsonify({
                    "mesaj": "Bu e-posta zaten kayitli."
                }), 409

            # Yeni kullaniciyi kaydet
            cursor.execute("""
                INSERT INTO public.kullanici (
                    ad,
                    soyad,
                    email,
                    sifre_hash,
                    kullanici_turu
                )
                VALUES (%s, %s, %s, %s, 'uye')

                ON CONFLICT (email) DO NOTHING

                RETURNING kullanici_id;

            """, (ad, soyad, email, sifre_hash))

            sonuc = cursor.fetchone()

            if sonuc is None:

                baglanti.rollback()

                return jsonify({
                    "mesaj": "Bu e-posta zaten kayitli."
                }), 409

            kullanici_id = sonuc[0]

            # Trigger uye kaydini olusturdu mu?
            cursor.execute("""
                SELECT kullanici_id
                FROM public.uye
                WHERE kullanici_id = %s;
            """, (kullanici_id,))

            if cursor.fetchone() is None:

                raise RuntimeError(
                    "Uye kaydi olusturulamadi."
                )

        baglanti.commit()

        return jsonify({
            "mesaj": "Kayit basarili.",
            "kullanici_id": kullanici_id,
            "kullanici_turu": "uye"
        }), 201

    except Exception:

        if baglanti is not None:
            baglanti.rollback()

        return jsonify({
            "mesaj": "Kayit islemi basarisiz."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# Kullanici girisi
@kullanici_bp.route("/api/giris", methods=["POST"])
def kullanici_giris():

    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return jsonify({
            "mesaj": "Giris islemi su anda kapali."
        }), 403

    if not current_app.secret_key:

        return jsonify({
            "mesaj": "Oturum ayarlari eksik."
        }), 503

    veri = request.get_json(silent=True)

    if not isinstance(veri, dict):

        return jsonify({
            "mesaj": "Gecersiz veri."
        }), 400

    email = veri.get("email")
    sifre = veri.get("sifre")

    if not isinstance(email, str) or not isinstance(sifre, str):

        return jsonify({
            "mesaj": "E-posta ve sifre giriniz."
        }), 400

    email = email.strip().lower()

    if not email or not sifre or len(email) > 254 or len(sifre) > 128:

        return jsonify({
            "mesaj": "Gecersiz giris bilgileri."
        }), 400

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor() as cursor:

            cursor.execute("""
                SELECT
                    kullanici_id,
                    ad,
                    soyad,
                    sifre_hash,
                    kullanici_turu

                FROM public.kullanici

                WHERE LOWER(email) = %s
                LIMIT 2;

            """, (email,))

            kayitlar = cursor.fetchall()

        if len(kayitlar) != 1:

            return jsonify({
                "mesaj": "E-posta veya sifre hatali."
            }), 401

        kullanici = kayitlar[0]

        kullanici_id = kullanici[0]
        ad = kullanici[1]
        soyad = kullanici[2]
        sifre_hash = kullanici[3]
        kullanici_turu = kullanici[4]

        if not check_password_hash(sifre_hash, sifre):

            return jsonify({
                "mesaj": "E-posta veya sifre hatali."
            }), 401

        # Eski oturum bilgilerini temizle
        session.clear()

        # Yeni oturum olustur
        session["kullanici_id"] = kullanici_id

        session["csrf_token"] = secrets.token_hex(32)

        return jsonify({
            "mesaj": "Giris basarili.",
            "kullanici_id": kullanici_id,
            "ad": ad,
            "soyad": soyad,
            "kullanici_turu": kullanici_turu,
            "csrf_token": session["csrf_token"]
        })

    except Exception:

        return jsonify({
            "mesaj": "Giris islemi basarisiz."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# Aktif oturumu kontrol et
@kullanici_bp.route("/api/oturum", methods=["GET"])
def oturum_kontrol():

    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return jsonify({
            "mesaj": "Oturum islemleri su anda kapali."
        }), 403

    kullanici_id = session.get("kullanici_id")

    if kullanici_id is None:

        return jsonify({
            "giris_yapildi": False
        }), 401

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor() as cursor:

            cursor.execute("""
                SELECT
                    kullanici_id,
                    ad,
                    soyad,
                    kullanici_turu

                FROM public.kullanici

                WHERE kullanici_id = %s;

            """, (kullanici_id,))

            kullanici = cursor.fetchone()

        if kullanici is None:

            session.clear()

            return jsonify({
                "giris_yapildi": False
            }), 401

        return jsonify({
            "giris_yapildi": True,
            "kullanici_id": kullanici[0],
            "ad": kullanici[1],
            "soyad": kullanici[2],
            "kullanici_turu": kullanici[3],
            "csrf_token": session.get("csrf_token")
        })

    except Exception:

        return jsonify({
            "mesaj": "Oturum kontrol edilemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()



# Kullanici cikisi
@kullanici_bp.route("/api/cikis", methods=["POST"])
def kullanici_cikis():

    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return jsonify({
            "mesaj": "Cikis islemi su anda kapali."
        }), 403

    if session.get("kullanici_id") is None:

        return jsonify({
            "mesaj": "Giris yapmaniz gerekiyor."
        }), 401

    token = request.headers.get("X-CSRF-Token", "")
    oturum_token = session.get("csrf_token", "")

    if not oturum_token or not secrets.compare_digest(
        token.encode("utf-8"),
        oturum_token.encode("utf-8")
    ):

        return jsonify({
            "mesaj": "Gecersiz guvenlik anahtari."
        }), 403

    session.clear()

    return jsonify({
        "mesaj": "Cikis basarili."
    })


# Kullanici profilini getir
@kullanici_bp.route("/api/profil", methods=["GET"])
def profil_getir():

    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return jsonify({
            "mesaj": "Profil islemleri su anda kapali."
        }), 403

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        kullanici, hata = kullanici_kontrol(baglanti)

        if hata is not None:
            return hata

        kullanici_id = kullanici["kullanici_id"]

        with baglanti.cursor() as cursor:

            cursor.execute("""
                SELECT
                    k.email,
                    u.kayit_tarihi,
                    y.yetki_seviyesi

                FROM public.kullanici k

                LEFT JOIN public.uye u
                    ON k.kullanici_id = u.kullanici_id

                LEFT JOIN public.yonetici y
                    ON k.kullanici_id = y.kullanici_id

                WHERE k.kullanici_id = %s;

            """, (kullanici_id,))

            sonuc = cursor.fetchone()

        if sonuc is None:

            return jsonify({
                "mesaj": "Kullanici bulunamadi."
            }), 404

        profil = {
            "kullanici_id": kullanici_id,
            "ad": kullanici["ad"],
            "soyad": kullanici["soyad"],
            "email": sonuc[0],
            "kullanici_turu": kullanici["kullanici_turu"]
        }

        if kullanici["kullanici_turu"] == "uye":

            profil["kayit_tarihi"] = (
                sonuc[1].isoformat()
                if sonuc[1] is not None
                else None
            )

        else:

            profil["yetki_seviyesi"] = sonuc[2]

        cevap = jsonify(profil)
        cevap.headers["Cache-Control"] = "no-store"

        return cevap

    except Exception:

        return jsonify({
            "mesaj": "Profil bilgileri getirilemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# Uyenin favori tariflerini getir
@kullanici_bp.route("/api/favoriler", methods=["GET"])
def favorileri_getir():

    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return jsonify({
            "mesaj": "Favori islemleri su anda kapali."
        }), 403

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        kullanici, hata = kullanici_kontrol(
            baglanti, "uye"
        )

        if hata is not None:
            return hata

        kullanici_id = kullanici["kullanici_id"]

        with baglanti.cursor() as cursor:

            cursor.execute("""
                SELECT
                    tarif_id,
                    tarif_adi,
                    kategori_adi,
                    mutfak_adi,
                    gorsel_url

                FROM public.favori_tarifleri_getir(%s)

                ORDER BY tarif_adi;

            """, (kullanici_id,))

            kayitlar = cursor.fetchall()

        favoriler = []

        for satir in kayitlar:

            favoriler.append({
                "tarif_id": satir[0],
                "tarif_adi": satir[1],
                "kategori": satir[2],
                "mutfak": satir[3],
                "gorsel_url": satir[4]
            })

        cevap = jsonify({
            "toplam": len(favoriler),
            "favoriler": favoriler
        })

        cevap.headers["Cache-Control"] = "no-store"

        return cevap

    except Exception:

        return jsonify({
            "mesaj": "Favori tarifler getirilemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# Tarifi favorilere ekle
@kullanici_bp.route(
    "/api/favoriler/<int:tarif_id>",
    methods=["POST"]
)
def favori_ekle(tarif_id):

    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return jsonify({
            "mesaj": "Favori islemleri su anda kapali."
        }), 403

    if tarif_id < 1 or tarif_id > 2147483647:

        return jsonify({
            "mesaj": "Gecersiz tarif ID."
        }), 400

    baglanti = None

    try:

        baglanti = yazma_baglantisi_kur()

        kullanici, hata = kullanici_kontrol(
            baglanti, "uye"
        )

        if hata is not None:
            return hata

        hata = csrf_kontrol()

        if hata is not None:
            return hata

        kullanici_id = kullanici["kullanici_id"]

        with baglanti.cursor() as cursor:

            # Tarif mevcut mu?
            cursor.execute("""
                SELECT tarif_id
                FROM public.tarif
                WHERE tarif_id = %s;
            """, (tarif_id,))

            if cursor.fetchone() is None:

                return jsonify({
                    "mesaj": "Tarif bulunamadi."
                }), 404

            # Favori kaydini olustur
            cursor.execute("""
                INSERT INTO public.favori_tarif (
                    kullanici_id,
                    tarif_id
                )
                VALUES (%s, %s)

                ON CONFLICT (
                    kullanici_id,
                    tarif_id
                ) DO NOTHING

                RETURNING tarif_id;

            """, (kullanici_id, tarif_id))

            sonuc = cursor.fetchone()

            if sonuc is None:

                baglanti.rollback()

                return jsonify({
                    "mesaj": "Tarif zaten favorilerde."
                }), 409

        baglanti.commit()

        return jsonify({
            "mesaj": "Tarif favorilere eklendi.",
            "tarif_id": tarif_id
        }), 201

    except Exception:

        if baglanti is not None:
            baglanti.rollback()

        return jsonify({
            "mesaj": "Favori eklenemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# Tarifi favorilerden sil
@kullanici_bp.route(
    "/api/favoriler/<int:tarif_id>",
    methods=["DELETE"]
)
def favori_sil(tarif_id):

    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return jsonify({
            "mesaj": "Favori islemleri su anda kapali."
        }), 403

    if tarif_id < 1 or tarif_id > 2147483647:

        return jsonify({
            "mesaj": "Gecersiz tarif ID."
        }), 400

    baglanti = None

    try:

        baglanti = yazma_baglantisi_kur()

        kullanici, hata = kullanici_kontrol(
            baglanti, "uye"
        )

        if hata is not None:
            return hata

        hata = csrf_kontrol()

        if hata is not None:
            return hata

        kullanici_id = kullanici["kullanici_id"]

        with baglanti.cursor() as cursor:

            cursor.execute("""
                DELETE FROM public.favori_tarif

                WHERE kullanici_id = %s
                AND tarif_id = %s

                RETURNING tarif_id;

            """, (kullanici_id, tarif_id))

            sonuc = cursor.fetchone()

            if sonuc is None:

                baglanti.rollback()

                return jsonify({
                    "mesaj": "Favori kaydi bulunamadi."
                }), 404

        baglanti.commit()

        return jsonify({
            "mesaj": "Tarif favorilerden silindi.",
            "tarif_id": tarif_id
        }), 200

    except Exception:

        if baglanti is not None:
            baglanti.rollback()

        return jsonify({
            "mesaj": "Favori silinemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()
