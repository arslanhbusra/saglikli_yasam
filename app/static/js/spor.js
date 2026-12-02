
// ÖRNEK EGZERSİZ VERİLERİ

const egzersizler = [
    {
        egzersiz_id: 1,
        ad: "yürüyüş",
        spor_turu: "kardiyo",
        kas_gruplari: ["bacak", "kalça"],
        aciklama: "günlük yaşamda yapılabilen bir hareket etkinliği.",
        emoji: "🚶",
        renk: "card-blue"
    },
    {
        egzersiz_id: 2,
        ad: "bisiklet",
        spor_turu: "kardiyo",
        kas_gruplari: ["bacak", "kalça"],
        aciklama: "açık veya kapalı alanda yapılabilen spor türü.",
        emoji: "🚲",
        renk: "card-blue"
    },
    {
        egzersiz_id: 3,
        ad: "squat",
        spor_turu: "kuvvet",
        kas_gruplari: ["bacak", "kalça"],
        aciklama: "alt vücut kaslarını çalıştıran egzersiz.",
        emoji: "💪",
        renk: "card-green"
    },
    {
        egzersiz_id: 4,
        ad: "şınav",
        spor_turu: "kuvvet",
        kas_gruplari: ["göğüs", "kol", "omuz"],
        aciklama: "üst vücut kaslarının kullanıldığı egzersiz.",
        emoji: "💪",
        renk: "card-green"
    },
    {
        egzersiz_id: 5,
        ad: "plank",
        spor_turu: "kuvvet",
        kas_gruplari: ["karın", "omuz"],
        aciklama: "merkez bölge kaslarının kullanıldığı egzersiz.",
        emoji: "🌿",
        renk: "card-green"
    },
    {
        egzersiz_id: 6,
        ad: "yoga",
        spor_turu: "esneklik ve denge",
        kas_gruplari: ["sırt", "karın", "bacak"],
        aciklama: "hareket, denge ve nefes farkındalığını birleştiren etkinlik.",
        emoji: "🧘",
        renk: "card-beige"
    },
    {
        egzersiz_id: 7,
        ad: "pilates",
        spor_turu: "esneklik ve denge",
        kas_gruplari: ["karın", "sırt"],
        aciklama: "hareket kontrolü ve beden farkındalığına odaklanan etkinlik.",
        emoji: "🌱",
        renk: "card-beige"
    },
    {
        egzersiz_id: 8,
        ad: "yüzme",
        spor_turu: "kardiyo",
        kas_gruplari: ["kol", "omuz", "sırt", "bacak"],
        aciklama: "suda gerçekleştirilen sportif etkinlik.",
        emoji: "🏊",
        renk: "card-blue"
    }
];


// HTML ELEMANLARINI SEÇME

const egzersizListesi =
    document.getElementById("egzersiz-listesi");

const arama =
    document.getElementById("arama");

const sporTuru =
    document.getElementById("spor-turu");

const kasGrubu =
    document.getElementById("kas-grubu");

const sonucSayisi =
    document.getElementById("sonuc-sayisi");

const temizle =
    document.getElementById("temizle");


// EGZERSİZLERİ EKRANDA GÖSTERME

function egzersizleriGoster(liste) {

    egzersizListesi.innerHTML = "";

    for (let i = 0; i < liste.length; i++) {

        let egzersiz = liste[i];

        let kasEtiketleri = "";

        for (let j = 0;
             j < egzersiz.kas_gruplari.length;
             j++) {

            kasEtiketleri += `
                <span class="muscle-tag">
                    ${egzersiz.kas_gruplari[j]}
                </span>
            `;
        }

        egzersizListesi.innerHTML += `
            <div class="sport-card ${egzersiz.renk}">

                <span class="sport-icon">
                    ${egzersiz.emoji}
                </span>

                <p class="sport-info">
                    ${egzersiz.spor_turu}
                </p>

                <h3>${egzersiz.ad}</h3>

                <p>${egzersiz.aciklama}</p>

                <div class="muscle-list">
                    ${kasEtiketleri}
                </div>

            </div>
        `;
    }

    sonucSayisi.textContent =
        liste.length + " egzersiz bulundu";

    if (liste.length === 0) {

        egzersizListesi.textContent =
            "aradığın kriterlere uygun egzersiz bulunamadı.";
    }
}


