
from flask import Blueprint, jsonify
from psycopg2.extras import RealDictCursor

from app.db import okuma_baglantisi_kur


# Spor API'lerini gruplandir
spor_bp = Blueprint("spor", __name__)


# Tum egzersizleri listele
@spor_bp.route("/api/egzersizler", methods=["GET"])
def egzersizleri_getir():

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            cursor.execute("""
                SELECT
                    e.egzersiz_id,
                    e.ad AS egzersiz_adi,
                    e.aciklama,
                    s.spor_id,
                    s.ad AS spor_turu,

                    ARRAY(
                        SELECT k.ad
                        FROM public.egzersiz_kas ek

                        JOIN public.kas_grubu k
                            ON ek.kas_id = k.kas_id

                        WHERE ek.egzersiz_id = e.egzersiz_id
                        ORDER BY k.ad
                    ) AS kas_gruplari,

                    ARRAY(
                        SELECT ekip.ad
                        FROM public.egzersiz_ekipman ee

                        JOIN public.ekipman ekip
                            ON ee.ekipman_id = ekip.ekipman_id

                        WHERE ee.egzersiz_id = e.egzersiz_id
                        ORDER BY ekip.ad
                    ) AS ekipmanlar

                FROM public.egzersiz e

                JOIN public.spor_turu s
                    ON e.spor_id = s.spor_id

                ORDER BY e.egzersiz_id;
            """)

            egzersizler = cursor.fetchall()

        return jsonify({
            "toplam": len(egzersizler),
            "egzersizler": egzersizler
        })

    except Exception:

        return jsonify({
            "durum": "basarisiz",
            "mesaj": "Egzersizler getirilemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# Spor turlerini ve ust kategorilerini getir
@spor_bp.route("/api/spor-turleri", methods=["GET"])
def spor_turlerini_getir():

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            cursor.execute("""
                SELECT
                    s.spor_id,
                    s.ad,
                    s.ust_spor_id,
                    ust.ad AS ust_spor_adi

                FROM public.spor_turu s

                LEFT JOIN public.spor_turu ust
                    ON s.ust_spor_id = ust.spor_id

                ORDER BY s.spor_id;
            """)

            spor_turleri = cursor.fetchall()

        return jsonify({
            "toplam": len(spor_turleri),
            "spor_turleri": spor_turleri
        })

    except Exception:

        return jsonify({
            "durum": "basarisiz",
            "mesaj": "Spor turleri getirilemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# Spor turune ve alt kategorilerine gore egzersizleri getir
@spor_bp.route(
    "/api/egzersizler/spor/<int:spor_id>",
    methods=["GET"]
)
def spora_gore_egzersizleri_getir(spor_id):

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            cursor.execute("""
                WITH RECURSIVE spor_kategorileri AS (

                    SELECT spor_id
                    FROM public.spor_turu
                    WHERE spor_id = %s

                    UNION

                    SELECT s.spor_id
                    FROM public.spor_turu s

                    JOIN spor_kategorileri sk
                        ON s.ust_spor_id = sk.spor_id
                )

                SELECT
                    e.egzersiz_id,
                    e.ad AS egzersiz_adi,
                    e.aciklama,
                    s.spor_id,
                    s.ad AS spor_turu,

                    ARRAY(
                        SELECT k.ad
                        FROM public.egzersiz_kas ek

                        JOIN public.kas_grubu k
                            ON ek.kas_id = k.kas_id

                        WHERE ek.egzersiz_id = e.egzersiz_id
                        ORDER BY k.ad
                    ) AS kas_gruplari,

                    ARRAY(
                        SELECT ekip.ad
                        FROM public.egzersiz_ekipman ee

                        JOIN public.ekipman ekip
                            ON ee.ekipman_id = ekip.ekipman_id

                        WHERE ee.egzersiz_id = e.egzersiz_id
                        ORDER BY ekip.ad
                    ) AS ekipmanlar

                FROM public.egzersiz e

                JOIN public.spor_turu s
                    ON e.spor_id = s.spor_id

                WHERE e.egzersiz_id IN (

                    SELECT f.egzersiz_id
                    FROM spor_kategorileri sk

                    CROSS JOIN LATERAL
                        public.spora_gore_egzersizler(
                            sk.spor_id
                        ) f
                )

                ORDER BY e.egzersiz_id;

            """, (spor_id,))

            egzersizler = cursor.fetchall()

        return jsonify({
            "spor_id": spor_id,
            "toplam": len(egzersizler),
            "egzersizler": egzersizler
        })

    except Exception:

        return jsonify({
            "durum": "basarisiz",
            "mesaj": "Egzersizler filtrelenemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()

# ID degerine gore egzersiz detaylarini getir
@spor_bp.route(
    "/api/egzersizler/<int:egzersiz_id>",
    methods=["GET"]
)
def egzersiz_detay_getir(egzersiz_id):

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            # Temel egzersiz bilgilerini getir
            cursor.execute("""
                SELECT
                    e.egzersiz_id,
                    e.ad AS egzersiz_adi,
                    e.aciklama,
                    s.spor_id,
                    s.ad AS spor_turu,
                    ust.ad AS ust_spor_turu

                FROM public.egzersiz e

                JOIN public.spor_turu s
                    ON e.spor_id = s.spor_id

                LEFT JOIN public.spor_turu ust
                    ON s.ust_spor_id = ust.spor_id

                WHERE e.egzersiz_id = %s;

            """, (egzersiz_id,))

            sonuc = cursor.fetchone()

            if sonuc is None:

                return jsonify({
                    "mesaj": "Egzersiz bulunamadi."
                }), 404

            egzersiz = dict(sonuc)

            # Kas gruplarini getir
            cursor.execute("""
                SELECT
                    k.kas_id,
                    k.ad

                FROM public.egzersiz_kas ek

                JOIN public.kas_grubu k
                    ON ek.kas_id = k.kas_id

                WHERE ek.egzersiz_id = %s
                ORDER BY k.ad;

            """, (egzersiz_id,))

            egzersiz["kas_gruplari"] = cursor.fetchall()

            # Ekipman bilgilerini getir
            cursor.execute("""
                SELECT
                    ekip.ekipman_id,
                    ekip.ad

                FROM public.egzersiz_ekipman ee

                JOIN public.ekipman ekip
                    ON ee.ekipman_id = ekip.ekipman_id

                WHERE ee.egzersiz_id = %s
                ORDER BY ekip.ad;

            """, (egzersiz_id,))

            egzersiz["ekipmanlar"] = cursor.fetchall()

            # Kaynak bilgilerini getir
            cursor.execute("""
                SELECT
                    kaynak,
                    kaynak_id,
                    kaynak_url,
                    lisans,
                    yazar,
                    yazar_gecmisi,
                    ekipman_durumu

                FROM public.egzersiz_kaynak

                WHERE egzersiz_id = %s
                ORDER BY id;

            """, (egzersiz_id,))

            egzersiz["kaynaklar"] = cursor.fetchall()

        return jsonify(egzersiz)

    except Exception:

        return jsonify({
            "durum": "basarisiz",
            "mesaj": "Egzersiz detaylari getirilemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()
