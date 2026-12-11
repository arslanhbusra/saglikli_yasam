
from flask import Flask, render_template, jsonify, abort
from app.db import okuma_baglantisi_kur
from app.routes.tarif_routes import tarif_bp
from app.routes.spor_routes import spor_bp
from app.routes.menu_routes import menu_bp
from app.routes.blog_routes import blog_bp

app = Flask(__name__)
app.json.ensure_ascii = False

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
