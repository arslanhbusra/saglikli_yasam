
// ÖRNEK TARİF BİLGİLERİ

const profilTarifleri = [
    {
        tarif_id: 1,
        ad: "mercimek çorbası",
        kategori: "çorba",
        mutfak: "türk",
        emoji: "🥣",
        renk: "card-yellow"
    },
    {
        tarif_id: 2,
        ad: "akdeniz salatası",
        kategori: "salata",
        mutfak: "akdeniz",
        emoji: "🥗",
        renk: "card-green"
    },
    {
        tarif_id: 3,
        ad: "meyveli yulaf",
        kategori: "kahvaltı",
        mutfak: "dünya",
        emoji: "🍓",
        renk: "card-beige"
    },
    {
        tarif_id: 4,
        ad: "sebzeli makarna",
        kategori: "ana yemek",
        mutfak: "italyan",
        emoji: "🍝",
        renk: "card-blue"
    },
    {
        tarif_id: 5,
        ad: "nohut salatası",
        kategori: "salata",
        mutfak: "akdeniz",
        emoji: "🌿",
        renk: "card-eucalyptus"
    },
    {
        tarif_id: 6,
        ad: "muzlu pankek",
        kategori: "kahvaltı",
        mutfak: "dünya",
        emoji: "🥞",
        renk: "card-yellow"
    }
];


// HTML ELEMANLARINI SEÇME

const favoriListesi =
    document.getElementById("favori-listesi");

const favoriSayisi =
    document.getElementById("favori-sayisi");

const bosFavoriler =
    document.getElementById("bos-favoriler");


// FAVORİLERİ EKRANDA GÖSTERME

function favorileriGoster() {

    let favoriler = favorileriGetir();

    favoriListesi.innerHTML = "";

    let toplamFavori = 0;

    for (let i = 0; i < profilTarifleri.length; i++) {

        let tarif = profilTarifleri[i];

        if (favoriler.includes(tarif.tarif_id)) {

            toplamFavori++;

            favoriListesi.innerHTML += `
                <article class="favorite-card ${tarif.renk}">

                    <div class="card-top">

                        <span class="favorite-icon">
                            ${tarif.emoji}
                        </span>

                        <button type="button"
                                class="favorite-button selected"
                                aria-label="favorilerden kaldır"
                                onclick="favoridenKaldir(${tarif.tarif_id})">

                            ♥

                        </button>

                    </div>

                    <p class="favorite-info">
                        ${tarif.kategori} · ${tarif.mutfak}
                    </p>

                    <h3>${tarif.ad}</h3>

                    <a href="tarif_detay.html?id=${tarif.tarif_id}"
                       class="favorite-detail-button">

                        tarifi incele →

                    </a>

                    <button type="button"
                            class="remove-favorite"
                            onclick="favoridenKaldir(${tarif.tarif_id})">

                        favorilerden kaldır

                    </button>

                </article>
            `;
        }
    }

    favoriSayisi.textContent = toplamFavori;

    // Hiç favori tarif yoksa

    if (toplamFavori === 0) {

        bosFavoriler.classList.remove("hidden");

    } else {

        bosFavoriler.classList.add("hidden");
    }
}


// FAVORİLERDEN TARİF KALDIRMA

function favoridenKaldir(tarifId) {

    if (favoriMi(tarifId)) {

        favoriDegistir(tarifId);
    }

    favorileriGoster();
}


// SAYFA İLK AÇILDIĞINDA

favorileriGoster();


// SAYFAYA GERİ DÖNÜLDÜĞÜNDE

window.addEventListener(
    "pageshow", favorileriGoster
);
