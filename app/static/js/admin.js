
// BAŞLANGIÇ VERİLERİ

const baslangicVerileri = {

    tarif: [
        { id: 1, ad: "mercimek çorbası", kategori: "çorba", mutfak: "türk", beslenme: "vegan" },
        { id: 2, ad: "akdeniz salatası", kategori: "salata", mutfak: "akdeniz", beslenme: "vejetaryen" },
        { id: 3, ad: "meyveli yulaf", kategori: "kahvaltı", mutfak: "dünya", beslenme: "vejetaryen" },
        { id: 4, ad: "sebzeli makarna", kategori: "ana yemek", mutfak: "italyan", beslenme: "vejetaryen" },
        { id: 5, ad: "nohut salatası", kategori: "salata", mutfak: "akdeniz", beslenme: "vegan" },
        { id: 6, ad: "muzlu pankek", kategori: "kahvaltı", mutfak: "dünya", beslenme: "vejetaryen" }
    ],

    spor: [
        { id: 1, ad: "yürüyüş", tur: "kardiyo", kas: "bacak, kalça" },
        { id: 2, ad: "bisiklet", tur: "kardiyo", kas: "bacak, kalça" },
        { id: 3, ad: "squat", tur: "kuvvet", kas: "bacak, kalça" },
        { id: 4, ad: "şınav", tur: "kuvvet", kas: "göğüs, kol, omuz" },
        { id: 5, ad: "plank", tur: "kuvvet", kas: "karın, omuz" },
        { id: 6, ad: "yoga", tur: "esneklik ve denge", kas: "sırt, karın, bacak" },
        { id: 7, ad: "pilates", tur: "esneklik ve denge", kas: "karın, sırt" },
        { id: 8, ad: "yüzme", tur: "kardiyo", kas: "kol, omuz, sırt, bacak" }
    ],

    blog: [
        { id: 1, ad: "günlük yaşamda dengeli beslenme", kategori: "beslenme", yazar: "bebu editörleri" },
        { id: 2, ad: "hareketi hayatına dahil et", kategori: "spor", yazar: "bebu editörleri" },
        { id: 3, ad: "uyku ve dinlenmenin önemi", kategori: "yaşam", yazar: "bebu editörleri" },
        { id: 4, ad: "mutfakta mevsimsel lezzetler", kategori: "beslenme", yazar: "bebu editörleri" }
    ],

    menu: []
};


// VERİLERİ TARAYICIDAN ALMA

let kayitliVeriler =
    localStorage.getItem("bebu_admin_verileri");

let veriler;

if (kayitliVeriler === null) {

    veriler = baslangicVerileri;

} else {

    try {
        veriler = JSON.parse(kayitliVeriler);
    } catch (hata) {
        veriler = baslangicVerileri;
    }
}


// VERİLERİ KAYDETME

function verileriKaydet() {

    localStorage.setItem(
        "bebu_admin_verileri",
        JSON.stringify(veriler)
    );
}


// MODÜL BAŞLIKLARI

const panelBasliklari = {
    genel: "genel bakış",
    tarif: "tarif yönetimi",
    spor: "egzersiz yönetimi",
    blog: "blog yönetimi",
    menu: "menü yönetimi",
    kullanici: "kullanıcılar",
    yorum: "yorumlar"
};


// FORM ALANLARI

const formTanimlari = {

    tarif: [
        { alan: "ad", etiket: "tarif adı", tip: "text" },
        { alan: "kategori", etiket: "yemek kategorisi", tip: "text" },
        { alan: "mutfak", etiket: "mutfak", tip: "text" },
        { alan: "beslenme", etiket: "beslenme türü", tip: "text" },
        { alan: "aciklama", etiket: "açıklama", tip: "textarea" },
        { alan: "malzemeler", etiket: "malzemeler", tip: "textarea" },
        { alan: "hazirlanis", etiket: "hazırlanışı", tip: "textarea" }
    ],

    spor: [
        { alan: "ad", etiket: "egzersiz adı", tip: "text" },
        { alan: "tur", etiket: "spor türü", tip: "text" },
        { alan: "kas", etiket: "kas grupları", tip: "text" },
        { alan: "ekipman", etiket: "ekipman", tip: "text" },
        { alan: "aciklama", etiket: "açıklama", tip: "textarea" }
    ],

    blog: [
        { alan: "ad", etiket: "blog başlığı", tip: "text" },
        { alan: "kategori", etiket: "kategori", tip: "text" },
        { alan: "yazar", etiket: "örnek yazar adı", tip: "text" },
        { alan: "tarih", etiket: "yayın tarihi", tip: "date" },
        { alan: "icerik", etiket: "blog içeriği", tip: "textarea" }
    ],

    menu: [
        { alan: "tarih", etiket: "menü tarihi", tip: "date" },
        { alan: "kahvalti", etiket: "kahvaltı", tip: "tarif" },
        { alan: "ogle", etiket: "öğle yemeği", tip: "tarif" },
        { alan: "aksam", etiket: "akşam yemeği", tip: "tarif" },
        { alan: "ara", etiket: "ara öğün", tip: "tarif" }
    ]
};


