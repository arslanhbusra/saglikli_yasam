
// TARAYICIDAN FAVORİLERİ ALMA

function favorileriGetir() {

    let kayitliFavoriler =
        localStorage.getItem("bebu_favoriler");

    if (kayitliFavoriler === null) {

        return [];
    }

    return JSON.parse(kayitliFavoriler);
}


// FAVORİLERİ KAYDETME

function favorileriKaydet(favoriler) {

    localStorage.setItem(
        "bebu_favoriler",
        JSON.stringify(favoriler)
    );
}


// TARİF FAVORİLERDE VAR MI?

function favoriMi(tarifId) {

    let favoriler = favorileriGetir();

    return favoriler.includes(tarifId);
}


// FAVORİ EKLEME VE KALDIRMA

function favoriDegistir(tarifId) {

    let favoriler = favorileriGetir();

    if (favoriler.includes(tarifId)) {

        let indeks = favoriler.indexOf(tarifId);

        favoriler.splice(indeks, 1);

    } else {

        favoriler.push(tarifId);
    }

    favorileriKaydet(favoriler);

    favoriButonlariniGuncelle();
}


// FAVORİ BUTONU OLUŞTURMA

function favoriButonuOlustur(tarifId) {

    let kalp = "♡";

    if (favoriMi(tarifId)) {

        kalp = "♥";
    }

    return `
        <button type="button"
                class="favorite-button"
                data-tarif-id="${tarifId}"
                aria-label="favori durumunu değiştir"
                aria-pressed="${favoriMi(tarifId)}"
                onclick="favoriDegistir(${tarifId})">

            ${kalp}

        </button>
    `;
}


// FAVORİ BUTONLARINI GÜNCELLEME

function favoriButonlariniGuncelle() {

    let butonlar =
        document.querySelectorAll(".favorite-button");

    for (let i = 0; i < butonlar.length; i++) {

        let buton = butonlar[i];

        let tarifId = Number(
            buton.getAttribute("data-tarif-id")
        );

        if (favoriMi(tarifId)) {

            buton.textContent = "♥";

            buton.classList.add("selected");

            buton.setAttribute("aria-pressed", "true");

        } else {

            buton.textContent = "♡";

            buton.classList.remove("selected");

            buton.setAttribute("aria-pressed", "false");
        }
    }
}
