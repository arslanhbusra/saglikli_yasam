const favoriListesi = document.getElementById("favori-listesi");
const favoriSayisi = document.getElementById("favori-sayisi");
const bosFavoriler = document.getElementById("bos-favoriler");
const favoriMesaj = document.getElementById("favori-mesaj");
const profilMesaj = document.getElementById("profil-mesaj");

const profilTasarimlari = {
    "kahvaltı": ["🥞", "card-beige"],
    "çorba": ["🥣", "card-yellow"],
    "salata": ["🥗", "card-green"],
    "ana yemek": ["🍽️", "card-blue"]
};

function profilElemani(tur, sinif, metin) {
    const eleman = document.createElement(tur);
    eleman.className = sinif;
    eleman.textContent = metin;
    return eleman;
}

// SQL fonksiyonunun döndürdüğü gerçek tarifleri mevcut kartlarla göster.
function favorileriGoster() {
    favoriListesi.textContent = "";
    bosFavoriler.classList.add("hidden");
    favoriSayisi.textContent = "—";
    favoriMesaj.textContent = "";
    if (favoriDurumu !== "hazir") {
        favoriMesaj.textContent = "Favoriler görüntülenemedi.";
        return;
    }
    for (const tarif of favoriKayitlari) {
        const tasarim = profilTasarimlari[tarif.kategori] || ["🍽️", "card-eucalyptus"];
        const kart = profilElemani("article", "favorite-card " + tasarim[1], "");
        const ust = profilElemani("div", "card-top", "");
        ust.appendChild(profilElemani("span", "favorite-icon", tasarim[0]));
        const kaldirKalp = profilElemani("button", "favorite-button selected", "♥");
        kaldirKalp.type = "button";
        kaldirKalp.dataset.tarifId = String(tarif.tarif_id);
        kaldirKalp.setAttribute("aria-label", "Favorilerden kaldır");
        kaldirKalp.setAttribute("aria-pressed", "true");
        kaldirKalp.addEventListener("click", () => favoridenKaldir(tarif.tarif_id));
        ust.appendChild(kaldirKalp);
        kart.appendChild(ust);
        kart.appendChild(profilElemani("p", "favorite-info", tarif.kategori + " · " + (tarif.mutfak || "mutfak belirtilmemiş")));
        kart.appendChild(profilElemani("h3", "", tarif.tarif_adi));
        const detay = profilElemani("a", "favorite-detail-button", "tarifi incele →");
        detay.href = "tarif_detay.html?id=" + tarif.tarif_id;
        kart.appendChild(detay);
        const kaldir = profilElemani("button", "remove-favorite", "favorilerden kaldır");
        kaldir.type = "button";
        kaldir.addEventListener("click", () => favoridenKaldir(tarif.tarif_id));
        kart.appendChild(kaldir);
        favoriListesi.appendChild(kart);
    }
    favoriSayisi.textContent = favoriKayitlari.length;
    if (favoriKayitlari.length === 0) bosFavoriler.classList.remove("hidden");
}

async function favoridenKaldir(tarifId) {
    if (favoriIslemi || !favoriMi(tarifId)) return;
    await favoriDegistir(tarifId);
    favorileriGoster();
}

async function profiliYukle() {
    favoriListesi.textContent = "";
    bosFavoriler.classList.add("hidden");
    favoriSayisi.textContent = "—";
    document.getElementById("hesap-durumu").textContent = "yükleniyor";
    document.getElementById("profil-ad").textContent = "";
    document.getElementById("profil-email").textContent = "";
    document.getElementById("profil-tarih").textContent = "";
    profilMesaj.textContent = "";
    favoriMesaj.textContent = "";
    try {
        const cevap = await fetch("/api/profil");
        if (cevap.status === 401) {
            window.location.href = "/giris.html";
            return;
        }
        if (!cevap.ok) throw new Error("Profil bilgileri alınamadı.");
        const profil = await cevap.json();
        document.getElementById("profil-ad").textContent = profil.ad + " " + profil.soyad;
        document.getElementById("profil-email").textContent = profil.email;
        document.getElementById("hesap-durumu").textContent = profil.kullanici_turu === "uye" ? "üye" : "yönetici";
        if (profil.kullanici_turu !== "uye") {
            favoriMesaj.textContent = "Favoriler üye hesaplarına özeldir.";
            return;
        }
        if (profil.kayit_tarihi) {
            document.getElementById("profil-tarih").textContent = "Kayıt tarihi: " + profil.kayit_tarihi.slice(0, 10);
        }
        await favorileriYukle();
        favorileriGoster();
    } catch (hata) {
        document.getElementById("hesap-durumu").textContent = "—";
        profilMesaj.textContent = "Profil şu anda görüntülenemiyor.";
    }
}

profiliYukle();
window.addEventListener("pageshow", function (event) {
    if (event.persisted) profiliYukle();
});
