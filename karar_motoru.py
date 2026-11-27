# ============================
# IMPLANTWISE
# KARAR DESTEK MOTORU (KDM)
# ============================

import implant_boyut_modulu
import protetik_modulu


def hasta_risk_hesapla(yas, kemik_tipi, sigara_durumu, diyabet_durumu, agiz_hijyeni):
    """
    Excel tablosundaki ITI-01 .. ITI-13 kurallarına göre toplam risk puanını
    ve tetiklenen klinik uyarıları hesaplar.
    """
    risk_puani = 0
    uyarilar = []

    # Kemik tipi kontrolü (ITI-01 .. ITI-04)
    if kemik_tipi == "D1":
        risk_puani += 1
        uyarilar.append("D1 kemik: Aşırı ısınma riski, bol serum (irrigasyon) ile çalışılmalı.")
    elif kemik_tipi == "D2":
        risk_puani += 0
    elif kemik_tipi == "D3":
        risk_puani += 2
        uyarilar.append("D3 kemik: Primer stabilite için kondansasyon veya geniş çap düşünülmeli.")
    elif kemik_tipi == "D4":
        risk_puani += 3
        uyarilar.append("D4 kemik: Düşük primer stabilite riski, iyileşme süresi uzatılmalı.")

    # Sigara kontrolü (ITI-05 .. ITI-07)
    if sigara_durumu == "AZ":       # < 10 adet/gün
        risk_puani += 2
        uyarilar.append("Sigara (<10/gün): Marjinal kemik kaybı riskinde orta düzey artış.")
    elif sigara_durumu == "YOGUN":  # >= 10 adet/gün
        risk_puani += 4
        uyarilar.append("Yoğun sigara (>=10/gün): Yüksek osseointegrasyon başarısızlığı riski.")

    # Sistemik durum / Diyabet kontrolü (ITI-08 .. ITI-09)
    if diyabet_durumu == "KONTROLSUZ":  # HbA1c >= %8
        risk_puani += 4
        uyarilar.append("Kontrolsüz diyabet (HbA1c >= %8): Yara iyileşmesinde ciddi gecikme ve enfeksiyon riski.")

    # Yaş kontrolü (ITI-10 .. ITI-11)
    if yas >= 65:
        risk_puani += 1
        uyarilar.append("Yaş >= 65: Kemik rejenerasyon hızında hafif azalma olabilir.")

    # Ağız hijyeni kontrolü (ITI-12 .. ITI-13)
    if agiz_hijyeni == "YETERSIZ":
        risk_puani += 3
        uyarilar.append("Yetersiz ağız hijyeni: Peri-implantitis ve plak birikimi riski yüksek.")

    return risk_puani, uyarilar


def risk_seviyesi_belirle(puan):
    if puan <= 2:
        return "Düşük"
    elif puan <= 6:
        return "Orta"
    else:
        return "Yüksek"


