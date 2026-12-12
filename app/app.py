
import os
from flask import request
from flask import Flask, render_template, jsonify, abort
from app.db import okuma_baglantisi_kur
from app.routes.tarif_routes import tarif_bp
from app.routes.spor_routes import spor_bp
from app.routes.menu_routes import menu_bp
from app.routes.blog_routes import blog_bp
from app.routes.kullanici_routes import kullanici_bp
from app.routes.admin_routes import admin_bp

app = Flask(__name__)
app.json.ensure_ascii = False

# Oturum ayarlari
app.config["SECRET_KEY"] = os.getenv("BEBU_SECRET_KEY")

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

yayin_adresi = os.getenv("BEBU_YAYIN_ADRESI", "")

app.config["SESSION_COOKIE_SECURE"] = yayin_adresi.startswith("https://")

app.config["SESSION_COOKIE_NAME"] = (
    "bebu_test_session"
    if os.getenv("BEBU_DB_MODE") == "test"
    else "bebu_session"
)


# Baska sitelerden gelen veri degistirme isteklerini engelle
@app.before_request
def istek_guvenligi():

    if request.path.startswith("/api/"):

        if request.method in ("POST", "PUT", "PATCH", "DELETE"):

            origin = request.headers.get("Origin")

            izinli_adresler = [
                "http://127.0.0.1:5000",
                "http://localhost:5000"
            ]

            if yayin_adresi:
                izinli_adresler.append(yayin_adresi)

            if origin is not None and origin not in izinli_adresler:

                return jsonify({
                    "mesaj": "Istek kaynagina izin verilmiyor."
                }), 403

            if request.headers.get("Sec-Fetch-Site") == "cross-site":

                return jsonify({
                    "mesaj": "Siteler arasi istege izin verilmiyor."
                }), 403


# API yanitlarinin onbellekte saklanmasini engelle
@app.after_request
def api_onbellek_kontrolu(cevap):

    if request.path.startswith("/api/"):

        cevap.headers["Cache-Control"] = "no-store"

    return cevap


app.config["MAX_CONTENT_LENGTH"] = 64 * 1024


@app.after_request
def karakter_kodlamasi(response):

    if response.mimetype == "application/json":
        response.headers["Content-Type"] = (
            "application/json; charset=utf-8"
        )

    return response


app.register_blueprint(tarif_bp)
app.register_blueprint(spor_bp)
app.register_blueprint(menu_bp)
app.register_blueprint(blog_bp)
app.register_blueprint(kullanici_bp)
app.register_blueprint(admin_bp)


# Ana sayfa
@app.route("/")
def ana_sayfa():

    return render_template("index.html")


# Uygulamada bulunan HTML sayfalari
sayfalar = [
    "index",
    "tarifler",
    "tarif_detay",
    "beslenme",
    "spor",
    "menu",
    "blog",
    "blog_detay",
    "giris",
    "profil",
    "admin"
]


# HTML sayfalarina yonlendirme
@app.route("/<sayfa>.html")
def sayfa_goster(sayfa):

    if sayfa not in sayfalar:
        abort(404)

    return render_template(sayfa + ".html")


# Uygulama durumunu kontrol et
@app.route("/api/durum")
def durum():

    return jsonify({
        "uygulama": "BeBu",
        "durum": "aktif"
    })


# Veritabani baglantisini kontrol et
@app.route("/api/veritabani-durum")
def veritabani_durum():

    baglanti = None

    try:

        baglanti = okuma_baglantisi_kur()

        with baglanti.cursor() as cursor:

            cursor.execute("""
                SELECT current_database();
            """)

            veritabani = cursor.fetchone()[0]

            cursor.execute("""
                SELECT COUNT(*) FROM public.tarif;
            """)

            tarif_sayisi = cursor.fetchone()[0]

            cursor.execute("""
                SELECT COUNT(*) FROM public.egzersiz;
            """)

            egzersiz_sayisi = cursor.fetchone()[0]

        return jsonify({
            "durum": "basarili",
            "veritabani": veritabani,
            "tarif_sayisi": tarif_sayisi,
            "egzersiz_sayisi": egzersiz_sayisi
        })

    except Exception:

        return jsonify({
            "durum": "basarisiz",
            "mesaj": "Veritabani baglantisi kurulamadi."
        }), 503

    finally:

        if baglanti is not None:
            baglanti.close()


# Uygulamayi baslat
if __name__ == "__main__":

    app.run(host="127.0.0.1", port=5000)
