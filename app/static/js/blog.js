// HTML elemanlari
const blogListesi = document.getElementById("blog-listesi");
const blogArama = document.getElementById("blog-arama");
const blogSonuc = document.getElementById("blog-sonuc");
const blogDetay = document.getElementById("blog-detay");
let blogYazilari = [];

// Veritabanindan gelen metinleri HTML olarak calistirma.
function blogMetni(metin) {
    return String(metin ?? "")
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#39;");
}

function blogTarihi(tarih) {
    const gun = new Date(tarih);
    if (Number.isNaN(gun.getTime())) return "";
    return gun.toLocaleDateString("tr-TR", {
        day: "numeric", month: "long", year: "numeric",
        timeZone: "Europe/Istanbul"
    });
}

// Blog kartlarini goster.
function bloglariGoster(liste) {
    blogListesi.innerHTML = "";
    const renkler = ["card-green", "card-blue", "card-beige", "card-yellow"];

    for (let i = 0; i < liste.length; i++) {
        const blog = liste[i];
        const icerik = String(blog.icerik ?? "");
        const ozet = icerik.length > 140 ? icerik.slice(0, 140) + "…" : icerik;

        blogListesi.innerHTML += `
            <article class="blog-card ${renkler[i % renkler.length]}">
                <span class="blog-icon">📖</span>
                <h3>${blogMetni(blog.baslik)}</h3>
                <p>${blogMetni(ozet)}</p>
                <div class="blog-meta">
                    ${blogMetni(blog.yazar_adi)} · ${blogMetni(blogTarihi(blog.tarih))}
                    · ${Number(blog.yorum_sayisi) || 0} yorum
                </div>
                <a href="blog_detay.html?id=${Number(blog.blog_id)}" class="blog-button">
                    devamını oku →
                </a>
            </article>`;
    }

    blogSonuc.textContent = liste.length + " yazı bulundu";
    if (liste.length === 0) {
        blogListesi.textContent = blogYazilari.length === 0
            ? "henüz blog yazısı bulunmuyor."
            : "aradığın yazı bulunamadı.";
    }
}

// Baslik ve icerik uzerinden arama.
function bloglariFiltrele() {
    const aranan = blogArama.value.trim().toLocaleLowerCase("tr");
    const liste = blogYazilari.filter(function (blog) {
        return String(blog.baslik ?? "").toLocaleLowerCase("tr").includes(aranan) ||
            String(blog.icerik ?? "").toLocaleLowerCase("tr").includes(aranan);
    });
    bloglariGoster(liste);
}

async function bloglariYukle() {
    blogListesi.textContent = "yazılar yükleniyor...";
    blogArama.disabled = true;
    try {
        const cevap = await fetch("/api/bloglar");
        if (!cevap.ok) throw new Error("Bloglar getirilemedi.");
        const sonuc = await cevap.json();
        blogYazilari = sonuc.bloglar;
        bloglariFiltrele();
        blogArama.disabled = false;
    } catch (hata) {
        blogSonuc.textContent = "";
        blogListesi.textContent = "blog yazıları yüklenemedi. sayfayı yeniden dene.";
    }
}

// Blog detayini ve mevcut yorumlari getir.
async function blogDetayiniGoster() {
    const yorumAlani = document.getElementById("yorum-alani");
    const yorumListesi = document.getElementById("yorum-listesi");
    const blogId = Number(new URLSearchParams(window.location.search).get("id"));
    yorumAlani.style.display = "none";
    blogDetay.textContent = "yazı yükleniyor...";

    if (!Number.isInteger(blogId) || blogId < 1 || blogId > 2147483647) {
        blogDetay.textContent = "aradığın blog yazısı bulunamadı.";
        return;
    }

    try {
        const cevap = await fetch("/api/bloglar/" + blogId);
        if (cevap.status === 404) {
            blogDetay.textContent = "aradığın blog yazısı bulunamadı.";
            return;
        }
        if (!cevap.ok) throw new Error("Blog getirilemedi.");
        const blog = await cevap.json();
        document.title = blog.baslik + " | bebu.";
        const paragraflar = String(blog.icerik ?? "").split(/\r?\n/)
            .filter(function (satir) { return satir.trim() !== ""; })
            .map(function (satir) { return "<p>" + blogMetni(satir) + "</p>"; })
            .join("");

        blogDetay.innerHTML = `
            <div class="detail-header card-green">
                <span class="blog-icon">📖</span>
                <h1>${blogMetni(blog.baslik)}</h1>
                <div class="blog-meta">
                    ${blogMetni(blog.yazar_adi)} · ${blogMetni(blogTarihi(blog.tarih))}
                </div>
            </div>
            <div class="detail-content">${paragraflar}</div>`;

        yorumListesi.innerHTML = "";
        for (const yorum of blog.yorumlar) {
            const kart = document.createElement("article");
            kart.className = "detail-content";
            const ad = document.createElement("strong");
            ad.textContent = yorum.kullanici_adi;
            const metin = document.createElement("p");
            metin.textContent = yorum.icerik;
            kart.appendChild(ad);
            kart.appendChild(metin);
            yorumListesi.appendChild(kart);
        }
        if (blog.yorumlar.length === 0) {
            yorumListesi.textContent = "henüz yorum yapılmamış.";
        }
        yorumAlani.style.display = "";
    } catch (hata) {
        blogDetay.textContent = "blog yazısı yüklenemedi. sayfayı yeniden dene.";
    }
}

if (blogListesi !== null) {
    blogArama.addEventListener("input", bloglariFiltrele);
    bloglariYukle();
}
if (blogDetay !== null) blogDetayiniGoster();
