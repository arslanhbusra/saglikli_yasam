console.log("bebu. sitesi çalışıyor.");

// OTURUMA GORE NAVIGASYON MENUSUNU DUZENLE

async function navigasyonuGuncelle() {

    const navigasyon = document.querySelector(".nav-links");
    const girisButonu = document.querySelector(".login-button");

    if (navigasyon === null || girisButonu === null) {
        return;
    }

    // Tarayici gecmisinden donulurse eski oturum baglantisini kaldir.
    const eskiBaglanti = document.getElementById("oturum-baglantisi");
    if (eskiBaglanti !== null) {
        eskiBaglanti.remove();
    }

    girisButonu.href = "/giris.html";
    girisButonu.textContent = "giriş yap";
    girisButonu.onclick = null;

    try {
        const cevap = await fetch("/api/oturum");
        if (!cevap.ok) return;

        const kullanici = await cevap.json();
        if (!kullanici.giris_yapildi) return;

        const baglanti = document.createElement("a");
        baglanti.id = "oturum-baglantisi";

        if (kullanici.kullanici_turu === "yonetici") {
            baglanti.href = "/admin.html";
            baglanti.textContent = "yönetim paneli";
        } else if (kullanici.kullanici_turu === "uye") {
            baglanti.href = "/profil.html";
            baglanti.textContent = "profilim";
        } else {
            return;
        }

        navigasyon.appendChild(baglanti);
        girisButonu.textContent = "çıkış yap";
        girisButonu.href = "/giris.html";
        girisButonu.onclick = function (olay) {
            olay.preventDefault();
            cikisYap();
        };
    } catch (hata) {
        console.log("Oturum bilgisi alınamadı.");
    }
}

navigasyonuGuncelle();

window.addEventListener("pageshow", function (olay) {
    if (olay.persisted) navigasyonuGuncelle();
});

// KULLANICI CIKIS ISLEMI

async function cikisYap() {

    try {

        const oturum = await fetch("/api/oturum");

        if (oturum.status === 401) {
            window.location.href = "/giris.html";
            return;
        }

        if (!oturum.ok) {
            alert("Oturum kontrol edilemedi.");
            return;
        }

        const kullanici = await oturum.json();

        const cevap = await fetch("/api/cikis", {
            method: "POST",
            headers: {
                "X-CSRF-Token": kullanici.csrf_token
            }
        });

        const sonuc = await cevap.json();

        if (cevap.ok) {
            window.location.href = "/giris.html";
        } else {
            alert(sonuc.mesaj);
        }

    } catch (hata) {
        alert("Sunucuya bağlanılamadı.");
    }
}
