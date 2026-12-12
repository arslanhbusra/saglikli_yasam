// VERITABANINDAN GELEN EGZERSIZLER
let egzersizler = [];

const egzersizListesi = document.getElementById("egzersiz-listesi");
const arama = document.getElementById("arama");
const sporTuru = document.getElementById("spor-turu");
const kasGrubu = document.getElementById("kas-grubu");
const sonucSayisi = document.getElementById("sonuc-sayisi");
const temizle = document.getElementById("temizle");

// EGZERSIZ KARTLARI
function egzersizleriGoster(liste) {
    egzersizListesi.innerHTML = "";

    for (let egzersiz of liste) {
        let renk = "card-beige";
        let emoji = "🌿";
        let tur = egzersiz.spor_turu || "";

        if (tur.toLocaleLowerCase("tr").includes("kardiyo")) {
            renk = "card-blue";
            emoji = "🚶";
        } else if (tur.toLocaleLowerCase("tr").includes("kuvvet")) {
            renk = "card-green";
            emoji = "💪";
        }

        let kart = document.createElement("div");
        kart.className = "sport-card " + renk;

        let simge = document.createElement("span");
        simge.className = "sport-icon";
        simge.textContent = emoji;

        let bilgi = document.createElement("p");
        bilgi.className = "sport-info";
        bilgi.textContent = tur;

        let baslik = document.createElement("h3");
        baslik.textContent = egzersiz.egzersiz_adi;

        let aciklama = document.createElement("p");
        aciklama.textContent = egzersiz.aciklama || "açıklama bulunmuyor.";

        let kasListesi = document.createElement("div");
        kasListesi.className = "muscle-list";

        for (let kas of egzersiz.kas_gruplari || []) {
            let etiket = document.createElement("span");
            etiket.className = "muscle-tag";
            etiket.textContent = kas;
            kasListesi.appendChild(etiket);
        }

        kart.appendChild(simge);
        kart.appendChild(bilgi);
        kart.appendChild(baslik);
        kart.appendChild(aciklama);
        kart.appendChild(kasListesi);
        egzersizListesi.appendChild(kart);
    }

    sonucSayisi.textContent = liste.length + " egzersiz bulundu";
    if (liste.length === 0) {
        egzersizListesi.textContent = "aradığın kriterlere uygun egzersiz bulunamadı.";
    }
}

// SPOR TURLERINI VERITABANINDAN GETIR
async function sporTurleriniGuncelle() {
    const cevap = await fetch("/api/spor-turleri");
    if (!cevap.ok) {
        throw new Error("Spor türleri getirilemedi.");
    }
    const sonuc = await cevap.json();
    sporTuru.innerHTML = '<option value="tumu">tümü</option>';

    for (let tur of sonuc.spor_turleri) {
        let secenek = document.createElement("option");
        secenek.value = String(tur.spor_id);
        secenek.textContent = tur.ad;
        sporTuru.appendChild(secenek);
    }
}

// YUKLENEN EGZERSIZLERIN KAS GRUPLARI
function kasGruplariniGuncelle() {
    let mevcutKasGruplari = [];
    for (let egzersiz of egzersizler) {
        for (let kas of egzersiz.kas_gruplari || []) {
            if (!mevcutKasGruplari.includes(kas)) {
                mevcutKasGruplari.push(kas);
            }
        }
    }

    kasGrubu.innerHTML = '<option value="tumu">tümü</option>';
    for (let kas of mevcutKasGruplari) {
        let secenek = document.createElement("option");
        secenek.value = kas;
        secenek.textContent = kas;
        kasGrubu.appendChild(secenek);
    }
}

// ARAMA VE KAS GRUBU FILTRESI
function egzersizleriFiltrele() {
    let kelime = arama.value.trim().toLocaleLowerCase("tr");
    let secilenKas = kasGrubu.value;
    let liste = [];

    for (let egzersiz of egzersizler) {
        let aramaUygun = egzersiz.egzersiz_adi.toLocaleLowerCase("tr").includes(kelime);
        let kasUygun = secilenKas === "tumu" || (egzersiz.kas_gruplari || []).includes(secilenKas);
        if (aramaUygun && kasUygun) {
            liste.push(egzersiz);
        }
    }
    egzersizleriGoster(liste);
}

// SECILEN SPOR TURUNE GORE SQL FONKSIYONUNU KULLAN
async function egzersizleriYukle() {
    sporTuru.disabled = true;
    kasGrubu.disabled = true;
    arama.disabled = true;
    temizle.disabled = true;
    sonucSayisi.textContent = "egzersizler yükleniyor...";
    egzersizListesi.innerHTML = "";
    egzersizler = [];

    try {
        let adres = "/api/egzersizler";
        if (sporTuru.value !== "tumu") {
            adres += "/spor/" + sporTuru.value;
        }
        const cevap = await fetch(adres);
        if (!cevap.ok) {
            throw new Error("Egzersizler getirilemedi.");
        }
        const sonuc = await cevap.json();
        egzersizler = sonuc.egzersizler;
        // Alt spor turleri de API tarafinda dahil edilir.
        // Bu nedenle burada tekrar spor turu filtresi uygulamiyoruz.
        kasGruplariniGuncelle();
        egzersizleriFiltrele();
    } catch (hata) {
        egzersizler = [];
        kasGruplariniGuncelle();
        sonucSayisi.textContent = "";
        egzersizListesi.textContent = "egzersizler yüklenemedi. tekrar dene.";
    } finally {
        sporTuru.disabled = false;
        kasGrubu.disabled = false;
        arama.disabled = false;
        temizle.disabled = false;
    }
}

function filtreleriTemizle() {
    arama.value = "";
    sporTuru.value = "tumu";
    return egzersizleriYukle();
}

arama.addEventListener("input", egzersizleriFiltrele);
sporTuru.addEventListener("change", egzersizleriYukle);
kasGrubu.addEventListener("change", egzersizleriFiltrele);
temizle.addEventListener("click", filtreleriTemizle);

// SAYFA ILK ACILDIGINDA
async function sayfayiBaslat() {
    sporTuru.disabled = true;
    kasGrubu.disabled = true;
    arama.disabled = true;
    temizle.disabled = true;
    try {
        await sporTurleriniGuncelle();
    } catch (hata) {
        sonucSayisi.textContent = "spor türleri yüklenemedi. sayfayı yenile.";
        return;
    }
    await egzersizleriYukle();
}

sayfayiBaslat();
