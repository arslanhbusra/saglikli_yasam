
import json
from pathlib import Path


klasor = Path(__file__).parent


# JSON dosyasini oku
def json_oku(dosya_adi):

    with open(klasor / dosya_adi, encoding="utf-8") as dosya:
        return json.load(dosya)


# Malzeme listelerine gore hazirlanan ozgun tarif metinleri
yapilis_metni = {

    "52771": [
        "Makarnayı tuzlu suda haşla ve suyunu süz.",
        "Zeytinyağında doğranmış sarımsağı hafifçe kavur.",
        "Domatesi, pul biberi ve baharatları ekleyerek sosu pişir.",
        "Makarnayı sosla karıştır.",
        "Fesleğen ve rendelenmiş peynir ile servis et."
    ],

    "53491": [
        "Domatesi, salatalığı ve yeşil biberi doğra.",
        "Kırmızı soğanı ince şekilde dilimle.",
        "Sebzeleri geniş bir kasede birleştir.",
        "Zeytinyağı ve tuz ekleyerek karıştır.",
        "Üzerine feta peyniri ve maydanoz ekle."
    ],

    "53467": [
        "Patatesleri doğrayarak yumuşayana kadar haşla.",
        "Taze fasulyeleri ayrı bir tencerede pişir.",
        "Yumurtaları katı kıvamda haşla ve dilimle.",
        "Bacon ve soğanı tavada tamamen pişir.",
        "Zeytinyağı, sirke, hardal ve baharatlarla sos hazırla.",
        "Malzemeleri sosla birleştir ve maydanoz ekle."
    ],

    "52854": [
        "Un, yumurta, süt ve tuzu pürüzsüz olana kadar karıştır.",
        "Tavayı ayçiçek yağı ile hafifçe yağla.",
        "Karışımdan ince bir tabaka olacak şekilde tavaya dök.",
        "Her iki tarafını da tamamen pişir.",
        "Meyveler, şeker ve isteğe bağlı limon ile servis et."
    ],

    "53080": [
        "Karabuğday unu, un, tuz ve mayayı karıştır.",
        "Ilık sütü, yumurtayı ve eritilmiş tereyağını ekle.",
        "Karışımı homojen hale getir ve mayalanmaya bırak.",
        "Tavaya küçük porsiyonlar halinde dök.",
        "Her iki tarafını da tamamen pişir."
    ],

    "52855": [
        "Muzu bir kasede ez.",
        "Yumurta, kabartma tozu ve vanilya özütünü ekle.",
        "Karışımı iyice çırp.",
        "Az miktarda yağ ile tavayı yağla.",
        "Karışımı küçük porsiyonlar halinde tamamen pişir.",
        "Pekan cevizi ve ahududu ile servis et."
    ]
}


# Kaynak dosyalarini oku
tarifler = json_oku("tarifler_duzenlenmis.json")

kaynaklar = json_oku("tarif_kaynak_bilgileri.json")


# Kaynaklari ID degerine gore eslestir
kaynak_sozlugu = {}

for kaynak in kaynaklar:

    kaynak_id = str(kaynak["kaynak_id"])

    if kaynak_id in kaynak_sozlugu:
        raise ValueError("Tekrarlanan kaynak ID.")

    kaynak_sozlugu[kaynak_id] = kaynak


hazir_tarifler = []
bekleyen_tarifler = []

print("\nAPI TARIF DUZENLEME")
print("=" * 60)


for tarif in tarifler:

    kaynak_id = str(tarif["kaynak_id"])

    if kaynak_id not in yapilis_metni:

        bekleyen_tarifler.append(tarif)
        continue

    if tarif.get("kontrol_durumu") == "aktarim_bekliyor":

        raise ValueError("Bekletilen tarif secilmis.")

    kaynak = kaynak_sozlugu.get(kaynak_id)

    if kaynak is None:
        raise ValueError("Kaynak bilgisi bulunamadi.")

    yeni_tarif = tarif.copy()

    # Mevcut yapilis alaninin veri tipini koru
    if isinstance(tarif["yapilis"], list):

        yeni_tarif["yapilis"] = yapilis_metni[kaynak_id]

    elif isinstance(tarif["yapilis"], str):

        yeni_tarif["yapilis"] = "\n".join(
            yapilis_metni[kaynak_id]
        )

    else:

        raise ValueError("Bilinmeyen yapilis veri tipi.")

    # Kaynak bilgilerini koru
    yeni_tarif["kaynak_url"] = kaynak["kaynak_url"]

    yeni_tarif["orijinal_kaynak"] = kaynak.get(
        "orijinal_kaynak"
    )

    # Dogrulanmamis lisans ve yazar bilgisi ekleme
    yeni_tarif["lisans"] = None
    yeni_tarif["yazar"] = None

    # Kullanim hakki dogrulanmayan gorseli aktarma
    yeni_tarif["gorsel_url"] = None

    # Yeni durum bilgileri
    yeni_tarif["kontrol_durumu"] = "ozgun_metin_hazir"

    yeni_tarif["degisiklik"] = (
        "API malzeme verileri kullanilarak "
        "ozgun yapilis metni hazirlandi."
    )

    hazir_tarifler.append(yeni_tarif)

    print(tarif["tarif_adi"], "-> HAZIRLANDI")


# Beklenen tarif sayisini kontrol et
if len(hazir_tarifler) != 6:

    raise ValueError("Beklenen tarif sayisi 6.")


# Yeni JSON dosyasina kaydet
with open(
    klasor / "tarifler_test_adaylari.json",
    "w",
    encoding="utf-8"
) as dosya:

    json.dump(
        hazir_tarifler,
        dosya,
        ensure_ascii=False,
        indent=4
    )


malzeme_sayisi = 0

for tarif in hazir_tarifler:

    malzeme_sayisi += len(tarif["malzemeler"])


print("\nGENEL SONUC")
print("=" * 60)

print("Toplam tarif:", len(tarifler))
print("Ozgun metni hazirlanan:", len(hazir_tarifler))
print("Bekleyen tarif:", len(bekleyen_tarifler))
print("Malzeme iliskisi:", malzeme_sayisi)

print("Olusturulan dosya: tarifler_test_adaylari.json")
print("Mevcut dosyalar degistirilmedi.")
print("Veritabaninda degisiklik yapilmadi.")
