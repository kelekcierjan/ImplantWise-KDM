# ============================
# IMPLANTWISE
# JURI / DEMO CANLI TEST SENARYOSU (2 DK)
# ============================

import time
import karar_motoru

demo_vakalar = [
    {
        "baslik": "1. VAKA: Standart Klinik Hasta (Alt Çene Molar)",
        "ozet": "38 yaş, D2 kemik, sigara/diyabet yok, iyi hijyen | Kemik: 7.2 mm genişlik x 13.0 mm yükseklik",
        "parametreler": (38, "D2", "YOK", "YOK", "IYI", 7.2, 13.0)
    },
    {
        "baslik": "2. VAKA: Yumuşak Kemik ve İleri Yaş (Üst Çene Posterior)",
        "ozet": "68 yaş, D4 kemik, az sigara, kontrollü diyabet | Kemik: 6.5 mm genişlik x 12.0 mm yükseklik",
        "parametreler": (68, "D4", "AZ", "KONTROLLU", "IYI", 6.5, 12.0)
    },
    {
        "baslik": "3. VAKA: Kritik Sınır Vaka (Kontrendikasyon Koruması)",
        "ozet": "55 yaş, D3 kemik, yoğun sigara (>=10/gün) + kontrolsüz diyabet (HbA1c >= %8)",
        "parametreler": (55, "D3", "YOGUN", "KONTROLSUZ", "YETERSIZ", 6.8, 12.0)
    }
]

print("\n" + "=" * 55)
print("   IMPLANTWISE - KARAR DESTEK MOTORU CANLI DEMO")
print("=" * 55)

for vaka in demo_vakalar:
    print(f"\n[{vaka['baslik']}]")
    print(f"Hasta Profili -> {vaka['ozet']}")
    sonuc = karar_motoru.karar_destek_analizi(*vaka["parametreler"])
    print(f"  * Klinik Karar     : {sonuc['klinik_karar']}")
    print(f"  * Risk Skoru       : {sonuc['risk_puani']} Puan ({sonuc['risk_seviyesi']} Risk)")
    print(f"  * İmplant Önerisi  : {sonuc['implant_onerisi']['mesaj']}")
    if sonuc["protetik_onerisi"]["durum"] == "ESLESTI":
        print(f"  * Protetik Eşleşme : {sonuc['protetik_onerisi']['abutment']}")
        print(f"  * Yükleme Protokolü: {sonuc['protetik_onerisi']['yukleme_protokolu']}")
    if sonuc["klinik_uyarilar"]:
        print("  * Klinik Uyarılar  :")
        for u in sonuc["klinik_uyarilar"]:
            print(f"      - {u}")
    print("-" * 55)