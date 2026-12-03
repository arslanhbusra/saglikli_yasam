
// ÖRNEK BLOG VERİLERİ

const blogYazilari = [
    {
        blog_id: 1,
        yazar_id: 1,
        yazar: "bebu editörleri",
        baslik: "günlük yaşamda dengeli beslenme",
        kategori: "beslenme",
        tarih: "3 aralık 2026",
        ozet: "çeşitli besinleri keşfetmenin ve dengeli beslenmenin önemi.",
        icerik: [
            "farklı besin gruplarına yer vermek, beslenmede çeşitlilik sağlar.",
            "sebzeler, meyveler, tahıllar, baklagiller ve diğer besinlerle farklı lezzetler keşfedilebilir.",
            "yemek hazırlamak ve yeni tarifler denemek, farklı mutfakları tanımak için güzel bir fırsattır."
        ],
        emoji: "🥗",
        renk: "card-green"
    },
    {
        blog_id: 2,
        yazar_id: 1,
        yazar: "bebu editörleri",
        baslik: "hareketi hayatına dahil et",
        kategori: "spor",
        tarih: "3 aralık 2026",
        ozet: "günlük yaşamda keyifli hareket alışkanlıkları.",
        icerik: [
            "hareket etmek günlük yaşamın keyifli bir parçası olabilir.",
            "yürüyüş, dans ve bisiklet gibi etkinlikler hareket etmenin farklı yollarıdır.",
            "keyif aldığın etkinlikleri keşfetmek ve dinlenmeye zaman ayırmak önemlidir."
        ],
        emoji: "🌿",
        renk: "card-blue"
    },
    {
        blog_id: 3,
        yazar_id: 1,
        yazar: "bebu editörleri",
        baslik: "uyku ve dinlenmenin önemi",
        kategori: "yasam",
        tarih: "3 aralık 2026",
        ozet: "kendine ve dinlenmeye zaman ayır.",
        icerik: [
            "uyku, günlük yaşamın önemli bir parçasıdır.",
            "dinlenmek için zaman ayırmak ve rahat bir uyku ortamı oluşturmak önemlidir.",
            "kitap okumak ve sakin etkinliklerle ilgilenmek günün sonunda keyifli seçenekler olabilir."
        ],
        emoji: "🌙",
        renk: "card-beige"
    },
    {
        blog_id: 4,
        yazar_id: 1,
        yazar: "bebu editörleri",
        baslik: "mutfakta mevsimsel lezzetler",
        kategori: "beslenme",
        tarih: "3 aralık 2026",
        ozet: "mevsimin sunduğu farklı lezzetleri keşfet.",
        icerik: [
            "her mevsim farklı sebze ve meyveleri beraberinde getirir.",
            "mevsiminde yetişen ürünlerle çeşitli yemekler hazırlamak mümkündür.",
            "yerel ürünleri ve geleneksel tarifleri keşfetmek mutfakta çeşitlilik sağlar."
        ],
        emoji: "🍋",
        renk: "card-yellow"
    }
];


// HTML ELEMANLARINI SEÇME

const blogListesi =
    document.getElementById("blog-listesi");

const blogArama =
    document.getElementById("blog-arama");

const blogSonuc =
    document.getElementById("blog-sonuc");

const kategoriButonlari =
    document.querySelectorAll(".category-button");

const blogDetay =
    document.getElementById("blog-detay");

let secilenKategori = "tumu";


// KATEGORİ ADINI DÜZENLEME

function kategoriAdi(kategori) {

    if (kategori === "yasam") {
        return "yaşam";
    }

    return kategori;
}


// BLOG KARTLARINI GÖSTERME

function bloglariGoster(liste) {

    blogListesi.innerHTML = "";

    for (let i = 0; i < liste.length; i++) {

        let blog = liste[i];

        blogListesi.innerHTML += `
            <article class="blog-card ${blog.renk}">

                <span class="blog-icon">
                    ${blog.emoji}
                </span>

                <span class="blog-category">
                    ${kategoriAdi(blog.kategori)}
                </span>

                <h3>${blog.baslik}</h3>

                <p>${blog.ozet}</p>

                <div class="blog-meta">
                    ${blog.yazar} · ${blog.tarih}
                </div>

                <a href="blog_detay.html?id=${blog.blog_id}"
                   class="blog-button">
                    devamını oku →
                </a>

            </article>
        `;
    }

    blogSonuc.textContent =
        liste.length + " yazı bulundu";

    if (liste.length === 0) {

        blogListesi.textContent =
            "aradığın yazı bulunamadı.";
    }
}


// ARAMA VE KATEGORİ FİLTRELEME

function bloglariFiltrele() {

    let arananKelime =
        blogArama.value.trim().toLocaleLowerCase("tr");

    let filtrelenenBloglar = [];

    for (let i = 0; i < blogYazilari.length; i++) {

        let blog = blogYazilari[i];

        let aramaUygun =
            blog.baslik.toLocaleLowerCase("tr")
            .includes(arananKelime) ||
            blog.ozet.toLocaleLowerCase("tr")
            .includes(arananKelime);

        let kategoriUygun =
            secilenKategori === "tumu" ||
            blog.kategori === secilenKategori;

        if (aramaUygun && kategoriUygun) {

            filtrelenenBloglar.push(blog);
        }
    }

    bloglariGoster(filtrelenenBloglar);
}


// BLOG DETAYINI GÖSTERME

function blogDetayiniGoster() {

    const parametreler = new URLSearchParams(
        window.location.search
    );

    let blogId = Number(parametreler.get("id"));

    let secilenBlog = null;

    for (let i = 0; i < blogYazilari.length; i++) {

        if (blogYazilari[i].blog_id === blogId) {

            secilenBlog = blogYazilari[i];
            break;
        }
    }

    if (secilenBlog === null) {

        blogDetay.textContent =
            "aradığın blog yazısı bulunamadı.";

        document.getElementById("yorum-alani")
            .style.display = "none";

        return;
    }

    document.title =
        secilenBlog.baslik + " | bebu.";

    let paragraflar = "";

    for (let i = 0; i < secilenBlog.icerik.length; i++) {

        paragraflar += `
            <p>${secilenBlog.icerik[i]}</p>
        `;
    }

    blogDetay.innerHTML = `
        <div class="detail-header ${secilenBlog.renk}">

            <span class="blog-icon">
                ${secilenBlog.emoji}
            </span>

            <span class="blog-category">
                ${kategoriAdi(secilenBlog.kategori)}
            </span>

            <h1>${secilenBlog.baslik}</h1>

            <div class="blog-meta">
                ${secilenBlog.yazar} · ${secilenBlog.tarih}
            </div>

        </div>

        <div class="detail-content">
            ${paragraflar}
        </div>
    `;
}


// BLOG ANA SAYFASI AÇILDIĞINDA

if (blogListesi !== null) {

    blogArama.addEventListener(
        "input", bloglariFiltrele
    );

    for (let i = 0; i < kategoriButonlari.length; i++) {

        kategoriButonlari[i].addEventListener(
            "click", function() {

                secilenKategori =
                    this.getAttribute("data-kategori");

                for (let j = 0;
                     j < kategoriButonlari.length;
                     j++) {

                    kategoriButonlari[j]
                        .classList.remove("active");
                }

                this.classList.add("active");

                bloglariFiltrele();
            }
        );
    }

    bloglariGoster(blogYazilari);
}


// BLOG DETAY SAYFASI AÇILDIĞINDA

if (blogDetay !== null) {

    blogDetayiniGoster();
}
