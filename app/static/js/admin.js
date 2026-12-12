
// Tarifler yalnızca PostgreSQL üzerinden yüklenir.
let veriler = { tarif: [] };
let tariflerYuklendi = false;

// TARIFLERI VERITABANINDAN ALMA

async function tarifleriYukle() {

    try {
        const cevap = await fetch("/api/tarifler");

        if (!cevap.ok) {
            throw new Error("Tarifler alinamadi.");
        }

        const sonuc = await cevap.json();

        veriler.tarif = [];

        for (let tarif of sonuc.tarifler) {
            veriler.tarif.push({
                id: tarif.tarif_id,
                ad: tarif.tarif_adi,
                kategori: tarif.kategori || "-",
                mutfak: tarif.mutfak || "-",
                beslenme: tarif.beslenme_turleri.join(", ")
            });
        }

        tariflerYuklendi = true;
        sayilariGuncelle();

        if (aktifPanel === "tarif") {
            kayitlariGoster();
        }

    } catch (hata) {
        tariflerYuklendi = false;
        veriler.tarif = [];
        document.getElementById("tarif-sayisi").textContent = "-";

        if (aktifPanel === "tarif") {
            kayitlariGoster();
            islemMesaji.textContent = "Tarifler veritabanindan alinamadi.";
        }
    }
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
        { alan: "tarif_adi", etiket: "tarif adı", tip: "text" },
        { alan: "kategori_id", etiket: "yemek kategorisi", tip: "kategori" },
        { alan: "mutfak_id", etiket: "mutfak", tip: "mutfak" },
        { alan: "yapilis", etiket: "hazırlanışı", tip: "textarea" },
        { alan: "gorsel_url", etiket: "görsel adresi", tip: "url" }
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
        tariflerYuklendi ? veriler.tarif.length : "-";

}


// PANEL DEĞİŞTİRME

function panelAc(panel) {

    aktifPanel = panel;

    // Tarif ekleme artik gercek API ile yapiliyor.
    yeniKayit.disabled = false;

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

    } else if (panel !== "tarif") {

        bekleyenPanel.classList.remove("hidden");

        bekleyenBaslik.textContent =
            panelBasliklari[panel];

    } else {

        yonetimPanel.classList.remove("hidden");

        kayitlariGoster();
    }

    if (panel === "genel" || panel === "tarif") {
        tarifleriYukle();
    }
}


// TABLODA GÖSTERİLECEK BİLGİ

function kayitBilgisi(kayit) {
    return kayit.kategori + " · " + kayit.mutfak;
}


// TABLO HÜCRESİ OLUŞTURMA

function hucreEkle(satir, metin) {

    let hucre = document.createElement("td");

    hucre.textContent = metin;

    satir.appendChild(hucre);
}


// KAYITLARI EKRANDA GÖSTERME

