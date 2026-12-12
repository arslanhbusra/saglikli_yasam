// HTML ELEMANLARINI SEÇME
const tarifBaslik = document.getElementById("tarif-baslik");
const tarifIcerik = document.getElementById("tarif-icerik");
const malzemeListesi = document.getElementById("malzeme-listesi");
const hazirlanisListesi = document.getElementById("hazirlanis-listesi");
const parametreler = new URLSearchParams(window.location.search);
const tarifId = Number(parametreler.get("id"));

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

// TARİF DETAYLARINI GÖSTERME
function tarifDetayiniGoster(tarif) {
    document.title = tarif.tarif_adi + " | bebu.";
    const tasarim = kategoriTasarimlari[tarif.kategori] || ["🍽️", "card-eucalyptus"];
    const baslik = elemanOlustur("div", "recipe-detail-header " + tasarim[1], "");
    const ust = elemanOlustur("div", "card-top", "");
    ust.appendChild(elemanOlustur("span", "detail-icon", tasarim[0]));

    ust.appendChild(gercekFavoriButonu(tarif.tarif_id));
    baslik.appendChild(ust);

    baslik.appendChild(elemanOlustur("p", "detail-category",
        tarif.kategori + " · " + (tarif.mutfak || "mutfak belirtilmemiş")));
    baslik.appendChild(elemanOlustur("h1", "", tarif.tarif_adi));
    const etiketler = [...tarif.beslenme_turleri];
    if (etiketler.includes("vegan") && !etiketler.includes("vejetaryen")) {
        etiketler.push("vejetaryen");
    }
    for (const etiket of etiketler) {
        baslik.appendChild(elemanOlustur("span", "detail-tag", etiket));
    }
    tarifBaslik.textContent = "";
    tarifBaslik.appendChild(baslik);

    // Malzemeleri veritabanından gelen bilgilerle göster.
    malzemeListesi.textContent = "";
    for (const malzeme of tarif.malzemeler) {
        const metin = [malzeme.miktar, malzeme.birim, malzeme.ad]
            .filter(deger => deger !== null && deger !== undefined && deger !== "")
            .join(" ");
        malzemeListesi.appendChild(elemanOlustur("li", "", metin));
    }
    if (tarif.malzemeler.length === 0) {
        malzemeListesi.appendChild(elemanOlustur("li", "", "malzeme kaydı bulunmuyor."));
    }

    // Yapılış metnini değiştirmeden göster.
    hazirlanisListesi.textContent = "";
    const adimlar = (tarif.yapilis || "hazırlanış bilgisi bulunmuyor.").split(/\r?\n/);
    for (const adim of adimlar) {
        if (adim.trim()) {
            hazirlanisListesi.appendChild(elemanOlustur("li", "", adim));
        }
    }
    tarifIcerik.style.display = "";
}

// SAYFA İLK AÇILDIĞINDA GERÇEK TARİFİ GETİR
async function tarifiYukle() {
    tarifIcerik.style.display = "none";
    tarifBaslik.textContent = "tarif yükleniyor...";
    if (!Number.isInteger(tarifId) || tarifId <= 0 || tarifId > 2147483647) {
        tarifBaslik.textContent = "aradığın tarif bulunamadı.";
        return;
    }
    try {
        const cevap = await fetch("/api/tarifler/" + tarifId);
        if (cevap.status === 404) {
            tarifBaslik.textContent = "aradığın tarif bulunamadı.";
            return;
        }
        if (!cevap.ok) throw new Error("Tarif alınamadı.");
        const tarif = await cevap.json();
        tarifDetayiniGoster(tarif);
    } catch (hata) {
        tarifBaslik.textContent = "tarif yüklenemedi. tekrar deneyiniz.";
    }
}

tarifiYukle();

// Sayfa açıldığında ve tarayıcı geçmişinden dönüldüğünde favorileri yenile.
favorileriYukle();
window.addEventListener("pageshow", function (event) {
    if (event.persisted) favorileriYukle();
});
