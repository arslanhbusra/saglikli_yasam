
from flask import Blueprint, jsonify
from psycopg2.extras import RealDictCursor

from app.db import okuma_baglantisi_kur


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
