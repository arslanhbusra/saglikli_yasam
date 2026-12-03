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
