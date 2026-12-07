
// ÖRNEK TARİF VERİLERİ

const tarifler = [
    {
        tarif_id: 7,
        ad: "kinoa salatası",
        kategori: "salata",
        mutfak: "akdeniz",
        beslenme: "vegan",
        aciklama: "limon soslu kinoa, taze sebzeler ve maydanoz.",
        emoji: "🥗",
        renk: "card-green",
        malzemeler: [
            { ad: "kinoa", miktar: 1, birim: "çay bardağı" },
            { ad: "su", miktar: 2, birim: "çay bardağı" },
            { ad: "domates", miktar: 1, birim: "adet" },
            { ad: "salatalık", miktar: 1, birim: "adet" },
            { ad: "maydanoz", miktar: 0.5, birim: "demet" },
            { ad: "limon suyu", miktar: 1, birim: "yemek kaşığı" },
            { ad: "zeytinyağı", miktar: 1, birim: "yemek kaşığı" }
        ],
        hazirlanis: [
            "kinoayı ince bir süzgeçte yıka.",
            "su ile tencereye al. kaynayınca ateşi kıs ve suyunu çekene kadar pişir.",
            "kinoayı soğumaya bırak. domatesi, salatalığı ve maydanozu doğra.",
            "tüm malzemeleri bir kasede limon suyu ve zeytinyağıyla karıştır."
        ]
    },
    {
        tarif_id: 8,
        ad: "fırında limonlu somon",
        kategori: "ana yemek",
        mutfak: "akdeniz",
        beslenme: "balık",
        aciklama: "limon dilimleri ve dereotuyla fırınlanan somon.",
        emoji: "🐟",
        renk: "card-blue",
        malzemeler: [
            { ad: "somon fileto", miktar: 2, birim: "adet" },
            { ad: "limon", miktar: 1, birim: "adet" },
            { ad: "zeytinyağı", miktar: 1, birim: "yemek kaşığı" },
            { ad: "dereotu", miktar: 3, birim: "dal" }
        ],
        hazirlanis: [
            "fırını 200 °C’ye ısıt. somon filetoları yağlı kâğıt serili tepsiye yerleştir.",
            "zeytinyağını filetoların üzerine gezdir. limonu ince dilimleyip üstlerine koy.",
            "somonun ortası opaklaşana ve eti çatalla kolayca ayrılana kadar pişir.",
            "ince doğranmış dereotunu ekleyip servis et."
        ]
    },
    {
        tarif_id: 9,
        ad: "fırında sebzeli tavuk",
        kategori: "ana yemek",
        mutfak: "türk",
        beslenme: "tavuk",
        aciklama: "patates, biber ve domates sosuyla fırında tavuk.",
        emoji: "🍗",
        renk: "card-yellow",
        malzemeler: [
            { ad: "kemiksiz tavuk but", miktar: 400, birim: "gram" },
            { ad: "patates", miktar: 2, birim: "adet" },
            { ad: "kapya biber", miktar: 1, birim: "adet" },
            { ad: "domates salçası", miktar: 1, birim: "yemek kaşığı" },
            { ad: "zeytinyağı", miktar: 1, birim: "yemek kaşığı" },
            { ad: "su", miktar: 1, birim: "çay bardağı" }
        ],
        hazirlanis: [
            "fırını 200 °C’ye ısıt. patatesleri ince dilimler hâlinde, biberi iri parçalar hâlinde doğra.",
            "tavuğu ve sebzeleri fırın kabına yerleştir.",
            "salçayı su ve zeytinyağıyla karıştırıp üzerlerine gezdir.",
            "patatesler yumuşayana ve tavuğun en kalın yerindeki iç sıcaklık 74 °C’ye ulaşana kadar pişir."
        ]
    },
    {
        tarif_id: 10,
        ad: "mantarlı et sote",
        kategori: "ana yemek",
        mutfak: "türk",
        beslenme: "kırmızı et",
        aciklama: "mantar ve biberle tavada pişirilen dana eti.",
        emoji: "🥩",
        renk: "card-beige",
        malzemeler: [
            { ad: "ince doğranmış dana eti", miktar: 300, birim: "gram" },
            { ad: "kültür mantarı", miktar: 200, birim: "gram" },
            { ad: "soğan", miktar: 1, birim: "adet" },
            { ad: "yeşil biber", miktar: 2, birim: "adet" },
            { ad: "domates", miktar: 1, birim: "adet" },
            { ad: "zeytinyağı", miktar: 1, birim: "yemek kaşığı" }
        ],
        hazirlanis: [
            "soğanı, biberleri ve domatesi doğra. mantarları dilimle.",
            "zeytinyağını geniş bir tavada ısıt. eti ekleyip ara sıra çevirerek sotele.",
            "soğan ve biberi ekle. yumuşamaya başlayınca mantarları ilave et.",
            "mantarların suyu azalınca domatesi ekle. et yumuşayana kadar pişir."
        ]
    },
    {
        tarif_id: 11,
        ad: "çıtır soslu tofu",
        kategori: "ana yemek",
        mutfak: "dünya",
        beslenme: "vegan",
        aciklama: "sarımsaklı soya sosu ve akçaağaç şurubuyla çıtır tofu.",
        emoji: "🌱",
        renk: "card-green",
        malzemeler: [
            { ad: "sert tofu", miktar: 300, birim: "gram" },
            { ad: "mısır nişastası", miktar: 2, birim: "yemek kaşığı" },
            { ad: "ayçiçek yağı", miktar: 1, birim: "yemek kaşığı" },
            { ad: "soya sosu", miktar: 2, birim: "yemek kaşığı" },
            { ad: "akçaağaç şurubu", miktar: 1, birim: "yemek kaşığı" },
            { ad: "sarımsak", miktar: 1, birim: "diş" },
            { ad: "su", miktar: 2, birim: "yemek kaşığı" }
        ],
        hazirlanis: [
            "tofunun fazla suyunu temiz bir bezle al ve küp küp doğra.",
            "tofu küplerini nişastaya bula. yağlanmış tavada çevirerek yüzeylerini kızart.",
            "ezilmiş sarımsağı, soya sosunu, akçaağaç şurubunu ve suyu bir kasede karıştır.",
            "sosu tavaya ekle. tofu küplerini sosla kaplanana kadar çevirip servis et."
        ]
    },
    {
        tarif_id: 1,
        ad: "mercimek çorbası",
        kategori: "çorba",
        mutfak: "türk",
        beslenme: "vegan",
        aciklama: "geleneksel ve lezzetli bir çorba.",
        emoji: "🥣",
        renk: "card-yellow"
    },
    {
        tarif_id: 2,
        ad: "akdeniz salatası",
        kategori: "salata",
        mutfak: "akdeniz",
        beslenme: "vejetaryen",
        aciklama: "taze sebzeler ve zeytinyağı.",
        emoji: "🥗",
        renk: "card-green"
    },
    {
        tarif_id: 3,
        ad: "meyveli yulaf",
        kategori: "kahvaltı",
        mutfak: "dünya",
        beslenme: "vejetaryen",
        aciklama: "meyveler, süt ve yulaf.",
        emoji: "🍓",
        renk: "card-beige"
    },
    {
        tarif_id: 4,
        ad: "sebzeli makarna",
        kategori: "ana yemek",
        mutfak: "italyan",
        beslenme: "vejetaryen",
        aciklama: "renkli sebzelerle hazırlanan makarna.",
        emoji: "🍝",
        renk: "card-blue"
    },
    {
        tarif_id: 5,
        ad: "nohut salatası",
        kategori: "salata",
        mutfak: "akdeniz",
        beslenme: "vegan",
        aciklama: "nohut ve taze yeşillikler.",
        emoji: "🌿",
        renk: "card-eucalyptus"
    },
    {
        tarif_id: 6,
        ad: "muzlu pankek",
        kategori: "kahvaltı",
        mutfak: "dünya",
        beslenme: "vejetaryen",
        aciklama: "muzlu, yumuşak pankekler.",
        emoji: "🥞",
        renk: "card-yellow"
    }
];