// SPOR TÜRLERİNİ OLUŞTURMA

function sporTurleriniGuncelle() {

    let mevcutSporTurleri = [];

    for (let i = 0; i < egzersizler.length; i++) {

        let egzersiz = egzersizler[i];

        if (!mevcutSporTurleri.includes(
            egzersiz.spor_turu)) {

            mevcutSporTurleri.push(
                egzersiz.spor_turu
            );
        }
    }

    sporTuru.innerHTML =
        '<option value="tumu">tümü</option>';

    for (let i = 0;
         i < mevcutSporTurleri.length;
         i++) {

        sporTuru.innerHTML += `
            <option value="${mevcutSporTurleri[i]}">
                ${mevcutSporTurleri[i]}
            </option>
        `;
    }
}


// SPOR TÜRÜNE GÖRE KAS GRUPLARINI GÜNCELLEME

function kasGruplariniGuncelle() {

    let secilenSporTuru = sporTuru.value;

    let mevcutKasGruplari = [];

    for (let i = 0; i < egzersizler.length; i++) {

        let egzersiz = egzersizler[i];

        if (secilenSporTuru === "tumu" ||
            egzersiz.spor_turu === secilenSporTuru) {

            for (let j = 0;
                 j < egzersiz.kas_gruplari.length;
                 j++) {

                let kas = egzersiz.kas_gruplari[j];

                if (!mevcutKasGruplari.includes(kas)) {

                    mevcutKasGruplari.push(kas);
                }
            }
        }
    }

    kasGrubu.innerHTML =
        '<option value="tumu">tümü</option>';

    for (let i = 0;
         i < mevcutKasGruplari.length;
         i++) {

        kasGrubu.innerHTML += `
            <option value="${mevcutKasGruplari[i]}">
                ${mevcutKasGruplari[i]}
            </option>
        `;
    }
}


// ARAMA VE FİLTRELEME

function egzersizleriFiltrele() {

    let arananKelime =
        arama.value.trim().toLocaleLowerCase("tr");

    let secilenSporTuru = sporTuru.value;

    let secilenKasGrubu = kasGrubu.value;

    let filtrelenenEgzersizler = [];

    for (let i = 0; i < egzersizler.length; i++) {

        let egzersiz = egzersizler[i];

        let aramaUygun =
            egzersiz.ad
            .toLocaleLowerCase("tr")
            .includes(arananKelime);

        let sporTuruUygun =
            secilenSporTuru === "tumu" ||
            egzersiz.spor_turu === secilenSporTuru;

        let kasGrubuUygun =
            secilenKasGrubu === "tumu" ||
            egzersiz.kas_gruplari.includes(
                secilenKasGrubu
            );

        if (aramaUygun &&
            sporTuruUygun &&
            kasGrubuUygun) {

            filtrelenenEgzersizler.push(egzersiz);
        }
    }

    egzersizleriGoster(filtrelenenEgzersizler);
}


// FİLTRELERİ TEMİZLEME

function filtreleriTemizle() {

    arama.value = "";

    sporTuru.value = "tumu";

    kasGruplariniGuncelle();

    kasGrubu.value = "tumu";

    egzersizleriGoster(egzersizler);
}


// OLAY DİNLEYİCİLERİ

arama.addEventListener(
    "input", egzersizleriFiltrele
);

sporTuru.addEventListener("change", function() {

    kasGruplariniGuncelle();

    egzersizleriFiltrele();

});

kasGrubu.addEventListener(
    "change", egzersizleriFiltrele
);

temizle.addEventListener(
    "click", filtreleriTemizle
);


// SAYFA İLK AÇILDIĞINDA

sporTurleriniGuncelle();

kasGruplariniGuncelle();

egzersizleriGoster(egzersizler);
