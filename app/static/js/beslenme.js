
// BESLENME TÜRLERİ

const beslenmeTurleri = [
    {
        beslenme_id: 1,
        ad: "vegan beslenme",
        aciklama: "bitkisel kaynaklı besinlerden oluşan beslenme biçimi.",
        besinler: [
            "sebzeler",
            "meyveler",
            "baklagiller",
            "tahıllar"
        ],
        emoji: "🌱",
        renk: "card-eucalyptus"
    },
    {
        beslenme_id: 2,
        ad: "vejetaryen beslenme",
        aciklama: "et ve balık içermeyen, türüne göre süt ve yumurta içerebilen beslenme biçimi.",
        besinler: [
            "sebzeler",
            "baklagiller",
            "yumurta",
            "süt ürünleri"
        ],
        emoji: "🥗",
        renk: "card-green"
    },
    {
        beslenme_id: 3,
        ad: "akdeniz tipi beslenme",
        aciklama: "sebzeler, tahıllar, baklagiller ve zeytinyağına yer veren beslenme biçimi.",
        besinler: [
            "zeytinyağı",
            "sebzeler",
            "tahıllar",
            "balık"
        ],
        emoji: "🫒",
        renk: "card-yellow"
    },
    {
        beslenme_id: 4,
        ad: "karma beslenme",
        aciklama: "bitkisel ve hayvansal besinleri birlikte içerebilen beslenme biçimi.",
        besinler: [
            "tahıllar",
            "sebzeler",
            "süt ürünleri",
            "et"
        ],
        emoji: "🍽️",
        renk: "card-blue"
    }
];


// PROTEİN TÜRLERİ

const proteinTurleri = [
    {
        protein_id: 1,
        ad: "bitkisel protein",
        aciklama: "bitkisel besinlerde bulunan protein kaynakları.",
        besinler: [
            "mercimek",
            "nohut",
            "fasulye",
            "soya",
            "fındık"
        ],
        emoji: "🌿",
        renk: "card-green"
    },
    {
        protein_id: 2,
        ad: "hayvansal protein",
        aciklama: "hayvansal besinlerde bulunan protein kaynakları.",
        besinler: [
            "yumurta",
            "süt",
            "yoğurt",
            "balık",
            "tavuk"
        ],
        emoji: "🥚",
        renk: "card-yellow"
    }
];


// HTML ELEMANLARINI SEÇME

const beslenmeListesi =
    document.getElementById("beslenme-listesi");

const proteinListesi =
    document.getElementById("protein-listesi");

const beslenmeButton =
    document.getElementById("beslenme-button");

const proteinButton =
    document.getElementById("protein-button");

const beslenmeAlani =
    document.getElementById("beslenme-alani");

const proteinAlani =
    document.getElementById("protein-alani");


// BESLENME VE PROTEİN KARTLARINI OLUŞTURMA

function kartlariGoster(liste, alan) {

    alan.innerHTML = "";

    for (let i = 0; i < liste.length; i++) {

        let veri = liste[i];
        let tarifButonu = "";

        if (veri.ad === "vegan beslenme") {

            tarifButonu = `
                <a href="tarifler.html?beslenme=vegan"
                class="discover-button">
                    tarifleri keşfet →
                </a>
            `;

        } else if (veri.ad === "vejetaryen beslenme") {

            tarifButonu = `
                <a href="tarifler.html?beslenme=vejetaryen"
                class="discover-button">
                    tarifleri keşfet →
                </a>
            `;
        }

        let besinEtiketleri = "";

        for (let j = 0; j < veri.besinler.length; j++) {

            besinEtiketleri += `
                <span class="food-tag">
                    ${veri.besinler[j]}
                </span>
            `;
        }

        alan.innerHTML += `
            <div class="nutrition-card ${veri.renk}">

                <span class="nutrition-icon">
                    ${veri.emoji}
                </span>

                <h3>${veri.ad}</h3>

                <p>${veri.aciklama}</p>

                <span class="food-title">
                    örnek besinler
                </span>

                <div class="food-list">
                    ${besinEtiketleri}
                </div>

                ${tarifButonu}
            </div>
        `;
    }
}


// BESLENME SEKMESİNİ AÇMA

function beslenmeSekmesiniAc() {

    beslenmeAlani.classList.remove("hidden");
    proteinAlani.classList.add("hidden");

    beslenmeButton.classList.add("active");
    proteinButton.classList.remove("active");
}


// PROTEİN SEKMESİNİ AÇMA

function proteinSekmesiniAc() {

    proteinAlani.classList.remove("hidden");
    beslenmeAlani.classList.add("hidden");

    proteinButton.classList.add("active");
    beslenmeButton.classList.remove("active");
}


// OLAY DİNLEYİCİLERİ

beslenmeButton.addEventListener(
    "click", beslenmeSekmesiniAc
);

proteinButton.addEventListener(
    "click", proteinSekmesiniAc
);


// SAYFA İLK AÇILDIĞINDA

kartlariGoster(beslenmeTurleri, beslenmeListesi);

kartlariGoster(proteinTurleri, proteinListesi);

beslenmeSekmesiniAc();
