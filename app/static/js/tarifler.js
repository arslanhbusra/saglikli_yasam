// HTML ELEMANLARINI SEÇME
const tarifListesi = document.getElementById("tarif-listesi");
const arama = document.getElementById("arama");
const kategori = document.getElementById("kategori");
const mutfak = document.getElementById("mutfak");
const beslenme = document.getElementById("beslenme");
const sonucSayisi = document.getElementById("sonuc-sayisi");
const temizle = document.getElementById("temizle");

let tarifler = [];
let yukleniyor = false;
let yuklemeHatasi = false;

// Mevcut kart tasarımına uygun renk ve simgeler
const kategoriTasarimlari = {
    "kahvaltı": ["🥞", "card-beige"],
    "çorba": ["🥣", "card-yellow"],
    "salata": ["🥗", "card-green"],
    "ana yemek": ["🍽️", "card-blue"]
};

function elemanOlustur(tur, sinif, metin) {
    const eleman = document.createElement(tur);
    eleman.className = sinif;
    eleman.textContent = metin;
    return eleman;
}

function beslenmeEtiketleri(tarif) {
    const etiketler = [...tarif.beslenme_turleri];
    if (etiketler.includes("vegan") && !etiketler.includes("vejetaryen")) {
        etiketler.push("vejetaryen");
    }
    return etiketler;
}

// TARİFLERİ EKRANDA GÖSTERME
function tarifleriGoster(liste) {
    tarifListesi.textContent = "";

    for (const tarif of liste) {
        const tasarim = kategoriTasarimlari[tarif.kategori] || ["🍽️", "card-eucalyptus"];
        const kart = elemanOlustur("div", "recipe-card " + tasarim[1], "");
        const ust = elemanOlustur("div", "card-top", "");
        ust.appendChild(elemanOlustur("span", "recipe-icon", tasarim[0]));

        ust.appendChild(gercekFavoriButonu(tarif.tarif_id));
        kart.appendChild(ust);

        kart.appendChild(elemanOlustur("p", "recipe-info",
            tarif.kategori + " · " + (tarif.mutfak || "mutfak belirtilmemiş")));
        kart.appendChild(elemanOlustur("h3", "", tarif.tarif_adi));

        for (const etiket of beslenmeEtiketleri(tarif)) {
            kart.appendChild(elemanOlustur("span", "recipe-type", etiket));
        }

        const alt = document.createElement("div");
        const baglanti = elemanOlustur("a", "recipe-button", "tarifi incele →");
        baglanti.href = "tarif_detay.html?id=" + tarif.tarif_id;
        alt.appendChild(baglanti);
        kart.appendChild(alt);
        tarifListesi.appendChild(kart);
    }

    sonucSayisi.textContent = liste.length + " tarif bulundu";
    if (liste.length === 0) {
        tarifListesi.textContent = "aradığın kriterlere uygun tarif bulunamadı.";
    }
}

function secenekEkle(secim, deger, ad) {
    const secenek = document.createElement("option");
    secenek.value = deger;
    secenek.textContent = ad;
    secim.appendChild(secenek);
}

// Kategori ve beslenme seçenekleri veritabanından gelir.
async function filtreSecenekleriniYukle() {
    const cevap = await fetch("/api/tarifler/filtre-secenekleri");
    if (!cevap.ok) throw new Error("Filtre seçenekleri alınamadı.");
    const sonuc = await cevap.json();

    kategori.textContent = "";
    secenekEkle(kategori, "tumu", "tümü");
    for (const kayit of sonuc.kategoriler) {
        secenekEkle(kategori, kayit.kategori_id, kayit.kategori_adi);
    }

    beslenme.textContent = "";
    secenekEkle(beslenme, "tumu", "tümü");
    for (const kayit of sonuc.beslenme_turleri) {
        secenekEkle(beslenme, kayit.ad, kayit.ad);
    }
}

