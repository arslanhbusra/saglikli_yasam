// ÖĞÜN BİLGİLERİ
const ogunler = [
    { ad: "kahvaltı", emoji: "☀️", renk: "breakfast", aciklama: "güne lezzetli bir başlangıç." },
    { ad: "öğle yemeği", emoji: "🥗", renk: "lunch", aciklama: "günün ortasına lezzetli bir fikir." },
    { ad: "ara öğün", emoji: "🍎", renk: "snack", aciklama: "gün içerisinde keyifle tüketilebilecek bir seçenek." },
    { ad: "akşam yemeği", emoji: "🍽️", renk: "dinner", aciklama: "akşam sofraları için bir öneri." }
];

const tarih = document.getElementById("tarih");
const gun = document.getElementById("gun");
const menuListesi = document.getElementById("menu-listesi");
const oncekiGun = document.getElementById("onceki-gun");
const sonrakiGun = document.getElementById("sonraki-gun");
const buguneDon = document.getElementById("bugune-don");

// Türkiye tarihini kullan; UTC nedeniyle gün kayması olmasın.
function bugununTarihi() {
    const parcalar = new Intl.DateTimeFormat("en-GB", {
        timeZone: "Europe/Istanbul", year: "numeric",
        month: "2-digit", day: "2-digit"
    }).format(new Date()).split("/");
    return new Date(Number(parcalar[2]), Number(parcalar[1]) - 1, Number(parcalar[0]), 12);
}

let secilenTarih = bugununTarihi();
let istekNo = 0;

function tarihMetni() {
    const yil = secilenTarih.getFullYear();
    const ay = String(secilenTarih.getMonth() + 1).padStart(2, "0");
    const gun = String(secilenTarih.getDate()).padStart(2, "0");
    return yil + "-" + ay + "-" + gun;
}

// Karttaki metinleri güvenli biçimde oluştur.
function elemanEkle(ust, etiket, metin, sinif) {
    const eleman = document.createElement(etiket);
    eleman.textContent = metin;
    if (sinif) eleman.className = sinif;
    ust.appendChild(eleman);
    return eleman;
}

// PostgreSQL fonksiyonunun sonucunu Flask API üzerinden al.
async function menuyuGoster() {
    const suAnkiIstek = ++istekNo;
    tarih.textContent = secilenTarih.toLocaleDateString("tr-TR", {
        day: "numeric", month: "long", year: "numeric"
    }).toLocaleLowerCase("tr");
    gun.textContent = secilenTarih.toLocaleDateString("tr-TR", {
        weekday: "long"
    }).toLocaleLowerCase("tr");
    menuListesi.textContent = "Menü yükleniyor...";

    try {
        const cevap = await fetch("/api/gunun-menusu?tarih=" + tarihMetni());
        const sonuc = await cevap.json();
        // Hızlı tarih değişiminde eski yanıtı gösterme.
        if (suAnkiIstek !== istekNo) return;
        if (!cevap.ok) {
            menuListesi.textContent = sonuc.mesaj || "Menü getirilemedi.";
            return;
        }
        menuListesi.textContent = "";
        if (!sonuc.menu_var) {
            const uyari = elemanEkle(menuListesi, "p", "Bu tarih için günlük menü oluşturulmamış.");
            uyari.style.gridColumn = "1 / -1";
            uyari.style.textAlign = "center";
        }

        for (let ogun of ogunler) {
            const kayit = sonuc.ogunler.find(function (veri) {
                return veri.ogun_adi.trim().toLocaleLowerCase("tr") === ogun.ad;
            });
            const tarifler = kayit ? kayit.tarifler : [];
            const kart = elemanEkle(menuListesi, "div", "", "meal-card " + ogun.renk);
            elemanEkle(kart, "span", ogun.emoji, "meal-icon");
            elemanEkle(kart, "p", ogun.ad, "meal-type");
            if (tarifler.length === 0) {
                elemanEkle(kart, "h3", "Henüz tarif eklenmemiş.");
                const link = elemanEkle(kart, "a", "tarifleri keşfet →", "meal-button");
                link.href = "tarifler.html";
            } else {
                for (let tarif of tarifler) {
                    elemanEkle(kart, "h3", tarif.tarif_adi);
                    const link = elemanEkle(kart, "a", "tarifi incele →", "meal-button");
                    link.href = "tarif_detay.html?id=" + encodeURIComponent(tarif.tarif_id);
                }
            }
            elemanEkle(kart, "p", ogun.aciklama);
        }
    } catch (hata) {
        if (suAnkiIstek === istekNo) {
            menuListesi.textContent = "Menü yüklenemedi. Lütfen tekrar deneyin.";
        }
    }
}

function oncekiGuneGec() {
    secilenTarih.setDate(secilenTarih.getDate() - 1);
    menuyuGoster();
}

function sonrakiGuneGec() {
    secilenTarih.setDate(secilenTarih.getDate() + 1);
    menuyuGoster();
}

function bugununMenusuneDon() {
    secilenTarih = bugununTarihi();
    menuyuGoster();
}

oncekiGun.addEventListener("click", oncekiGuneGec);
sonrakiGun.addEventListener("click", sonrakiGuneGec);
buguneDon.addEventListener("click", bugununMenusuneDon);
menuyuGoster();
