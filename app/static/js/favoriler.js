// Favoriler tarayıcıda değil, giriş yapan üyenin veritabanı kaydında tutulur.
let favoriKayitlari = [];
let favoriDurumu = "yukleniyor";
let favoriIslemi = false;
let favoriUyeId = null;

function favoriMi(tarifId) {
    return favoriKayitlari.some(tarif => tarif.tarif_id === tarifId);
}

// Bu fonksiyon dördüncü SQL fonksiyonunu çağıran API'yi kullanır.
async function favorileriYukle() {
    favoriKayitlari = [];
    favoriUyeId = null;
    favoriDurumu = "yukleniyor";
    favoriButonlariniGuncelle();
    try {
        const oturum = await fetch("/api/oturum");
        if (oturum.status === 401) {
            favoriDurumu = "misafir";
            return;
        }
        if (oturum.status === 403) {
            favoriDurumu = "kapali";
            return;
        }
        if (!oturum.ok) throw new Error("Oturum kontrol edilemedi.");
        const kullanici = await oturum.json();
        if (kullanici.kullanici_turu !== "uye") {
            favoriDurumu = "kapali";
            return;
        }
        const cevap = await fetch("/api/favoriler");
        if (!cevap.ok) throw new Error("Favoriler alınamadı.");
        const sonuc = await cevap.json();
        favoriKayitlari = sonuc.favoriler;
        favoriUyeId = kullanici.kullanici_id;
        favoriDurumu = "hazir";
    } catch (hata) {
        favoriDurumu = "hata";
    } finally {
        favoriButonlariniGuncelle();
    }
}

function favoriButonunuGuncelle(buton) {
    const id = Number(buton.dataset.tarifId);
    const secili = favoriMi(id);
    buton.textContent = secili ? "♥" : "♡";
    buton.classList.toggle("selected", secili);
    buton.setAttribute("aria-pressed", String(secili));
    buton.disabled = favoriIslemi || !["hazir", "misafir"].includes(favoriDurumu);
    if (favoriDurumu === "misafir") {
        buton.title = "Favorilere eklemek için giriş yap.";
    } else if (favoriDurumu === "kapali") {
        buton.title = "Favoriler yalnızca test ortamındaki üye hesaplarına açıktır.";
    } else if (favoriDurumu === "hata") {
        buton.title = "Favoriler yüklenemedi. Sayfayı yenile.";
    } else {
        buton.title = secili ? "Favorilerden kaldır" : "Favorilere ekle";
    }
    buton.setAttribute("aria-label", buton.title);
}

function favoriButonlariniGuncelle() {
    for (const buton of document.querySelectorAll(".favorite-button[data-tarif-id]")) {
        favoriButonunuGuncelle(buton);
    }
}

// Yalnızca gerçek tarif ID'si kullanan sayfalarda bu buton oluşturulur.
function gercekFavoriButonu(tarifId) {
    const buton = document.createElement("button");
    buton.type = "button";
    buton.className = "favorite-button";
    buton.dataset.tarifId = String(tarifId);
    buton.addEventListener("click", async function () {
        await favoriDegistir(tarifId);
    });
    favoriButonunuGuncelle(buton);
    return buton;
}

// Eski örnek kartlar gerçek tarif ID'si kullanana kadar pasif kalır.
function favoriButonuOlustur() {
    return '<button type="button" class="favorite-button" disabled title="Bu kart henüz gerçek tarif kaydına bağlı değil.">♡</button>';
}

function favorileriGetir() {
    return favoriKayitlari.map(tarif => tarif.tarif_id);
}

async function favoriDegistir(tarifId) {
    if (favoriIslemi) return false;
    if (favoriDurumu === "misafir") {
        window.location.href = "/giris.html";
        return false;
    }
    if (favoriDurumu !== "hazir") return false;
    if (!Number.isInteger(tarifId) || tarifId <= 0) return false;
    favoriIslemi = true;
    favoriButonlariniGuncelle();
    try {
        const oturum = await fetch("/api/oturum");
        if (oturum.status === 401) {
            window.location.href = "/giris.html";
            return false;
        }
        if (!oturum.ok) throw new Error("Oturum kontrol edilemedi.");
        const kullanici = await oturum.json();
        if (kullanici.kullanici_turu !== "uye" || kullanici.kullanici_id !== favoriUyeId) {
            await favorileriYukle();
            alert("Oturum değişti. Lütfen tekrar deneyin.");
            return false;
        }
        const cevap = await fetch("/api/favoriler/" + tarifId, {
            method: favoriMi(tarifId) ? "DELETE" : "POST",
            headers: {"X-CSRF-Token": kullanici.csrf_token}
        });
        const sonuc = await cevap.json();
        if (!cevap.ok) {
            alert(sonuc.mesaj || "Favori işlemi başarısız.");
        }
        await favorileriYukle();
        if (favoriDurumu !== "hazir") {
            alert("Favoriler yeniden yüklenemedi. Sayfayı yenileyin.");
        }
        return cevap.ok;
    } catch (hata) {
        alert("Favori işlemi tamamlanamadı. Sayfayı yenileyin.");
        return false;
    } finally {
        favoriIslemi = false;
        favoriButonlariniGuncelle();
    }
}