def karar_destek_analizi(yas, kemik_tipi, sigara_durumu, diyabet_durumu, agiz_hijyeni, kemik_genisligi_mm, kemik_yuksekligi_mm):
    """
    Backend API ve testler için ana giriş noktası.
    """
    # Girdi doğrulama (Negatif veya mantıksız ölçü koruması)
    if kemik_genisligi_mm <= 0 or kemik_yuksekligi_mm <= 0 or yas <= 0:
        return {
            "klinik_karar": "HATALI_VERI",
            "risk_puani": None,
            "risk_seviyesi": "Belirsiz",
            "klinik_uyarilar": ["Hata: Yaş ve kemik ölçüleri sıfırdan büyük olmalıdır."],
            "implant_onerisi": {"durum": "HATA", "mesaj": "Geçersiz kemik ölçüsü.", "implant": None},
            "protetik_onerisi": {"durum": "HATA", "mesaj": "Planlama yapılamadı."}
        }

    puan, uyarilar = hasta_risk_hesapla(yas, kemik_tipi, sigara_durumu, diyabet_durumu, agiz_hijyeni)
    seviye = risk_seviyesi_belirle(puan)

    # Sınır vaka (kritik kontrendikasyon) kontrolü - Hatalı doğrudan cerrahi önerisini engeller
    if diyabet_durumu == "KONTROLSUZ" and sigara_durumu == "YOGUN":
        klinik_karar = "CERRAHI_ERTELENMELI"
        uyarilar.insert(0, "KRİTİK KONTRENDİKASYON: Kontrolsüz diyabet + yoğun sigara kombinasyonu. Önce HbA1c < %7 ve sigara bırakma protokolü uygulanmalıdır.")
        return {
            "klinik_karar": klinik_karar,
            "risk_puani": puan,
            "risk_seviyesi": seviye,
            "klinik_uyarilar": uyarilar,
            "implant_onerisi": {
                "durum": "ERTELENDI",
                "mesaj": "Sistemik risk kontrol altına alınana kadar implant yerleştirilmesi önerilmez.",
                "implant": None
            },
            "protetik_onerisi": {
                "durum": "ERTELENDI",
                "mesaj": "Cerrahi onay sonrası protetik planlama aktifleşecektir."
            }
        }

    implant_sonuc = implant_boyut_modulu.uygun_implant_oner(kemik_genisligi_mm, kemik_yuksekligi_mm, kemik_tipi)
    protetik_sonuc = protetik_modulu.protetik_parca_eslestir(implant_sonuc["implant"], seviye)

    if implant_sonuc["durum"] == "UYGUN_DEGIL":
        klinik_karar = "ILERI_CERRAHI_GEREKLI"
    elif seviye == "Yüksek":
        klinik_karar = "MODIFIYE_PROTOKOL_GEREKLI"
    else:
        klinik_karar = "CERRAHI_UYGUN"

    return {
        "klinik_karar": klinik_karar,
        "risk_puani": puan,
        "risk_seviyesi": seviye,
        "klinik_uyarilar": uyarilar,
        "implant_onerisi": implant_sonuc,
        "protetik_onerisi": protetik_sonuc
    }


if __name__ == "__main__":
    print("=== IMPLANTWISE KARAR DESTEK MOTORU ===")
    yas = int(input("Hasta yaşını giriniz: "))
    kemik_tipi = input("Kemik tipini giriniz (D1/D2/D3/D4): ").strip().upper()
    sigara = input("Sigara durumu (YOK / AZ / YOGUN): ").strip().upper()
    diyabet = input("Diyabet durumu (YOK / KONTROLLU / KONTROLSUZ): ").strip().upper()
    hijyen = input("Ağız hijyeni (IYI / YETERSIZ): ").strip().upper()
    genislik = float(input("Mevcut kemik genişliği (mm): "))
    yukseklik = float(input("Mevcut kemik yüksekliği (mm): "))

    sonuc = karar_destek_analizi(yas, kemik_tipi, sigara, diyabet, hijyen, genislik, yukseklik)

    print("\n------ ANALİZ SONUCU ------")
    print("Klinik Karar:", sonuc["klinik_karar"])
    print("Risk Puanı:", sonuc["risk_puani"])
    print("Risk Seviyesi:", sonuc["risk_seviyesi"])
    print("İmplant Önerisi:", sonuc["implant_onerisi"]["mesaj"])
    if sonuc["implant_onerisi"]["implant"]:
        print("Seçilen Ürün:", sonuc["implant_onerisi"]["implant"])
    if sonuc["protetik_onerisi"]["durum"] == "ESLESTI":
        print("Protetik Parça:", sonuc["protetik_onerisi"]["abutment"])
        print("Yükleme Protokolü:", sonuc["protetik_onerisi"]["yukleme_protokolu"])
    print("Klinik Uyarılar:")
    for u in sonuc["klinik_uyarilar"]:
        print(" -", u)