function kayitlariGoster() {

    if (aktifPanel !== "tarif") return;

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

            kayitSil(kayit.id, silButonu);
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


// EKLEME VE DÜZENLEME FORMUNU AÇMA

async function formuAc(id) {

    if (aktifPanel !== "tarif") return;

    let secenekler = null;
    let kayit = null;

    if (aktifPanel === "tarif") {

        if (yeniKayit.disabled || kayitForm.querySelector('button[type="submit"]').disabled) return;

        yeniKayit.disabled = true;
        formuKapat();
        islemMesaji.textContent = "Seçenekler yükleniyor...";

        try {
            const cevap = await fetch("/api/tarifler/filtre-secenekleri");
            if (!cevap.ok) throw new Error("Seçenekler alınamadı.");
            secenekler = await cevap.json();

            if (id !== null) {
                const detayCevap = await fetch("/api/tarifler/" + id);
                if (!detayCevap.ok) throw new Error("Tarif bilgileri alınamadı.");
                const detay = await detayCevap.json();

                // Detay API'sindeki adlardan gercek kategori ve mutfak ID'lerini bul.
                const kategori = secenekler.kategoriler.find(k => k.kategori_adi === detay.kategori);
                const mutfak = secenekler.mutfaklar.find(m => m.ad === detay.mutfak);

                if (!kategori || (detay.mutfak && !mutfak)) {
                    throw new Error("Tarifin kategori veya mutfak bilgisi eşleştirilemedi.");
                }

                kayit = {
                    tarif_adi: detay.tarif_adi,
                    kategori_id: kategori.kategori_id,
                    mutfak_id: mutfak ? mutfak.mutfak_id : "",
                    yapilis: detay.yapilis,
                    gorsel_url: detay.gorsel_url || ""
                };
            }
        } catch (hata) {
            if (aktifPanel === "tarif") {
                islemMesaji.textContent = hata.message;
            }
            return;
        } finally {
            yeniKayit.disabled = false;
        }

        if (aktifPanel !== "tarif") return;
    }

    duzenlenenId = id;

    islemMesaji.textContent = "";

    formAlanlari.innerHTML = "";

    if (id === null) {

        formBaslik.textContent = "yeni kayıt ekle";

    } else {

        formBaslik.textContent = "kaydı düzenle";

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

        } else if (bilgi.tip === "kategori" || bilgi.tip === "mutfak") {

            input = document.createElement("select");
            let bosSecenek = document.createElement("option");
            bosSecenek.value = "";
            bosSecenek.textContent = bilgi.tip === "kategori"
                ? "kategori seç" : "mutfak seç (isteğe bağlı)";
            input.appendChild(bosSecenek);

            let liste = bilgi.tip === "kategori"
                ? secenekler.kategoriler : secenekler.mutfaklar;

            for (let kayit of liste) {
                let secenek = document.createElement("option");
                secenek.value = bilgi.tip === "kategori"
                    ? kayit.kategori_id : kayit.mutfak_id;
                secenek.textContent = bilgi.tip === "kategori"
                    ? kayit.kategori_adi : kayit.ad;
                input.appendChild(secenek);
            }

        } else {

            input = document.createElement("input");

            input.type = bilgi.tip;
        }

        input.id = "alan-" + bilgi.alan;

        input.name = bilgi.alan;

        // Temel alanlar zorunludur.

        input.required =
            bilgi.alan === "tarif_adi" ||
            bilgi.alan === "kategori_id" ||
            bilgi.alan === "yapilis";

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


// POSTGRESQL'E TARIF EKLEME VE GUNCELLEME

async function tarifiKaydet(yeniVeri) {

    const kaydetButonu = kayitForm.querySelector('button[type="submit"]');
    if (kaydetButonu.disabled) return;

    const id = duzenlenenId;
    const adres = id === null ? "/api/admin/tarifler" : "/api/admin/tarifler/" + id;
    const metot = id === null ? "POST" : "PUT";
    kaydetButonu.disabled = true;
    islemMesaji.textContent = "Tarif kaydediliyor...";

    try {
        const oturum = await fetch("/api/oturum");
        if (!oturum.ok) {
            islemMesaji.textContent = "Oturum doğrulanamadı. Tekrar giriş yapınız.";
            return;
        }
        const kullanici = await oturum.json();
        if (kullanici.kullanici_turu !== "yonetici" || !kullanici.csrf_token) {
            islemMesaji.textContent = "Yönetici oturumu doğrulanamadı.";
            return;
        }

        const cevap = await fetch(adres, {
            method: metot,
            headers: {
                "Content-Type": "application/json",
                "X-CSRF-Token": kullanici.csrf_token
            },
            body: JSON.stringify({
                tarif_adi: yeniVeri.tarif_adi,
                kategori_id: Number(yeniVeri.kategori_id),
                mutfak_id: yeniVeri.mutfak_id === "" ? null : Number(yeniVeri.mutfak_id),
                yapilis: yeniVeri.yapilis,
                gorsel_url: yeniVeri.gorsel_url || null
            })
        });
        const sonuc = await cevap.json();

        if (!cevap.ok) {
            islemMesaji.textContent = sonuc.mesaj || "Tarif kaydedilemedi.";
            return;
        }

        if (aktifPanel === "tarif") {
            formuKapat();
            kayitArama.value = "";
            islemMesaji.textContent = sonuc.mesaj;
        }
        await tarifleriYukle();

    } catch (hata) {
        islemMesaji.textContent = "Sunucuya bağlanılamadı. Listeyi kontrol ediniz.";
    } finally {
        kaydetButonu.disabled = false;
    }
}


// KAYIT EKLEME VE GÜNCELLEME

function kaydiKaydet(event) {

    event.preventDefault();

    if (aktifPanel !== "tarif") return;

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

        yeniVeri[bilgi.alan] = deger;
    }

    tarifiKaydet(yeniVeri);
}


// POSTGRESQL'DEN TARIF SILME

async function tarifiSil(id, buton) {

    if (buton.disabled) return;
    buton.disabled = true;
    islemMesaji.textContent = "Tarif siliniyor...";

    try {
        const oturum = await fetch("/api/oturum");
        if (!oturum.ok) {
            islemMesaji.textContent = "Oturum doğrulanamadı. Tekrar giriş yapınız.";
            return;
        }

        const kullanici = await oturum.json();
        if (kullanici.kullanici_turu !== "yonetici" || !kullanici.csrf_token) {
            islemMesaji.textContent = "Yönetici oturumu doğrulanamadı.";
            return;
        }

        const cevap = await fetch("/api/admin/tarifler/" + id, {
            method: "DELETE",
            headers: {
                "X-CSRF-Token": kullanici.csrf_token
            }
        });
        const sonuc = await cevap.json();

        if (!cevap.ok) {
            islemMesaji.textContent = sonuc.mesaj || "Tarif silinemedi.";
            return;
        }

        if (aktifPanel === "tarif") {
            formuKapat();
            kayitArama.value = "";
            islemMesaji.textContent = sonuc.mesaj;
        }
        await tarifleriYukle();

    } catch (hata) {
        islemMesaji.textContent = "Sunucuya bağlanılamadı. Listeyi kontrol ediniz.";
    } finally {
        buton.disabled = false;
    }
}


// KAYIT SİLME

function kayitSil(id, buton) {

    if (aktifPanel !== "tarif") return;

    let kayit = kayitBul(id);

    if (kayit === null) {

        return;
    }

    let onay = confirm(
        kayit.ad + " kaydını silmek istediğine emin misin?"
    );

    if (!onay) {

        return;
    }

    // Menü ilişkisi kontrolü Flask API'sinde yapılır.
    tarifiSil(id, buton);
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
