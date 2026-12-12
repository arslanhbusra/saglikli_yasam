
// HTML ELEMANLARINI SEÇME

const girisTab = document.getElementById("giris-tab");
const kayitTab = document.getElementById("kayit-tab");

const girisForm = document.getElementById("giris-form");
const kayitForm = document.getElementById("kayit-form");

const formBaslik = document.getElementById("form-baslik");
const formAciklama = document.getElementById("form-aciklama");
const formMesaj = document.getElementById("form-mesaj");

const kayitaGec = document.getElementById("kayita-gec");
const giriseGec = document.getElementById("girise-gec");


// GİRİŞ ALANLARI

const girisEmail = document.getElementById("giris-email");
const girisSifre = document.getElementById("giris-sifre");

const girisSifreGoster =
    document.getElementById("giris-sifre-goster");


// KAYIT ALANLARI

const kayitAd = document.getElementById("kayit-ad");
const kayitEmail = document.getElementById("kayit-email");
const kayitSifre = document.getElementById("kayit-sifre");

const sifreTekrar =
    document.getElementById("sifre-tekrar");

const kayitSifreGoster =
    document.getElementById("kayit-sifre-goster");


// FORM MESAJINI TEMİZLEME

function mesajTemizle() {

    formMesaj.textContent = "";

    formMesaj.className = "form-message";
}


// FORM MESAJI GÖSTERME

function mesajGoster(mesaj, tur) {

    formMesaj.textContent = mesaj;

    formMesaj.className = "form-message " + tur;
}


// GİRİŞ FORMUNU AÇMA

function girisFormunuAc() {

    girisForm.classList.remove("hidden");
    kayitForm.classList.add("hidden");

    girisTab.classList.add("active");
    kayitTab.classList.remove("active");

    formBaslik.textContent =
        "yeniden hoş geldin.";

    formAciklama.textContent =
        "sağlıklı yaşam yolculuğuna devam et.";

    mesajTemizle();
}


// KAYIT FORMUNU AÇMA

function kayitFormunuAc() {

    kayitForm.classList.remove("hidden");
    girisForm.classList.add("hidden");

    kayitTab.classList.add("active");
    girisTab.classList.remove("active");

    formBaslik.textContent =
        "bebu'ya hoş geldin.";

    formAciklama.textContent =
        "yeni lezzetler ve alışkanlıklar keşfet.";

    mesajTemizle();
}


// ŞİFRE GÖSTERME VE GİZLEME

function sifreGosterGizle(input, buton) {

    if (input.type === "password") {

        input.type = "text";

        buton.textContent = "gizle";

    } else {

        input.type = "password";

        buton.textContent = "göster";
    }
}


// GİRİŞ FORMUNU KONTROL ETME


// GİRİŞ FORMUNU KONTROL ETME

async function girisYap(event) {

    event.preventDefault();

    mesajTemizle();

    let email = girisEmail.value.trim();

    let sifre = girisSifre.value;

    // Boş alan kontrolü

    if (email === "" || sifre === "") {

        mesajGoster(
            "lütfen tüm alanları doldur.",
            "error"
        );

        return;
    }

    // E-posta kontrolü

    if (!girisEmail.checkValidity()) {

        mesajGoster(
            "lütfen geçerli bir e-posta adresi gir.",
            "error"
        );

        return;
    }

    // Şifre uzunluğu kontrolü

    if (sifre.length < 8) {

        mesajGoster(
            "şifren en az 8 karakter olmalıdır.",
            "error"
        );

        return;
    }

    
// Flask API ile giriş yapma

try {

    const cevap = await fetch("/api/giris", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            email: email,
            sifre: sifre
        })
    });

    const sonuc = await cevap.json();

    if (cevap.ok) {

        if (sonuc.kullanici_turu === "yonetici") {
            window.location.href = "/admin.html";
        } else {
            window.location.href = "/profil.html";
        }

    } else {

        mesajGoster(sonuc.mesaj, "error");

    }

} catch (hata) {

    mesajGoster(
        "sunucuya bağlanılamadı.",
        "error"
    );

}

girisSifre.value = "";

}

async function kayitOl(event) {

    event.preventDefault();
    mesajTemizle();

    let ad = kayitAd.value.trim();
    let email = kayitEmail.value.trim();
    let sifre = kayitSifre.value;
    let tekrar = sifreTekrar.value;

    // Bos alan kontrolu
    if (ad === "" || email === "" ||
        sifre === "" || tekrar === "") {

        mesajGoster("lütfen tüm alanları doldur.", "error");
        return;
    }

    // E-posta kontrolu
    if (!kayitEmail.checkValidity()) {
        mesajGoster("geçerli bir e-posta adresi gir.", "error");
        return;
    }

    // Sifre uzunlugu kontrolu
    if (sifre.length < 8) {
        mesajGoster("şifren en az 8 karakter olmalıdır.", "error");
        return;
    }

    // Sifrelerin eslesme kontrolu
    if (sifre !== tekrar) {
        mesajGoster("şifreler birbiriyle eşleşmiyor.", "error");
        return;
    }

    // Ad ve soyadi ayirma
    let kelimeler = ad.split(/\s+/);

    if (kelimeler.length < 2) {
        mesajGoster("lütfen adını ve soyadını gir.", "error");
        return;
    }

    let soyad = kelimeler.pop();
    ad = kelimeler.join(" ");

    // Flask API ile kayit
    try {

        const cevap = await fetch("/api/kayit", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                ad: ad,
                soyad: soyad,
                email: email,
                sifre: sifre
            })
        });

        const sonuc = await cevap.json();

        if (cevap.ok) {

            kayitForm.reset();
            girisFormunuAc();
            girisEmail.value = email;

            mesajGoster(
                "kayıt başarılı. giriş yapabilirsin.",
                "success"
            );

        } else {
            mesajGoster(sonuc.mesaj, "error");
        }

    } catch (hata) {
        mesajGoster("sunucuya bağlanılamadı.", "error");
    }

    kayitSifre.value = "";
    sifreTekrar.value = "";
}

// SEKME OLAY DİNLEYİCİLERİ

girisTab.addEventListener(
    "click", girisFormunuAc
);

kayitTab.addEventListener(
    "click", kayitFormunuAc
);

kayitaGec.addEventListener(
    "click", kayitFormunuAc
);

giriseGec.addEventListener(
    "click", girisFormunuAc
);


// ŞİFRE GÖSTERME OLAYLARI

girisSifreGoster.addEventListener("click", function() {

    sifreGosterGizle(
        girisSifre,
        girisSifreGoster
    );

});

kayitSifreGoster.addEventListener("click", function() {

    sifreGosterGizle(
        kayitSifre,
        kayitSifreGoster
    );

});


// FORM GÖNDERME OLAYLARI

girisForm.addEventListener(
    "submit", girisYap
);

kayitForm.addEventListener(
    "submit", kayitOl
);


// SAYFA İLK AÇILDIĞINDA

girisFormunuAc();