// HTML ELEMANLARINI SEÇME

const panelBaslik =
    document.getElementById("panel-baslik");

const genelPanel =
    document.getElementById("genel-panel");

const yonetimPanel =
    document.getElementById("yonetim-panel");

const bekleyenPanel =
    document.getElementById("bekleyen-panel");

const bekleyenBaslik =
    document.getElementById("bekleyen-baslik");

const menuButonlari =
    document.querySelectorAll(".sidebar-button");

const kayitListesi =
    document.getElementById("kayit-listesi");

const kayitSayisi =
    document.getElementById("kayit-sayisi");

const kayitArama =
    document.getElementById("kayit-arama");

const kayitForm =
    document.getElementById("kayit-form");

const formBaslik =
    document.getElementById("form-baslik");

const formAlanlari =
    document.getElementById("form-alanlari");

const yeniKayit =
    document.getElementById("yeni-kayit");

const vazgec =
    document.getElementById("vazgec");

const islemMesaji =
    document.getElementById("islem-mesaji");


// AKTİF PANEL VE DÜZENLENEN KAYIT

let aktifPanel = "genel";

let duzenlenenId = null;


// GENEL BAKIŞ SAYILARINI GÜNCELLEME

function sayilariGuncelle() {

    document.getElementById("tarif-sayisi").textContent =
        veriler.tarif.length;

    document.getElementById("spor-sayisi").textContent =
        veriler.spor.length;

    document.getElementById("blog-sayisi").textContent =
        veriler.blog.length;

    document.getElementById("menu-sayisi").textContent =
        veriler.menu.length;
}


// PANEL DEĞİŞTİRME

function panelAc(panel) {

    aktifPanel = panel;

    panelBaslik.textContent =
        panelBasliklari[panel] + ".";

    genelPanel.classList.add("hidden");
    yonetimPanel.classList.add("hidden");
    bekleyenPanel.classList.add("hidden");

    kayitArama.value = "";
    islemMesaji.textContent = "";

    formuKapat();

    for (let i = 0; i < menuButonlari.length; i++) {

        let buton = menuButonlari[i];

        buton.classList.remove("active");

        if (buton.getAttribute("data-panel") === panel) {

            buton.classList.add("active");
        }
    }

    if (panel === "genel") {

        genelPanel.classList.remove("hidden");
        sayilariGuncelle();

    } else if (panel === "kullanici" ||
               panel === "yorum") {

        bekleyenPanel.classList.remove("hidden");

        bekleyenBaslik.textContent =
            panelBasliklari[panel];

    } else {

        yonetimPanel.classList.remove("hidden");

        kayitlariGoster();
    }
}


// TABLODA GÖSTERİLECEK BİLGİ

function kayitBilgisi(kayit) {

    if (aktifPanel === "tarif") {

        return kayit.kategori + " · " + kayit.mutfak;

    } else if (aktifPanel === "spor") {

        return kayit.tur;

    } else if (aktifPanel === "blog") {

        return kayit.kategori + " · " + kayit.yazar;

    } else {

        return kayit.tarih;
    }
}


// TABLO HÜCRESİ OLUŞTURMA

function hucreEkle(satir, metin) {

    let hucre = document.createElement("td");

    hucre.textContent = metin;

    satir.appendChild(hucre);
}


// KAYITLARI EKRANDA GÖSTERME

