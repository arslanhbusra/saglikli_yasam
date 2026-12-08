
// ÖRNEK TARİF DETAYLARI

const tarifDetaylari = [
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
        renk: "card-yellow",

        malzemeler: [
            { ad: "kırmızı mercimek", miktar: 1, birim: "su bardağı" },
            { ad: "soğan", miktar: 1, birim: "adet" },
            { ad: "havuç", miktar: 1, birim: "adet" },
            { ad: "zeytinyağı", miktar: 1, birim: "yemek kaşığı" },
            { ad: "su", miktar: 5, birim: "su bardağı" }
        ],

        hazirlanis: [
            "mercimekleri yıka.",
            "soğanı ve havucu doğra.",
            "sebzeleri zeytinyağında hafifçe kavur.",
            "mercimekleri ve suyu ekle.",
            "mercimekler yumuşayana kadar pişir.",
            "blender ile pürüzsüz hale getir."
        ]
    },

    {
        tarif_id: 2,
        ad: "akdeniz salatası",
        kategori: "salata",
        mutfak: "akdeniz",
        beslenme: "vejetaryen",
        aciklama: "taze sebzeler ve zeytinyağı.",
        emoji: "🥗",
        renk: "card-green",

        malzemeler: [
            { ad: "domates", miktar: 2, birim: "adet" },
            { ad: "salatalık", miktar: 1, birim: "adet" },
            { ad: "beyaz peynir", miktar: 100, birim: "gram" },
            { ad: "zeytinyağı", miktar: 1, birim: "yemek kaşığı" },
            { ad: "limon", miktar: 0.5, birim: "adet" }
        ],

        hazirlanis: [
            "sebzeleri yıka ve doğra.",
            "doğranmış sebzeleri bir kaseye al.",
            "beyaz peyniri ekle.",
            "zeytinyağı ve limon suyu ile karıştır."
        ]
    },

    {
        tarif_id: 3,
        ad: "meyveli yulaf",
        kategori: "kahvaltı",
        mutfak: "dünya",
        beslenme: "vejetaryen",
        aciklama: "meyveler, süt ve yulaf.",
        emoji: "🍓",
        renk: "card-beige",

        malzemeler: [
            { ad: "yulaf", miktar: 4, birim: "yemek kaşığı" },
            { ad: "süt", miktar: 1, birim: "su bardağı" },
            { ad: "muz", miktar: 1, birim: "adet" },
            { ad: "çilek", miktar: 5, birim: "adet" }
        ],

        hazirlanis: [
            "sütü ve yulafı bir tencereye al.",
            "karıştırarak yulaf yumuşayana kadar pişir.",
            "hazırladığın karışımı bir kaseye al.",
            "muz ve çilekleri doğrayıp üzerine ekle."
        ]
    },

    {
        tarif_id: 4,
        ad: "sebzeli makarna",
        kategori: "ana yemek",
        mutfak: "italyan",
        beslenme: "vejetaryen",
        aciklama: "renkli sebzelerle hazırlanan makarna.",
        emoji: "🍝",
        renk: "card-blue",

        malzemeler: [
            { ad: "makarna", miktar: 250, birim: "gram" },
            { ad: "kabak", miktar: 1, birim: "adet" },
            { ad: "kırmızı biber", miktar: 1, birim: "adet" },
            { ad: "domates", miktar: 2, birim: "adet" },
            { ad: "zeytinyağı", miktar: 2, birim: "yemek kaşığı" },
            { ad: "vejetaryen peynir", miktar: 50, birim: "gram" }
        ],

        hazirlanis: [
            "makarnayı paketindeki talimata göre haşla.",
            "sebzeleri yıka ve doğra.",
            "sebzeleri zeytinyağında yumuşayana kadar pişir.",
            "haşlanan makarnayı sebzelerle karıştır.",
            "üzerine vejetaryen peyniri ekle."
        ]
    },

    {
        tarif_id: 5,
        ad: "nohut salatası",
        kategori: "salata",
        mutfak: "akdeniz",
        beslenme: "vegan",
        aciklama: "nohut ve taze yeşillikler.",
        emoji: "🌿",
        renk: "card-eucalyptus",

        malzemeler: [
            { ad: "haşlanmış nohut", miktar: 1, birim: "su bardağı" },
            { ad: "domates", miktar: 1, birim: "adet" },
            { ad: "salatalık", miktar: 1, birim: "adet" },
            { ad: "maydanoz", miktar: 0.5, birim: "demet" },
            { ad: "zeytinyağı", miktar: 1, birim: "yemek kaşığı" },
            { ad: "limon", miktar: 0.5, birim: "adet" }
        ],

        hazirlanis: [
            "haşlanmış nohutları bir kaseye al.",
            "sebzeleri ve maydanozu yıka.",
            "sebzeleri doğrayıp nohutlara ekle.",
            "zeytinyağı ve limon suyu ile karıştır."
        ]
    },

    {
        tarif_id: 6,
        ad: "muzlu pankek",
        kategori: "kahvaltı",
        mutfak: "dünya",
        beslenme: "vejetaryen",
        aciklama: "muzlu, yumuşak pankekler.",
        emoji: "🥞",
        renk: "card-yellow",

        malzemeler: [
            { ad: "muz", miktar: 1, birim: "adet" },
            { ad: "yumurta", miktar: 1, birim: "adet" },
            { ad: "un", miktar: 4, birim: "yemek kaşığı" },
            { ad: "süt", miktar: 3, birim: "yemek kaşığı" }
        ],

        hazirlanis: [
            "muzu bir kase içerisinde ez.",
            "yumurta ve sütü ekleyip karıştır.",
            "unu ekleyerek pankek hamurunu hazırla.",
            "hamuru küçük parçalar halinde tavaya dök.",
            "iki tarafını da tamamen pişir."
        ]
    }
];


