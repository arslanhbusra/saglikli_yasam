import os
from flask import request
from flask import Blueprint, jsonify
from psycopg2.extras import RealDictCursor

from app.db import okuma_baglantisi_kur
from app.db import yazma_baglantisi_kur

from app.auth import kullanici_kontrol
from app.auth import csrf_kontrol
# Blog API'lerini gruplandir
blog_bp = Blueprint("blog", __name__)


# Tum blog yazilarini getir
@blog_bp.route("/api/bloglar", methods=["GET"])
def bloglari_getir():

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            cursor.execute("""
                SELECT
                    b.blog_id,
                    b.baslik,
                    b.icerik,
                    b.tarih,
                    k.ad AS yazar_adi,

                    (
                        SELECT COUNT(*)
                        FROM public.yorum y
                        WHERE y.blog_id = b.blog_id
                    ) AS yorum_sayisi

                FROM public.blog b

                JOIN public.kullanici k
                    ON b.yazar_id = k.kullanici_id

                ORDER BY b.tarih DESC, b.blog_id DESC;
            """)

            bloglar = cursor.fetchall()

            for blog in bloglar:
                blog["tarih"] = blog["tarih"].isoformat()

        return jsonify({
            "toplam": len(bloglar),
            "bloglar": bloglar
        })

    except Exception:

        return jsonify({
            "durum": "basarisiz",
            "mesaj": "Bloglar getirilemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# ID degerine gore blog detaylarini getir
@blog_bp.route("/api/bloglar/<int:blog_id>", methods=["GET"])
def blog_detay_getir(blog_id):

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            # Blog bilgilerini getir
            cursor.execute("""
                SELECT
                    b.blog_id,
                    b.baslik,
                    b.icerik,
                    b.tarih,
                    k.ad AS yazar_adi

                FROM public.blog b

                JOIN public.kullanici k
                    ON b.yazar_id = k.kullanici_id

                WHERE b.blog_id = %s;

            """, (blog_id,))

            sonuc = cursor.fetchone()

            if sonuc is None:

                return jsonify({
                    "mesaj": "Blog bulunamadi."
                }), 404

            blog = dict(sonuc)

            blog["tarih"] = blog["tarih"].isoformat()

            # Blog yazisina ait yorumlari getir
            cursor.execute("""
                SELECT
                    y.yorum_id,
                    y.icerik,
                    k.ad AS kullanici_adi

                FROM public.yorum y

                JOIN public.kullanici k
                    ON y.kullanici_id = k.kullanici_id

                WHERE y.blog_id = %s

                ORDER BY y.yorum_id;

            """, (blog_id,))

            blog["yorumlar"] = cursor.fetchall()

            blog["yorum_sayisi"] = len(blog["yorumlar"])

        return jsonify(blog)

    except Exception:

        return jsonify({
            "durum": "basarisiz",
            "mesaj": "Blog detaylari getirilemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# Blog yazisina yorum ekle
@blog_bp.route(
    "/api/bloglar/<int:blog_id>/yorumlar",
    methods=["POST"]
)
def yorum_ekle(blog_id):

    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return jsonify({
            "mesaj": "Yorum islemleri su anda kapali."
        }), 403

    if blog_id < 1 or blog_id > 2147483647:

        return jsonify({
            "mesaj": "Gecersiz blog ID."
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

        veri = request.get_json(silent=True)

        if not isinstance(veri, dict):

            return jsonify({
                "mesaj": "Gecersiz veri."
            }), 400

        icerik = veri.get("icerik")

        if not isinstance(icerik, str):

            return jsonify({
                "mesaj": "Yorum icerigi giriniz."
            }), 400

        icerik = icerik.strip()

        # Bos yorum kontrolu
        if not icerik:

            return jsonify({
                "mesaj": "Yorum bos olamaz."
            }), 400

        # Yorum uzunlugu kontrolu
        if len(icerik) > 2000 or "\x00" in icerik:

            return jsonify({
                "mesaj": "Gecersiz yorum icerigi."
            }), 400

        kullanici_id = kullanici["kullanici_id"]

        with baglanti.cursor() as cursor:

            # Blog mevcut mu?
            cursor.execute("""
                SELECT blog_id
                FROM public.blog
                WHERE blog_id = %s;
            """, (blog_id,))

            if cursor.fetchone() is None:

                return jsonify({
                    "mesaj": "Blog bulunamadi."
                }), 404

            # Yeni yorum kaydi
            cursor.execute("""
                INSERT INTO public.yorum (
                    blog_id,
                    kullanici_id,
                    icerik
                )
                VALUES (%s, %s, %s)

                RETURNING yorum_id;

            """, (
                blog_id,
                kullanici_id,
                icerik
            ))

            yorum_id = cursor.fetchone()[0]

        baglanti.commit()

        return jsonify({
            "mesaj": "Yorum eklendi.",
            "yorum_id": yorum_id,
            "blog_id": blog_id,
            "icerik": icerik
        }), 201

    except Exception:

        if baglanti is not None:
            baglanti.rollback()

        return jsonify({
            "mesaj": "Yorum eklenemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# Yorumu sil
@blog_bp.route(
    "/api/yorumlar/<int:yorum_id>",
    methods=["DELETE"]
)
def yorum_sil(yorum_id):

    if os.getenv("BEBU_DB_MODE", "ana") != "test":

        return jsonify({
            "mesaj": "Yorum islemleri su anda kapali."
        }), 403

    if yorum_id < 1 or yorum_id > 2147483647:

        return jsonify({
            "mesaj": "Gecersiz yorum ID."
        }), 400

    baglanti = None

    try:

        baglanti = yazma_baglantisi_kur()

        kullanici, hata = kullanici_kontrol(
            baglanti
        )

        if hata is not None:
            return hata

        hata = csrf_kontrol()

        if hata is not None:
            return hata

        kullanici_id = kullanici["kullanici_id"]

        with baglanti.cursor() as cursor:

            # Yonetici herhangi bir yorumu silebilir
            if kullanici["kullanici_turu"] == "yonetici":

                cursor.execute("""
                    DELETE FROM public.yorum
                    WHERE yorum_id = %s
                    RETURNING yorum_id;
                """, (yorum_id,))

            # Uye yalnizca kendi yorumunu silebilir
            else:

                cursor.execute("""
                    DELETE FROM public.yorum
                    WHERE yorum_id = %s
                    AND kullanici_id = %s
                    RETURNING yorum_id;
                """, (
                    yorum_id,
                    kullanici_id
                ))

            sonuc = cursor.fetchone()

            if sonuc is None:

                baglanti.rollback()

                return jsonify({
                    "mesaj": "Silinebilir yorum bulunamadi."
                }), 404

        baglanti.commit()

        return jsonify({
            "mesaj": "Yorum silindi.",
            "yorum_id": yorum_id
        }), 200

    except Exception:

        if baglanti is not None:
            baglanti.rollback()

        return jsonify({
            "mesaj": "Yorum silinemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()