// HTML ELEMANLARINI SEÇME

const tarifListesi = document.getElementById("tarif-listesi");
const arama = document.getElementById("arama");
const kategori = document.getElementById("kategori");
const mutfak = document.getElementById("mutfak");
const beslenme = document.getElementById("beslenme");
const sonucSayisi = document.getElementById("sonuc-sayisi");
const temizle = document.getElementById("temizle");


// TARİFLERİ EKRANDA GÖSTERME


// TARİFLERİ EKRANDA GÖSTERME

function tarifleriGoster(liste) {

    tarifListesi.innerHTML = "";

    for (let i = 0; i < liste.length; i++) {

        let tarif = liste[i];

        let beslenmeEtiketleri = `
            <span class="recipe-type">
                ${tarif.beslenme}
            </span>
        `;

        if (tarif.beslenme === "vegan") {

            beslenmeEtiketleri += `
                <span class="recipe-type">
                    vejetaryen
                </span>
            `;
        }

        tarifListesi.innerHTML += `
            <div class="recipe-card ${tarif.renk}">

                <div class="card-top">

                    <span class="recipe-icon">
                        ${tarif.emoji}
                    </span>

                    ${favoriButonuOlustur(tarif.tarif_id)}

                </div>

                <p class="recipe-info">
                    ${tarif.kategori} · ${tarif.mutfak}
                </p>

                <h3>${tarif.ad}</h3>

                <p>${tarif.aciklama}</p>

                ${beslenmeEtiketleri}

                <div>

                    <a href="tarif_detay.html?id=${tarif.tarif_id}"
                       class="recipe-button">

                        tarifi incele →

                    </a>

                </div>

            </div>
        `;
    }

    sonucSayisi.textContent =
        liste.length + " tarif bulundu";

    if (liste.length === 0) {

        tarifListesi.textContent =
            "aradığın kriterlere uygun tarif bulunamadı.";
    }

    favoriButonlariniGuncelle();
}



