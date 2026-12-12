import os

from flask import Blueprint, jsonify, request
from flask import redirect, session

from app.db import okuma_baglantisi_kur
from app.auth import kullanici_kontrol

from urllib.parse import urlsplit
from psycopg2.errors import ForeignKeyViolation

from app.db import yazma_baglantisi_kur
from app.auth import csrf_kontrol
from app.admin_tarif_iliskileri import tarif_iliskilerini_kaydet


admin_bp = Blueprint("admin", __name__)


# Yonetici yetkisini kontrol et
def admin_kontrol():

    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return None, (jsonify({
            "mesaj": "Yonetici islemleri su anda kapali."
        }), 403)

    if session.get("kullanici_id") is None:

        return None, (jsonify({
            "mesaj": "Giris yapmaniz gerekiyor."
        }), 401)

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        return kullanici_kontrol(
            baglanti, "yonetici"
        )

    except Exception:

        return None, (jsonify({
            "mesaj": "Yonetici yetkisi kontrol edilemedi."
        }), 503)

    finally:

        if baglanti is not None:
            baglanti.close()


# Yonetici HTML sayfasini koru
@admin_bp.before_app_request
def admin_sayfa_kontrol():

    if request.path != "/admin.html":

        return None

    kullanici, hata = admin_kontrol()

    if hata is not None:

        if hata[1] == 401:

            return redirect("/giris.html")

        return hata

    return None


# Yonetici sayfasinin onbellekte saklanmasini engelle
@admin_bp.after_app_request
def admin_onbellek_kontrol(cevap):

    if request.path == "/admin.html":

        cevap.headers["Cache-Control"] = "no-store"

    return cevap


# Yonetici yetki API'si
@admin_bp.route(
    "/api/admin/yetki",
    methods=["GET"]
)
def yonetici_yetkisi():

    kullanici, hata = admin_kontrol()

    if hata is not None:
        return hata

    return jsonify({
        "yetkili": True,
        "kullanici_id": kullanici["kullanici_id"],
        "ad": kullanici["ad"],
        "soyad": kullanici["soyad"],
        "kullanici_turu": "yonetici"
    })

# Tarif formundan gelen bilgileri kontrol et
def tarif_verisini_kontrol_et(veri):

    if not isinstance(veri, dict):
        raise ValueError("Gecersiz veri.")

    tarif_adi = veri.get("tarif_adi")
    yapilis = veri.get("yapilis")
    kategori_id = veri.get("kategori_id")
    mutfak_id = veri.get("mutfak_id")
    gorsel_url = veri.get("gorsel_url")

    if not isinstance(tarif_adi, str):
        raise ValueError("Tarif adi giriniz.")

    if not isinstance(yapilis, str):
        raise ValueError("Tarifin yapilisini giriniz.")

    tarif_adi = tarif_adi.strip()
    yapilis = yapilis.strip()

    if not tarif_adi or len(tarif_adi) > 200:
        raise ValueError("Gecersiz tarif adi.")

    if not yapilis or len(yapilis) > 20000:
        raise ValueError("Gecersiz tarif yapilisi.")

    if "\x00" in tarif_adi or "\x00" in yapilis:
        raise ValueError("Gecersiz metin.")

    if type(kategori_id) is not int:
        raise ValueError("Kategori seciniz.")

    if not 1 <= kategori_id <= 2147483647:
        raise ValueError("Gecersiz kategori ID.")

    if mutfak_id is not None:

        if type(mutfak_id) is not int:
            raise ValueError("Gecersiz mutfak ID.")

        if not 1 <= mutfak_id <= 2147483647:
            raise ValueError("Gecersiz mutfak ID.")

    if gorsel_url is not None:

        if not isinstance(gorsel_url, str):
            raise ValueError("Gecersiz gorsel adresi.")

        gorsel_url = gorsel_url.strip()

        if not gorsel_url:
            gorsel_url = None

        else:

            if len(gorsel_url) > 2048:
                raise ValueError("Gorsel adresi cok uzun.")

            if any(c.isspace() or ord(c) < 32 for c in gorsel_url):
                raise ValueError("Gecersiz gorsel adresi.")

            adres = urlsplit(gorsel_url)

            if (
                adres.scheme not in ("http", "https")
                or not adres.hostname
                or adres.username is not None
                or adres.password is not None
            ):
                raise ValueError("Gecersiz gorsel adresi.")

    return (
        tarif_adi,
        yapilis,
        kategori_id,
        mutfak_id,
        gorsel_url
    )