function kayitlariGoster() {

    kayitListesi.innerHTML = "";

    let liste = veriler[aktifPanel];

    let arananKelime =
        kayitArama.value.trim().toLocaleLowerCase("tr");

    let toplam = 0;

    for (let i = 0; i < liste.length; i++) {

        let kayit = liste[i];

        let bilgi = kayitBilgisi(kayit);

        let aramaMetni =
            (kayit.ad + " " + bilgi)
            .toLocaleLowerCase("tr");

        if (!aramaMetni.includes(arananKelime)) {

            continue;
        }

        toplam++;

        let satir = document.createElement("tr");

        hucreEkle(satir, kayit.id);
        hucreEkle(satir, kayit.ad);
        hucreEkle(satir, bilgi);

        let islemler = document.createElement("td");

        // Düzenle butonu

        let duzenleButonu =
            document.createElement("button");

        duzenleButonu.textContent = "düzenle";

        duzenleButonu.className = "edit-button";

        duzenleButonu.addEventListener("click", function() {

            formuAc(kayit.id);
        });

        // Sil butonu

        let silButonu =
            document.createElement("button");

        silButonu.textContent = "sil";

        silButonu.className = "delete-button";

        silButonu.addEventListener("click", function() {

            kayitSil(kayit.id);
        });

        islemler.appendChild(duzenleButonu);
        islemler.appendChild(silButonu);

        satir.appendChild(islemler);

        kayitListesi.appendChild(satir);
    }

    kayitSayisi.textContent =
        toplam + " kayıt bulundu";

    if (toplam === 0) {

        let satir = document.createElement("tr");

        let hucre = document.createElement("td");

        hucre.colSpan = 4;

        hucre.textContent =
            "görüntülenecek kayıt bulunamadı.";

        satir.appendChild(hucre);

        kayitListesi.appendChild(satir);
    }
}


// ID DEĞERİNE GÖRE KAYIT BULMA

function kayitBul(id) {

    let liste = veriler[aktifPanel];

    for (let i = 0; i < liste.length; i++) {

        if (liste[i].id === id) {

            return liste[i];
        }
    }

    return null;
}


// TARİF SEÇİM KUTUSU OLUŞTURMA

function tarifSecimiOlustur() {

    let secim = document.createElement("select");

    let bosSecenek =
        document.createElement("option");

    bosSecenek.value = "";
    bosSecenek.textContent = "tarif seç";

    secim.appendChild(bosSecenek);

    for (let i = 0; i < veriler.tarif.length; i++) {

        let tarif = veriler.tarif[i];

        let secenek =
            document.createElement("option");

        secenek.value = tarif.id;

        secenek.textContent = tarif.ad;

        secim.appendChild(secenek);
    }

    return secim;
}


// EKLEME VE DÜZENLEME FORMUNU AÇMA

function formuAc(id) {

    duzenlenenId = id;

    islemMesaji.textContent = "";

    formAlanlari.innerHTML = "";

    let kayit = null;

    if (id === null) {

        formBaslik.textContent = "yeni kayıt ekle";

    } else {

        formBaslik.textContent = "kaydı düzenle";

        kayit = kayitBul(id);
    }

    let alanlar = formTanimlari[aktifPanel];

    for (let i = 0; i < alanlar.length; i++) {

        let bilgi = alanlar[i];

        let grup = document.createElement("div");

        grup.className = "admin-form-group";

        let etiket = document.createElement("label");

        etiket.textContent = bilgi.etiket;

        etiket.htmlFor = "alan-" + bilgi.alan;

        let input;

        if (bilgi.tip === "textarea") {

            input = document.createElement("textarea");

        } else if (bilgi.tip === "tarif") {

            input = tarifSecimiOlustur();

        } else {

            input = document.createElement("input");

            input.type = bilgi.tip;
        }

        input.id = "alan-" + bilgi.alan;

        input.name = bilgi.alan;

        // Temel alanlar zorunludur.

        input.required =
            bilgi.alan === "ad" ||
            bilgi.alan === "tarih" ||
            bilgi.alan === "kategori" ||
            bilgi.alan === "mutfak" ||
            bilgi.alan === "tur";

        // Düzenleme sırasında eski değerleri göster.

        if (kayit !== null &&
            kayit[bilgi.alan] !== undefined) {

            input.value = kayit[bilgi.alan];
        }

        grup.appendChild(etiket);
        grup.appendChild(input);

        formAlanlari.appendChild(grup);
    }

    kayitForm.classList.remove("hidden");
}


// FORMU KAPATMA

function formuKapat() {

    kayitForm.classList.add("hidden");

    kayitForm.reset();

    duzenlenenId = null;
}


// YENİ ID OLUŞTURMA

