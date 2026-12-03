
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

function girisYap(event) {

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

    // Veritabanı bağlantısı kontrolü

    mesajGoster(
        "henüz veritabanı bağlantısı kurulmadığı için giriş yapılamıyor.",
        "info"
    );

    girisSifre.value = "";
}



// KAYIT FORMUNU KONTROL ETME


function kayitOl(event) {

    event.preventDefault();

    mesajTemizle();

    let ad = kayitAd.value.trim();

    let email = kayitEmail.value.trim();

    let sifre = kayitSifre.value;

    let tekrar = sifreTekrar.value;

    // Boş alan kontrolü

    if (ad === "" ||
        email === "" ||
        sifre === "" ||
        tekrar === "") {

        mesajGoster(
            "lütfen tüm alanları doldur.",
            "error"
        );

        return;
    }

    // E-posta kontrolü

    if (!kayitEmail.checkValidity()) {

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

    // Şifrelerin eşleşme kontrolü

    if (sifre !== tekrar) {

        mesajGoster(
            "girdiğin şifreler birbiriyle eşleşmiyor.",
            "error"
        );

        return;
    }

    mesajGoster(
        "form doğrulandı. kayıt işlemi için veritabanı bağlantısı gereklidir.",
        "info"
    );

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