# Kategori ve mutfak kayitlarini kontrol et
def tarif_iliskilerini_kontrol_et(
    cursor, kategori_id, mutfak_id
):

    cursor.execute("""
        SELECT kategori_id
        FROM public.tarif_kategorisi
        WHERE kategori_id = %s;
    """, (kategori_id,))

    if cursor.fetchone() is None:
        raise ValueError("Kategori bulunamadi.")

    if mutfak_id is not None:

        cursor.execute("""
            SELECT mutfak_id
            FROM public.mutfak
            WHERE mutfak_id = %s;
        """, (mutfak_id,))

        if cursor.fetchone() is None:
            raise ValueError("Mutfak bulunamadi.")


# Yonetici yazma islemlerinde ortak guvenlik kontrolu
def admin_yazma_kontrol(baglanti):

    kullanici, hata = kullanici_kontrol(
        baglanti, "yonetici"
    )

    if hata is not None:
        return hata

    return csrf_kontrol()

# Yeni tarif ekle
@admin_bp.route("/api/admin/tarifler", methods=["POST"])
def admin_tarif_ekle():

    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return jsonify({
            "mesaj": "Yonetici islemleri su anda kapali."
        }), 403

    baglanti = None

    try:

        baglanti = yazma_baglantisi_kur()

        hata = admin_yazma_kontrol(baglanti)

        if hata is not None:
            return hata

        ham_veri = request.get_json(silent=True)

        veri = tarif_verisini_kontrol_et(ham_veri)

        with baglanti.cursor() as cursor:

            tarif_iliskilerini_kontrol_et(
                cursor, veri[2], veri[3]
            )

            cursor.execute("""
                INSERT INTO public.tarif (
                    tarif_adi,
                    yapilis,
                    kategori_id,
                    mutfak_id,
                    gorsel_url
                )
                VALUES (%s, %s, %s, %s, %s)

                RETURNING tarif_id;

            """, veri)

            tarif_id = cursor.fetchone()[0]

            tarif_iliskilerini_kaydet(
                cursor,
                tarif_id,
                ham_veri
            )

        baglanti.commit()

        return jsonify({
            "mesaj": "Tarif eklendi.",
            "tarif_id": tarif_id
        }), 201

    except ValueError as hata:

        if baglanti is not None:
            baglanti.rollback()

        return jsonify({
            "mesaj": str(hata)
        }), 400

    except ForeignKeyViolation:

        if baglanti is not None:
            baglanti.rollback()

        return jsonify({
            "mesaj": "Tarif iliskileri gecersiz."
        }), 409

    except Exception:

        if baglanti is not None:
            baglanti.rollback()

        return jsonify({
            "mesaj": "Tarif eklenemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# Mevcut tarifi guncelle
@admin_bp.route(
    "/api/admin/tarifler/<int:tarif_id>",
    methods=["PUT"]
)
def admin_tarif_guncelle(tarif_id):

    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return jsonify({
            "mesaj": "Yonetici islemleri su anda kapali."
        }), 403

    if not 1 <= tarif_id <= 2147483647:

        return jsonify({
            "mesaj": "Gecersiz tarif ID."
        }), 400

    baglanti = None

    try:

        baglanti = yazma_baglantisi_kur()

        hata = admin_yazma_kontrol(baglanti)

        if hata is not None:
            return hata

        ham_veri = request.get_json(silent=True)

        veri = tarif_verisini_kontrol_et(ham_veri)

        with baglanti.cursor() as cursor:

            tarif_iliskilerini_kontrol_et(
                cursor, veri[2], veri[3]
            )

            cursor.execute("""
                UPDATE public.tarif

                SET tarif_adi = %s,
                    yapilis = %s,
                    kategori_id = %s,
                    mutfak_id = %s,
                    gorsel_url = %s

                WHERE tarif_id = %s

                RETURNING tarif_id;

            """, veri + (tarif_id,))

            sonuc = cursor.fetchone()

            if sonuc is None:

                return jsonify({
                    "mesaj": "Tarif bulunamadi."
                }), 404

            tarif_iliskilerini_kaydet(
                cursor,
                tarif_id,
                ham_veri
            )

        baglanti.commit()

        return jsonify({
            "mesaj": "Tarif guncellendi.",
            "tarif_id": tarif_id
        }), 200

    except ValueError as hata:

        if baglanti is not None:
            baglanti.rollback()

        return jsonify({
            "mesaj": str(hata)
        }), 400

    except ForeignKeyViolation:

        if baglanti is not None:
            baglanti.rollback()

        return jsonify({
            "mesaj": "Tarif iliskileri gecersiz."
        }), 409

    except Exception:

        if baglanti is not None:
            baglanti.rollback()

        return jsonify({
            "mesaj": "Tarif guncellenemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# Tarifi sil
@admin_bp.route(
    "/api/admin/tarifler/<int:tarif_id>",
    methods=["DELETE"]
)
def admin_tarif_sil(tarif_id):

    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return jsonify({
            "mesaj": "Yonetici islemleri su anda kapali."
        }), 403

    if not 1 <= tarif_id <= 2147483647:

        return jsonify({
            "mesaj": "Gecersiz tarif ID."
        }), 400

    baglanti = None

    try:

        baglanti = yazma_baglantisi_kur()

        hata = admin_yazma_kontrol(baglanti)

        if hata is not None:
            return hata

        with baglanti.cursor() as cursor:

            # Tarif mevcut mu?
            cursor.execute("""
                SELECT tarif_id
                FROM public.tarif
                WHERE tarif_id = %s
                FOR UPDATE;
            """, (tarif_id,))

            if cursor.fetchone() is None:

                return jsonify({
                    "mesaj": "Tarif bulunamadi."
                }), 404

            # Tarif bir gunluk menude kullaniliyor mu?
            cursor.execute("""
                SELECT EXISTS (
                    SELECT 1
                    FROM public.menu_detay
                    WHERE tarif_id = %s
                );
            """, (tarif_id,))

            if cursor.fetchone()[0]:

                return jsonify({
                    "mesaj":
                    "Tarif gunluk menude kullaniliyor."
                }), 409

            # Favori baglantilarini sil
            cursor.execute("""
                DELETE FROM public.favori_tarif
                WHERE tarif_id = %s;
            """, (tarif_id,))

            # Malzeme baglantilarini sil
            cursor.execute("""
                DELETE FROM public.tarif_malzeme
                WHERE tarif_id = %s;
            """, (tarif_id,))

            # Beslenme turu baglantilarini sil
            cursor.execute("""
                DELETE FROM public.tarif_beslenme
                WHERE tarif_id = %s;
            """, (tarif_id,))

            # Tarif kaydini sil
            # Kaynak kayitlari CASCADE ile silinir
            cursor.execute("""
                DELETE FROM public.tarif
                WHERE tarif_id = %s;
            """, (tarif_id,))

        baglanti.commit()

        return jsonify({
            "mesaj": "Tarif silindi.",
            "tarif_id": tarif_id
        }), 200

    except ForeignKeyViolation:

        if baglanti is not None:
            baglanti.rollback()

        return jsonify({
            "mesaj": "Tarif iliskili kayitlar nedeniyle silinemedi."
        }), 409

    except Exception:

        if baglanti is not None:
            baglanti.rollback()

        return jsonify({
            "mesaj": "Tarif silinemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()