// Seçilen kategorinin gerçek tariflerinden mutfak seçeneklerini oluştur.
function mutfaklariGuncelle() {
    mutfak.textContent = "";
    secenekEkle(mutfak, "tumu", "tümü");
    const mevcutMutfaklar = [];
    for (const tarif of tarifler) {
        if (tarif.mutfak && !mevcutMutfaklar.includes(tarif.mutfak)) {
            mevcutMutfaklar.push(tarif.mutfak);
            secenekEkle(mutfak, tarif.mutfak, tarif.mutfak);
        }
    }
    mutfak.value = "tumu";
}

// Kategori seçilirse Flask, kategoriye_gore_tarifler SQL fonksiyonunu çağırır.
async function tarifleriYukle() {
    yukleniyor = true;
    yuklemeHatasi = false;
    kategori.disabled = true;
    temizle.disabled = true;
    mutfak.disabled = true;
    tarifListesi.textContent = "tarifler yükleniyor...";
    sonucSayisi.textContent = "";

    let adres = "/api/tarifler";
    if (kategori.value !== "tumu") {
        adres += "/kategori/" + kategori.value;
    }

    try {
        const cevap = await fetch(adres);
        if (!cevap.ok) throw new Error("Tarifler alınamadı.");
        const sonuc = await cevap.json();
        tarifler = sonuc.tarifler;
        mutfaklariGuncelle();
    } catch (hata) {
        tarifler = [];
        mutfaklariGuncelle();
        yuklemeHatasi = true;
        tarifListesi.textContent = "tarifler yüklenemedi. tekrar deneyiniz.";
    } finally {
        yukleniyor = false;
        kategori.disabled = false;
        temizle.disabled = false;
        mutfak.disabled = false;
    }
    tarifleriFiltrele();
}

// Arama, mutfak ve beslenme filtreleri gelen gerçek kayıtlar üzerinde çalışır.
function tarifleriFiltrele() {
    if (yukleniyor || yuklemeHatasi) return;
    const kelime = arama.value.trim().toLocaleLowerCase("tr");
    const filtrelenen = [];
    for (const tarif of tarifler) {
        const aramaUygun = tarif.tarif_adi.toLocaleLowerCase("tr").includes(kelime);
        const mutfakUygun = mutfak.value === "tumu" || tarif.mutfak === mutfak.value;
        const beslenmeUygun = beslenme.value === "tumu" || beslenmeEtiketleri(tarif).includes(beslenme.value);
        if (aramaUygun && mutfakUygun && beslenmeUygun) {
            filtrelenen.push(tarif);
        }
    }
    tarifleriGoster(filtrelenen);
}

function filtreleriTemizle() {
    arama.value = "";
    kategori.value = "tumu";
    beslenme.value = "tumu";
    tarifleriYukle();
}

// SAYFA İLK AÇILDIĞINDA
async function sayfayiBaslat() {
    kategori.disabled = true;
    mutfak.disabled = true;
    beslenme.disabled = true;
    temizle.disabled = true;
    yukleniyor = true;
    try {
        await filtreSecenekleriniYukle();
        const parametreler = new URLSearchParams(window.location.search);
        const gelenBeslenme = parametreler.get("beslenme");
        if (gelenBeslenme && Array.from(beslenme.options).some(s => s.value === gelenBeslenme)) {
            beslenme.value = gelenBeslenme;
        }
        arama.value = parametreler.get("arama") || "";
        beslenme.disabled = false;
        await tarifleriYukle();
    } catch (hata) {
        yukleniyor = false;
        yuklemeHatasi = true;
        tarifListesi.textContent = "filtre seçenekleri yüklenemedi. sayfayı yenileyiniz.";
    }
}

arama.addEventListener("input", tarifleriFiltrele);
kategori.addEventListener("change", tarifleriYukle);
mutfak.addEventListener("change", tarifleriFiltrele);
beslenme.addEventListener("change", tarifleriFiltrele);
temizle.addEventListener("click", filtreleriTemizle);
sayfayiBaslat();

// Sayfa açıldığında ve tarayıcı geçmişinden dönüldüğünde favorileri yenile.
favorileriYukle();
window.addEventListener("pageshow", function (event) {
    if (event.persisted) favorileriYukle();
});