function yeniIdOlustur() {

    let anahtar = "bebu_son_id_" + aktifPanel;

    let sonId = Number(
        localStorage.getItem(anahtar)
    ) || 0;

    let liste = veriler[aktifPanel];

    for (let i = 0; i < liste.length; i++) {

        if (liste[i].id > sonId) {

            sonId = liste[i].id;
        }
    }

    let yeniId = sonId + 1;

    localStorage.setItem(anahtar, yeniId);

    return yeniId;
}


// KAYIT EKLEME VE GÜNCELLEME

function kaydiKaydet(event) {

    event.preventDefault();

    let yeniVeri = {};

    let alanlar = formTanimlari[aktifPanel];

    for (let i = 0; i < alanlar.length; i++) {

        let bilgi = alanlar[i];

        let input = document.getElementById(
            "alan-" + bilgi.alan
        );

        let deger = input.value.trim();

        if (input.required && deger === "") {

            islemMesaji.textContent =
                "lütfen zorunlu alanları doldur.";

            return;
        }

        if (bilgi.tip === "tarif") {

            yeniVeri[bilgi.alan] =
                deger === "" ? null : Number(deger);

        } else {

            yeniVeri[bilgi.alan] = deger;
        }
    }

    // Günlük menüye özel kontroller

    if (aktifPanel === "menu") {

        yeniVeri.ad = yeniVeri.tarih + " menüsü";

        if (yeniVeri.kahvalti === null &&
            yeniVeri.ogle === null &&
            yeniVeri.aksam === null &&
            yeniVeri.ara === null) {

            islemMesaji.textContent =
                "en az bir tarif seçmelisin.";

            return;
        }

        for (let i = 0; i < veriler.menu.length; i++) {

            let menu = veriler.menu[i];

            if (menu.tarih === yeniVeri.tarih &&
                menu.id !== duzenlenenId) {

                islemMesaji.textContent =
                    "bu tarih için zaten bir menü bulunuyor.";

                return;
            }
        }
    }

    // Yeni kayıt ekleme

    if (duzenlenenId === null) {

        yeniVeri.id = yeniIdOlustur();

        veriler[aktifPanel].push(yeniVeri);

        islemMesaji.textContent =
            "örnek kayıt başarıyla eklendi.";

    } else {

        // Mevcut kaydı güncelleme

        yeniVeri.id = duzenlenenId;

        let liste = veriler[aktifPanel];

        for (let i = 0; i < liste.length; i++) {

            if (liste[i].id === duzenlenenId) {

                liste[i] = yeniVeri;

                break;
            }
        }

        islemMesaji.textContent =
            "örnek kayıt başarıyla güncellendi.";
    }

    verileriKaydet();

    formuKapat();

    kayitlariGoster();

    sayilariGuncelle();
}


// KAYIT SİLME

function kayitSil(id) {

    let kayit = kayitBul(id);

    if (kayit === null) {

        return;
    }

    // Bir menüde kullanılan tarif doğrudan silinemez.

    if (aktifPanel === "tarif") {

        for (let i = 0; i < veriler.menu.length; i++) {

            let menu = veriler.menu[i];

            if (menu.kahvalti === id ||
                menu.ogle === id ||
                menu.aksam === id ||
                menu.ara === id) {

                islemMesaji.textContent =
                    "bu tarif bir günlük menüde kullanılıyor. önce ilgili menüyü düzenle.";

                return;
            }
        }
    }

    let onay = confirm(
        kayit.ad + " kaydını silmek istediğine emin misin?"
    );

    if (!onay) {

        return;
    }

    let liste = veriler[aktifPanel];

    for (let i = 0; i < liste.length; i++) {

        if (liste[i].id === id) {

            liste.splice(i, 1);

            break;
        }
    }

    verileriKaydet();

    formuKapat();

    kayitlariGoster();

    sayilariGuncelle();

    islemMesaji.textContent =
        "örnek kayıt başarıyla silindi.";
}


// OLAY DİNLEYİCİLERİ

for (let i = 0; i < menuButonlari.length; i++) {

    menuButonlari[i].addEventListener("click", function() {

        let panel = this.getAttribute("data-panel");

        panelAc(panel);
    });
}

yeniKayit.addEventListener("click", function() {

    formuAc(null);
});

vazgec.addEventListener("click", formuKapat);

kayitForm.addEventListener("submit", kaydiKaydet);

kayitArama.addEventListener("input", kayitlariGoster);


// SAYFA İLK AÇILDIĞINDA

panelAc("genel");