// HTML ELEMANLARINI SEÇME

const tarifBaslik =
    document.getElementById("tarif-baslik");

const tarifIcerik =
    document.getElementById("tarif-icerik");

const malzemeListesi =
    document.getElementById("malzeme-listesi");

const hazirlanisListesi =
    document.getElementById("hazirlanis-listesi");


// BAĞLANTIDAN TARİF ID DEĞERİNİ ALMA

const parametreler = new URLSearchParams(
    window.location.search
);

const tarifId = Number(parametreler.get("id"));


// TARİFİ BULMA

function tarifiBul() {

    for (let i = 0; i < tarifDetaylari.length; i++) {

        if (tarifDetaylari[i].tarif_id === tarifId) {

            return tarifDetaylari[i];
        }
    }

    return null;
}


// TARİF DETAYLARINI GÖSTERME

function tarifDetayiniGoster() {

    let tarif = tarifiBul();

    // Tarif bulunamadığında

    if (tarif === null) {

        tarifBaslik.innerHTML = `
            <div class="recipe-error">
                aradığın tarif bulunamadı.
            </div>
        `;

        tarifIcerik.style.display = "none";

        return;
    }

    // Sayfa başlığını değiştirme

    document.title = tarif.ad + " | bebu.";


    // Beslenme etiketleri

    let beslenmeEtiketleri = `
        <span class="detail-tag">
            ${tarif.beslenme}
        </span>
    `;

    if (tarif.beslenme === "vegan") {

        beslenmeEtiketleri += `
            <span class="detail-tag">
                vejetaryen
            </span>
        `;
    }


    // Tarif başlığını oluşturma

    tarifBaslik.innerHTML = `
        <div class="recipe-detail-header ${tarif.renk}">

            <div class="card-top">

    <span class="detail-icon">
        ${tarif.emoji}
    </span>

    ${favoriButonuOlustur(tarif.tarif_id)}

</div>

            <p class="detail-category">
                ${tarif.kategori} · ${tarif.mutfak}
            </p>

            <h1>${tarif.ad}</h1>

            <p class="detail-description">
                ${tarif.aciklama}
            </p>

            ${beslenmeEtiketleri}

        </div>
    `;


    // Malzemeleri gösterme

    malzemeListesi.innerHTML = "";

    for (let i = 0; i < tarif.malzemeler.length; i++) {

        let malzeme = tarif.malzemeler[i];

        malzemeListesi.innerHTML += `
            <li>
                ${malzeme.miktar.toLocaleString("tr-TR")}
                ${malzeme.birim}
                ${malzeme.ad}
            </li>
        `;
    }


    // Hazırlanış adımlarını gösterme

    hazirlanisListesi.innerHTML = "";

    for (let i = 0; i < tarif.hazirlanis.length; i++) {

        hazirlanisListesi.innerHTML += `
            <li>
                ${tarif.hazirlanis[i]}
            </li>
        `;
    }
}


// SAYFA İLK AÇILDIĞINDA

tarifDetayiniGoster();
favoriButonlariniGuncelle();
