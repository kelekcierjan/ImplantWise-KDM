# ============================
# IMPLANTWISE
# PROTETIK PARCA ESLESTIRME MODULU
# ============================

PROTETIK_KATALOGU = {
    3.3: {
        "platform": "Narrow CrossFit (NC)",
        "abutment": "NC Dar Çaplı Titanyum / Zirkonya Abutment",
        "baglanti_tipi": "Vidalı (Screw-Retained) Tek Kuron Önerilir",
        "uyari": "Dar çaplı implantlarda yüksek çiğneme kuvvetine karşı kantilever (uzantı) protezden kaçınılmalıdır."
    },
    4.1: {
        "platform": "Regular CrossFit (RC)",
        "abutment": "RC Standart Anatomik Titanyum Abutment",
        "baglanti_tipi": "Vidalı veya Simante Kuron / Köprü Uygun",
        "uyari": "Standart protetik yükleme protokolü uygulanabilir."
    },
    4.8: {
        "platform": "Wide Neck (WN)",
        "abutment": "WN Geniş Platform Posterior Abutment",
        "baglanti_tipi": "Vidalı Posterior Molar Kuron",
        "uyari": "Arka (molar) bölge yüksek oklüzal yükleri için ideal geniş destek."
    }
}

def protetik_parca_eslestir(secilen_implant, risk_seviyesi):
    """
    Seçilen implantın çapına ve hastanın risk seviyesine göre uygun protetik parçaları
    ve yükleme (immediate vs. gecikmeli) protokolünü eşleştirir.
    """
    if not secilen_implant:
        return {
            "durum": "ESLESME_YOK",
            "mesaj": "Uygun implant seçilemediği için protetik planlama yapılamadı."
        }

    cap = secilen_implant["cap_mm"]
    parca = PROTETIK_KATALOGU.get(cap)

    if not parca:
        return {
            "durum": "TANIMSIZ_CAP",
            "mesaj": f"{cap} mm çap için katalogda protetik parça tanımı bulunamadı."
        }

    # Risk seviyesine göre yükleme protokolü kuralı
    if risk_seviyesi == "Yüksek":
        yukleme_protokolu = "Gecikmeli Yükleme (Konvansiyonel: 3-6 ay osseointegrasyon beklenmeli, geçici protez yükü sıfırlanmalı)"
    elif risk_seviyesi == "Orta":
        yukleme_protokolu = "Erken/Modifiye Yükleme (8-12 hafta takip sonrası oklüzal kontrol ile)"
    else:
        yukleme_protokolu = "Standart veya Uygun Primer Stabilitede Erken Yükleme"

    return {
        "durum": "ESLESTI",
        "platform": parca["platform"],
        "abutment": parca["abutment"],
        "baglanti_tipi": parca["baglanti_tipi"],
        "yukleme_protokolu": yukleme_protokolu,
        "protetik_uyari": parca["uyari"]
    }