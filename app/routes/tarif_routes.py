from flask import Blueprint, jsonify, request
from psycopg2.extras import RealDictCursor

from app.db import okuma_baglantisi_kur


# Tarif API'lerini gruplandir
tarif_bp = Blueprint("tarif", __name__)


# Tum tarifleri listele
@tarif_bp.route("/api/tarifler", methods=["GET"])
def tarifleri_getir():

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            cursor.execute("""
                SELECT
                    t.tarif_id,
                    t.tarif_adi,
                    tk.kategori_adi AS kategori,
                    m.ad AS mutfak,
                    t.gorsel_url,

                    ARRAY(
                        SELECT b.ad
                        FROM public.tarif_beslenme tb
                        JOIN public.beslenme_turu b
                            ON tb.beslenme_id = b.beslenme_id
                        WHERE tb.tarif_id = t.tarif_id
                        ORDER BY b.ad
                    ) AS beslenme_turleri

                FROM public.tarif t

                JOIN public.tarif_kategorisi tk
                    ON t.kategori_id = tk.kategori_id

                LEFT JOIN public.mutfak m
                    ON t.mutfak_id = m.mutfak_id

                ORDER BY t.tarif_id;
            """)

            tarifler = cursor.fetchall()

        return jsonify({
            "toplam": len(tarifler),
            "tarifler": tarifler
        })

    except Exception:

        return jsonify({
            "durum": "basarisiz",
            "mesaj": "Tarifler getirilemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# ID degerine gore tarif detaylarini getir
@tarif_bp.route("/api/tarifler/<int:tarif_id>", methods=["GET"])
def tarif_detay_getir(tarif_id):

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            # Temel tarif bilgilerini getir
            cursor.execute("""
                SELECT
                    t.tarif_id,
                    t.tarif_adi,
                    t.yapilis,
                    t.gorsel_url,
                    tk.kategori_adi AS kategori,
                    m.ad AS mutfak
                FROM public.tarif t
                JOIN public.tarif_kategorisi tk
                    ON t.kategori_id = tk.kategori_id
                LEFT JOIN public.mutfak m
                    ON t.mutfak_id = m.mutfak_id
                WHERE t.tarif_id = %s;
            """, (tarif_id,))

            sonuc = cursor.fetchone()

            if sonuc is None:

                return jsonify({
                    "mesaj": "Tarif bulunamadi."
                }), 404

            tarif = dict(sonuc)

            # Tarife ait malzemeleri getir
            cursor.execute("""
                SELECT
                    m.malzeme_id,
                    m.ad,
                    tm.miktar,
                    tm.birim,

                    ARRAY(
                        SELECT p.ad
                        FROM public.malzeme_protein mp
                        JOIN public.protein_turu p
                            ON mp.protein_id = p.protein_id
                        WHERE mp.malzeme_id = m.malzeme_id
                        ORDER BY p.ad
                    ) AS protein_turleri

                FROM public.tarif_malzeme tm

                JOIN public.malzeme m
                    ON tm.malzeme_id = m.malzeme_id

                WHERE tm.tarif_id = %s
                ORDER BY m.malzeme_id;
            """, (tarif_id,))

            tarif["malzemeler"] = cursor.fetchall()

            # Beslenme turlerini getir
            cursor.execute("""
                SELECT b.ad
                FROM public.tarif_beslenme tb

                JOIN public.beslenme_turu b
                    ON tb.beslenme_id = b.beslenme_id

                WHERE tb.tarif_id = %s
                ORDER BY b.ad;
            """, (tarif_id,))

            tarif["beslenme_turleri"] = [
                satir["ad"]
                for satir in cursor.fetchall()
            ]

            # Kaynak bilgilerini getir
            cursor.execute("""
                SELECT
                    kaynak,
                    kaynak_id,
                    kaynak_url,
                    lisans,
                    yazar
                FROM public.tarif_kaynak
                WHERE tarif_id = %s
                ORDER BY id;
            """, (tarif_id,))

            tarif["kaynaklar"] = cursor.fetchall()

        return jsonify(tarif)

    except Exception:

        return jsonify({
            "durum": "basarisiz",
            "mesaj": "Tarif detaylari getirilemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# Kategoriye gore tarifleri getir
@tarif_bp.route(
    "/api/tarifler/kategori/<int:kategori_id>",
    methods=["GET"]
)
def kategoriye_gore_tarifleri_getir(kategori_id):

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            # PostgreSQL fonksiyonunu kullan
            cursor.execute("""
                SELECT
                    t.tarif_id,
                    t.tarif_adi,
                    t.kategori_adi AS kategori,
                    t.mutfak_adi AS mutfak,
                    t.gorsel_url,

                    ARRAY(
                        SELECT b.ad
                        FROM public.tarif_beslenme tb

                        JOIN public.beslenme_turu b
                            ON tb.beslenme_id = b.beslenme_id

                        WHERE tb.tarif_id = t.tarif_id
                        ORDER BY b.ad
                    ) AS beslenme_turleri

                FROM public.kategoriye_gore_tarifler(%s) t

                ORDER BY t.tarif_id;
            """, (kategori_id,))

            tarifler = cursor.fetchall()

        return jsonify({
            "kategori_id": kategori_id,
            "toplam": len(tarifler),
            "tarifler": tarifler
        })

    except Exception:

        return jsonify({
            "durum": "basarisiz",
            "mesaj": "Kategoriye gore tarifler getirilemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# Birden fazla filtreye gore tarifleri getir
@tarif_bp.route("/api/tarifler/filtrele", methods=["GET"])
def tarifleri_filtrele():

    baglanti = None

    # URL uzerinden gelen filtreleri al
    try:

        kategori_id = request.args.get("kategori_id")
        mutfak_id = request.args.get("mutfak_id")
        beslenme_id = request.args.get("beslenme_id")

        if kategori_id is not None:
            kategori_id = int(kategori_id)

        if mutfak_id is not None:
            mutfak_id = int(mutfak_id)

        if beslenme_id is not None:
            beslenme_id = int(beslenme_id)

        for deger in [kategori_id, mutfak_id, beslenme_id]:

            if deger is not None:

                if deger <= 0 or deger > 2147483647:
                    raise ValueError()

    except ValueError:

        return jsonify({
            "mesaj": "Gecersiz filtre degeri."
        }), 400

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            cursor.execute("""
                SELECT
                    t.tarif_id,
                    t.tarif_adi,
                    tk.kategori_adi AS kategori,
                    m.ad AS mutfak,
                    t.gorsel_url,

                    ARRAY(
                        SELECT b.ad
                        FROM public.tarif_beslenme tb

                        JOIN public.beslenme_turu b
                            ON tb.beslenme_id = b.beslenme_id

                        WHERE tb.tarif_id = t.tarif_id
                        ORDER BY b.ad
                    ) AS beslenme_turleri

                FROM public.tarif t

                JOIN public.tarif_kategorisi tk
                    ON t.kategori_id = tk.kategori_id

                LEFT JOIN public.mutfak m
                    ON t.mutfak_id = m.mutfak_id

                WHERE (
                    %s::integer IS NULL

                    OR t.tarif_id IN (
                        SELECT k.tarif_id
                        FROM public.kategoriye_gore_tarifler(%s) k
                    )
                )

                AND (
                    %s::integer IS NULL
                    OR t.mutfak_id = %s
                )

                AND (
                    %s::integer IS NULL

                    OR EXISTS (
                        SELECT 1
                        FROM public.tarif_beslenme tb

                        WHERE tb.tarif_id = t.tarif_id
                        AND tb.beslenme_id = %s
                    )
                )

                ORDER BY t.tarif_id;

            """, (
                kategori_id, kategori_id,
                mutfak_id, mutfak_id,
                beslenme_id, beslenme_id
            ))

            tarifler = cursor.fetchall()

        return jsonify({
            "filtreler": {
                "kategori_id": kategori_id,
                "mutfak_id": mutfak_id,
                "beslenme_id": beslenme_id
            },
            "toplam": len(tarifler),
            "tarifler": tarifler
        })

    except Exception:

        return jsonify({
            "durum": "basarisiz",
            "mesaj": "Tarifler filtrelenemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# Filtre seceneklerini veritabanindan getir
@tarif_bp.route(
    "/api/tarifler/filtre-secenekleri",
    methods=["GET"]
)
def filtre_seceneklerini_getir():

    baglanti = None

    # Secilen kategoriyi al
    try:

        kategori_id = request.args.get("kategori_id")

        if kategori_id is not None:

            kategori_id = int(kategori_id)

            if kategori_id <= 0 or kategori_id > 2147483647:
                raise ValueError()

    except ValueError:

        return jsonify({
            "mesaj": "Gecersiz kategori degeri."
        }), 400

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            # Kategorileri getir
            cursor.execute("""
                SELECT
                    kategori_id,
                    kategori_adi
                FROM public.tarif_kategorisi
                ORDER BY kategori_id;
            """)

            kategoriler = cursor.fetchall()

            # Secilen kategoriye uygun mutfaklari getir
            cursor.execute("""
                SELECT DISTINCT
                    m.mutfak_id,
                    m.ad

                FROM public.mutfak m

                JOIN public.tarif t
                    ON m.mutfak_id = t.mutfak_id

                WHERE (
                    %s::integer IS NULL
                    OR t.kategori_id = %s
                )

                ORDER BY m.mutfak_id;

            """, (kategori_id, kategori_id))

            mutfaklar = cursor.fetchall()

            # Beslenme turlerini getir
            cursor.execute("""
                SELECT
                    beslenme_id,
                    ad
                FROM public.beslenme_turu
                ORDER BY beslenme_id;
            """)

            beslenme_turleri = cursor.fetchall()

        return jsonify({
            "secili_kategori_id": kategori_id,
            "kategoriler": kategoriler,
            "mutfaklar": mutfaklar,
            "beslenme_turleri": beslenme_turleri
        })

    except Exception:

        return jsonify({
            "durum": "basarisiz",
            "mesaj": "Filtre secenekleri getirilemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()
