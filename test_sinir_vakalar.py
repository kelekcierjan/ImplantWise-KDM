# ============================
# IMPLANTWISE
# SINIR VAKA VE SISTEM TESTLERI
# ============================

import karar_motoru

test_senaryolari = [
    {
        "ad": "Vaka 1: İdeal Sağlıklı Hasta (Referans)",
        "girdi": (35, "D2", "YOK", "YOK", "IYI", 7.0, 13.0)
    },
    {
        "ad": "Vaka 2: Sınır Vaka - Kontrolsüz Diyabet + Yoğun Sigara",
        "girdi": (58, "D3", "YOGUN", "KONTROLSUZ", "YETERSIZ", 6.5, 11.0)
    },
    {
        "ad": "Vaka 3: Sınır Vaka - Yetersiz Kemik Hacmi (Sinir/Sinüs Riski)",
        "girdi": (45, "D2", "YOK", "YOK", "IYI", 4.5, 8.5)
    },
    {
        "ad": "Vaka 4: Sınır Vaka - Çok Yumuşak Kemik (D4) + İleri Yaş",
        "girdi": (72, "D4", "AZ", "KONTROLLU", "IYI", 7.5, 14.0)
    }
]

print("==========================================")
print("IMPLANTWISE SINIR VAKA TEST RAPORU")
print("==========================================\n")

for vaka in test_senaryolari:
    print(f">>> {vaka['ad']}")
    sonuc = karar_motoru.karar_destek_analizi(*vaka["girdi"])
    print(f"    Klinik Karar   : {sonuc['klinik_karar']}")
    print(f"    Risk Puanı     : {sonuc['risk_puani']} ({sonuc['risk_seviyesi']})")
    print(f"    İmplant        : {sonuc['implant_onerisi']['mesaj']}")
    if sonuc["protetik_onerisi"]["durum"] == "ESLESTI":
        print(f"    Protetik Parça : {sonuc['protetik_onerisi']['platform']} | {sonuc['protetik_onerisi']['abutment']}")
        print(f"    Yükleme        : {sonuc['protetik_onerisi']['yukleme_protokolu']}")
    else:
        print(f"    Protetik       : {sonuc['protetik_onerisi']['mesaj']}")
    print(f"    Uyarı Sayısı   : {len(sonuc['klinik_uyarilar'])}")
    for u in sonuc["klinik_uyarilar"]:
        print(f"      * {u}")
    print("-" * 42)