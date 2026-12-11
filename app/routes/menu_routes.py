
from flask import Blueprint, jsonify, request
from psycopg2.extras import RealDictCursor
from datetime import date, datetime
from zoneinfo import ZoneInfo

from app.db import okuma_baglantisi_kur


# Menu API'lerini gruplandir
menu_bp = Blueprint("menu", __name__)


# Secilen tarihe ait gunluk menuyu getir
@menu_bp.route("/api/gunun-menusu", methods=["GET"])
def gunun_menusunu_getir():

    baglanti = None

    # Tarih bilgisini al
    try:

        tarih = request.args.get("tarih")

        if tarih is None:

            secilen_tarih = datetime.now(
                ZoneInfo("Europe/Istanbul")
            ).date()

        else:

            secilen_tarih = date.fromisoformat(tarih)

    except ValueError:

        return jsonify({
            "mesaj": "Gecersiz tarih degeri."
        }), 400

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            # Secilen tarihte menu var mi?
            cursor.execute("""
                SELECT EXISTS (
                    SELECT 1
                    FROM public.gunluk_menu
                    WHERE tarih = %s
                ) AS menu_var;
            """, (secilen_tarih,))

            menu_var = cursor.fetchone()["menu_var"]

            # PostgreSQL fonksiyonunu kullan
            cursor.execute("""
                SELECT
                    o.ogun_id,
                    o.ad AS ogun_adi,
                    m.tarif_id,
                    m.tarif_adi,
                    m.gorsel_url

                FROM public.ogun o

                LEFT JOIN public.gunun_menusu(%s) m
                    ON o.ogun_id = m.ogun_id

                ORDER BY o.ogun_id, m.tarif_id;

            """, (secilen_tarih,))

            kayitlar = cursor.fetchall()

        # Tarifleri ogunlerine gore gruplandir
        ogunler = {}

        for kayit in kayitlar:

            ogun_id = kayit["ogun_id"]

            if ogun_id not in ogunler:

                ogunler[ogun_id] = {
                    "ogun_id": ogun_id,
                    "ogun_adi": kayit["ogun_adi"],
                    "tarifler": []
                }

            if kayit["tarif_id"] is not None:

                ogunler[ogun_id]["tarifler"].append({
                    "tarif_id": kayit["tarif_id"],
                    "tarif_adi": kayit["tarif_adi"],
                    "gorsel_url": kayit["gorsel_url"]
                })

        return jsonify({
            "tarih": secilen_tarih.isoformat(),
            "menu_var": menu_var,
            "ogunler": list(ogunler.values())
        })

    except Exception:

        return jsonify({
            "durum": "basarisiz",
            "mesaj": "Gunun menusu getirilemedi."
        }), 500

    finally:

        if baglanti is not None:
            baglanti.close()
