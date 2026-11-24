
from flask import Flask, render_template
from dotenv import load_dotenv

# Ortam değişkenlerini yükle
load_dotenv()

# Flask uygulamasını oluştur
app = Flask(__name__)


# Ana sayfa
@app.route("/")
def ana_sayfa():
    return render_template("index.html")


# Uygulamayı başlat
if __name__ == "__main__":
    app.run(debug=True)
