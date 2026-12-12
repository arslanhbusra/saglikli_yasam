# Web egzersizlerinin spor turleri

web_spor_turleri = {
    "yürüyüş": "yürüyüş",
    "bisiklet": "bisiklet",
    "squat": "vücut ağırlığı antrenmanı",
    "şınav": "vücut ağırlığı antrenmanı",
    "plank": "vücut ağırlığı antrenmanı",
    "yoga": "yoga",
    "pilates": "pilates",
    "yüzme": "yüzme"
}


# API egzersizlerinin spor turleri
# Anahtar olarak API kaynak ID'leri kullaniliyor.

api_spor_turleri = {
    9: "ağırlık antrenmanı",
    12: "kuvvet antrenmanı",
    20: "ağırlık antrenmanı",
    31: "ağırlık antrenmanı",
    41: "ağırlık antrenmanı",
    43: "ağırlık antrenmanı",
    46: "ağırlık antrenmanı",
    48: "ağırlık antrenmanı",
    50: "ağırlık antrenmanı",
    51: "ağırlık antrenmanı",
    56: "kuvvet antrenmanı",
    57: "vücut ağırlığı antrenmanı",
    71: "kuvvet antrenmanı",
    73: "ağırlık antrenmanı",
    75: "ağırlık antrenmanı",
    76: "ağırlık antrenmanı",
    79: "ağırlık antrenmanı",
    81: "ağırlık antrenmanı",
    82: "ağırlık antrenmanı",
    83: "ağırlık antrenmanı"
}


# API ekipman adlarini veritabanina eslestirme

ekipman_eslestirme = {
    "dambıl": "dambıl",
    "halter": "barbell",
    "kettlebell": "kettlebell",
    "egzersiz sehpası": "bench",
    "egzersiz matı": "mat"
}

# API kas gruplarini veritabanina eslestirme

kas_grubu_eslestirme = {
    "göğüs kasları": "göğüs",
    "omuz kasları": "omuz",
    "karın kasları": "karın",
    "kalça kasları": "kalça",
    "baldır kasları": "baldır",
    "ön uyluk kasları": "ön uyluk kasları",
    "arka uyluk kasları": "arka uyluk kasları",
    "dış oblik karın kası": "dış oblik karın kası",
    "trapez kası": "trapez kası",
    "triseps": "triseps",
    "biseps": "biseps",
    "geniş sırt kası": "geniş sırt kası",
    "ön serratus kası": "ön serratus kası",
    "soleus kası": "soleus kası"
}

# Dosya dogrudan calistirilirsa kontrol et

if __name__ == "__main__":
    print("Web egzersizi:", len(web_spor_turleri))
    print("API egzersizi:", len(api_spor_turleri))
    print("Ekipman eslestirmesi:", len(ekipman_eslestirme))

    bekleyen = 0

    for spor_turu in api_spor_turleri.values():
        if spor_turu is None:
            bekleyen += 1

    print("Inceleme bekleyen egzersiz:", bekleyen)
print("Kas grubu eslestirmesi:", len(kas_grubu_eslestirme))