// KATEGORİYE GÖRE MUTFAKLARI GÜNCELLEME

function mutfaklariGuncelle() {

    let secilenKategori = kategori.value;

    let mevcutMutfaklar = [];

    for (let i = 0; i < tarifler.length; i++) {

        let tarif = tarifler[i];

        if (secilenKategori === "tumu" ||
            tarif.kategori === secilenKategori) {

            if (!mevcutMutfaklar.includes(tarif.mutfak)) {

                mevcutMutfaklar.push(tarif.mutfak);
            }
        }
    }

    mutfak.innerHTML =
        '<option value="tumu">tümü</option>';

    for (let i = 0; i < mevcutMutfaklar.length; i++) {

        mutfak.innerHTML += `
            <option value="${mevcutMutfaklar[i]}">
                ${mevcutMutfaklar[i]}
            </option>
        `;
    }
}


// ARAMA VE FİLTRELEME

function tarifleriFiltrele() {

    let arananKelime =
        arama.value.trim().toLocaleLowerCase("tr");

    let secilenKategori = kategori.value;
    let secilenMutfak = mutfak.value;
    let secilenBeslenme = beslenme.value;

    let filtrelenenTarifler = [];

    for (let i = 0; i < tarifler.length; i++) {

        let tarif = tarifler[i];

        let aramaUygun =
            tarif.ad.toLocaleLowerCase("tr")
                .includes(arananKelime);

        let kategoriUygun =
            secilenKategori === "tumu" ||
            tarif.kategori === secilenKategori;

        let mutfakUygun =
            secilenMutfak === "tumu" ||
            tarif.mutfak === secilenMutfak;

        let beslenmeUygun =
            secilenBeslenme === "tumu" ||
            tarif.beslenme === secilenBeslenme ||
            (secilenBeslenme === "vejetaryen" &&
                tarif.beslenme === "vegan");

        if (aramaUygun &&
            kategoriUygun &&
            mutfakUygun &&
            beslenmeUygun) {

            filtrelenenTarifler.push(tarif);
        }
    }

    tarifleriGoster(filtrelenenTarifler);
}


// FİLTRELERİ TEMİZLEME

function filtreleriTemizle() {

    arama.value = "";

    kategori.value = "tumu";

    beslenme.value = "tumu";

    mutfaklariGuncelle();

    mutfak.value = "tumu";

    tarifleriGoster(tarifler);
}


// OLAY DİNLEYİCİLERİ

arama.addEventListener(
    "input", tarifleriFiltrele
);

kategori.addEventListener("change", function () {

    mutfaklariGuncelle();

    tarifleriFiltrele();

});

mutfak.addEventListener(
    "change", tarifleriFiltrele
);

beslenme.addEventListener(
    "change", tarifleriFiltrele
);

temizle.addEventListener(
    "click", filtreleriTemizle
);


// BAĞLANTIDAN GELEN FİLTRELER

const parametreler = new URLSearchParams(
    window.location.search
);


// BESLENME SAYFASINDAN GELEN FİLTRE

const gelenBeslenme = parametreler.get("beslenme");

if (gelenBeslenme === "vegan" ||
    gelenBeslenme === "vejetaryen") {

    beslenme.value = gelenBeslenme;
}


// GÜNÜN MENÜSÜNDEN GELEN ARAMA

const gelenArama = parametreler.get("arama");

if (gelenArama !== null) {

    arama.value = gelenArama;
}


// SAYFA İLK AÇILDIĞINDA

mutfaklariGuncelle();

tarifleriFiltrele();
