
// HAFTALIK ÖRNEK MENÜ VERİLERİ

const haftalikMenuler = [

    // PAZAR
    [
        "muzlu pankek",
        "sebzeli makarna",
        "mercimek çorbası",
        "meyve ve yoğurt"
    ],

    // PAZARTESİ
    [
        "meyveli yulaf",
        "nohut salatası",
        "sebzeli makarna",
        "peynirli tost"
    ],

    // SALI
    [
        "peynirli omlet",
        "akdeniz salatası",
        "sebzeli pilav",
        "meyve ve fındık"
    ],

    // ÇARŞAMBA
    [
        "muzlu pankek",
        "mercimek çorbası",
        "sebzeli makarna",
        "meyve ve yoğurt"
    ],

    // PERŞEMBE
    [
        "meyveli yulaf",
        "sebzeli sandviç",
        "nohut yemeği",
        "süt ve meyve"
    ],

    // CUMA
    [
        "peynirli tost",
        "nohut salatası",
        "sebzeli makarna",
        "yoğurt ve meyve"
    ],

    // CUMARTESİ
    [
        "peynirli omlet",
        "mercimek çorbası",
        "sebzeli pilav",
        "meyve ve ceviz"
    ]
];


// ÖĞÜN BİLGİLERİ

const ogunler = [
    {
        ad: "kahvaltı",
        emoji: "☀️",
        renk: "breakfast",
        aciklama: "güne lezzetli bir başlangıç."
    },
    {
        ad: "öğle yemeği",
        emoji: "🥗",
        renk: "lunch",
        aciklama: "günün ortasına lezzetli bir fikir."
    },
    {
        ad: "akşam yemeği",
        emoji: "🍽️",
        renk: "dinner",
        aciklama: "akşam sofraları için bir öneri."
    },
    {
        ad: "ara öğün fikri",
        emoji: "🍎",
        renk: "snack",
        aciklama: "gün içerisinde keyifle tüketilebilecek bir seçenek."
    }
];


// MEVCUT TARİF İSİMLERİ

const mevcutTarifler = [
    "mercimek çorbası",
    "akdeniz salatası",
    "meyveli yulaf",
    "sebzeli makarna",
    "nohut salatası",
    "muzlu pankek"
];


// HAFTANIN GÜNLERİ

const gunler = [
    "pazar",
    "pazartesi",
    "salı",
    "çarşamba",
    "perşembe",
    "cuma",
    "cumartesi"
];


// HTML ELEMANLARINI SEÇME

const tarih = document.getElementById("tarih");

const gun = document.getElementById("gun");

const menuListesi =
    document.getElementById("menu-listesi");

const oncekiGun =
    document.getElementById("onceki-gun");

const sonrakiGun =
    document.getElementById("sonraki-gun");

const buguneDon =
    document.getElementById("bugune-don");


// GÜNCEL TARİHİ ALMA

let secilenTarih = new Date();


// TARİHİ VE MENÜYÜ GÖSTERME

function menuyuGoster() {

    // Tarihi Türkçe olarak göster
    tarih.textContent =
        secilenTarih.toLocaleDateString("tr-TR", {
            day: "numeric",
            month: "long",
            year: "numeric"
        }).toLocaleLowerCase("tr");

    // Haftanın gününü bul
    let gunNumarasi = secilenTarih.getDay();

    gun.textContent = gunler[gunNumarasi];

    // Seçilen güne ait menüyü al
    let gununMenusu = haftalikMenuler[gunNumarasi];

    // Önceki kartları temizle
    menuListesi.innerHTML = "";

    // Öğün kartlarını oluştur
    for (let i = 0; i < ogunler.length; i++) {

        let ogun = ogunler[i];

        let yemek = gununMenusu[i];

        let tarifBaglantisi = "tarifler.html";

        let butonMetni = "tarifleri keşfet";

        if (mevcutTarifler.includes(yemek)) {

            tarifBaglantisi =
                "tarifler.html?arama=" +
                encodeURIComponent(yemek);

            butonMetni = "tarifi bul";
        }

        menuListesi.innerHTML += `
            <div class="meal-card ${ogun.renk}">

                <span class="meal-icon">
                    ${ogun.emoji}
                </span>

                <p class="meal-type">
                    ${ogun.ad}
                </p>

                <h3>${yemek}</h3>

                <p>${ogun.aciklama}</p>

                <a href="${tarifBaglantisi}"
                   class="meal-button">

                    ${butonMetni} →

                </a>

            </div>
        `;
    }
}


// ÖNCEKİ GÜNE GEÇME

function oncekiGuneGec() {

    secilenTarih.setDate(
        secilenTarih.getDate() - 1
    );

    menuyuGoster();
}


// SONRAKİ GÜNE GEÇME

function sonrakiGuneGec() {

    secilenTarih.setDate(
        secilenTarih.getDate() + 1
    );

    menuyuGoster();
}


// BUGÜNE DÖNME

function bugununMenusuneDon() {

    secilenTarih = new Date();

    menuyuGoster();
}


// OLAY DİNLEYİCİLERİ

oncekiGun.addEventListener(
    "click", oncekiGuneGec
);

sonrakiGun.addEventListener(
    "click", sonrakiGuneGec
);

buguneDon.addEventListener(
    "click", bugununMenusuneDon
);


// SAYFA İLK AÇILDIĞINDA

menuyuGoster();
