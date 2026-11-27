# ============================
# IMPLANTWISE
# IMPLANT BOYUTU VE KATALOG MODULU
# ============================

IMPLANT_KATALOGU = [
    {"kod": "IMP-N33-08", "tip": "Dar Çaplı (Narrow)", "cap_mm": 3.3, "uzunluk_mm": 8.0},
    {"kod": "IMP-N33-10", "tip": "Dar Çaplı (Narrow)", "cap_mm": 3.3, "uzunluk_mm": 10.0},
    {"kod": "IMP-S41-08", "tip": "Standart (Regular)", "cap_mm": 4.1, "uzunluk_mm": 8.0},
    {"kod": "IMP-S41-10", "tip": "Standart (Regular)", "cap_mm": 4.1, "uzunluk_mm": 10.0},
    {"kod": "IMP-S41-12", "tip": "Standart (Regular)", "cap_mm": 4.1, "uzunluk_mm": 12.0},
    {"kod": "IMP-W48-10", "tip": "Geniş Çaplı (Wide)", "cap_mm": 4.8, "uzunluk_mm": 10.0},
    {"kod": "IMP-W48-12", "tip": "Geniş Çaplı (Wide)", "cap_mm": 4.8, "uzunluk_mm": 12.0},
]

def uygun_implant_oner(kemik_genisligi_mm, kemik_yuksekligi_mm, kemik_tipi):
    """
    Klinik güvenlik paylarını (genişlikte min 2.0 mm, yükseklikte sinir/sinüs için min 2.0 mm)
    hesaba katarak katalogdan en uygun implant boyutunu seçer.
    """
    maks_cap = kemik_genisligi_mm - 2.0
    maks_uzunluk = kemik_yuksekligi_mm - 2.0

    uygun_secenekler = [
        imp for imp in IMPLANT_KATALOGU
        if imp["cap_mm"] <= maks_cap and imp["uzunluk_mm"] <= maks_uzunluk
    ]

    if not uygun_secenekler:
        return {
            "durum": "UYGUN_DEGIL",
            "mesaj": "Mevcut kemik hacmi standart implant için yetersiz. Greftleme / sinüs lifting değerlendirilmeli.",
            "implant": None
        }

    # D3 ve D4 gibi yumuşak kemiklerde primer stabilite için daha geniş ve uzun implant önceliklendirilir
    if kemik_tipi in ["D3", "D4"]:
        secilen = max(uygun_secenekler, key=lambda x: (x["cap_mm"], x["uzunluk_mm"]))
    else:
        # D1 ve D2'de aşırı ısınmayı önlemek için dengeli/standart boyut tercih edilir
        secilen = sorted(uygun_secenekler, key=lambda x: (x["uzunluk_mm"], x["cap_mm"]))[-1]

    return {
        "durum": "ONERILDI",
        "mesaj": f"Güvenlik payı korunarak {secilen['cap_mm']} mm çap x {secilen['uzunluk_mm']} mm uzunluk seçildi.",
        "implant": secilen
    }