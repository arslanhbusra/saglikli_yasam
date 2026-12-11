console.log("bebu. sitesi çalışıyor.");

// PROFİL BAĞLANTISINI OLUŞTURMA

const navigasyon = document.querySelector(".nav-links");

if (navigasyon !== null) {

    const profilBaglantisi =
        document.createElement("a");

    profilBaglantisi.href = "profil.html";

    profilBaglantisi.textContent = "profilim";

    navigasyon.appendChild(profilBaglantisi);
}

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
