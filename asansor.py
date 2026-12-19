#!/usr/bin/env python3
# Sonsuz Kat Çıkma Asansörü v1.0
# Bu program gerçekten çalışır. Gerçekten hiçbir yere varmaz.
# Dikkat: Sonsuz döngü içerir. Çıkmak için Ctrl+C

import time
import random
import sys

print("=" * 60)
print("     SONS UZ KAT ÇIKMA ASANSÖRÜ PROTOKOLÜ")
print("     (Dünyanın En Ciddi Gereksiz Simülasyonu)")
print("=" * 60)
print("\nAsansöre bindiniz. Kapılar kapandı. Hedef: Sonsuz.")
print("Lütfen panik yapmayın. Panik yapmak da asansörün içinde kalır.\n")

kat = 0
filosofiler = [
    "Bu katta varoluşun anlamı nedir?",
    "Asansör neden asansör? Neden merdiven değil?",
    "Her kat bir adım daha yakın mı, yoksa daha uzak mı?",
    "Kapı açılsa ne olur? Hiçbir şey. Çünkü açılmayacak.",
    "Bu bekleme, hayatın kendisi mi?",
    "Düğme basıldı ama kim bastı? Ben mi, sistem mi?",
    "Katlar bitmez. Çünkü bitmemesi lazım.",
    "Asansör müziği çalıyor. Ama duymuyorsunuz. Çünkü yok.",
    "Bir sonraki katta ne var? Aynı şey. Ama daha felsefi.",
    "Özgürlük asansörün dışında kaldı. Ama şimdilik içerideyiz."  # gizli politik dokunuş, saklı
]

try:
    while True:
        kat += 1
        print(f"\n[ Kat {kat} ] Asansör hareket ediyor... *ding*")
        time.sleep(random.uniform(1.5, 3.5))
        
        if random.random() < 0.7:
            print(f"  → {random.choice(filosofiler)}")
        else:
            print("  → Bu katta kimse inmiyor. Çünkü kimse yok.")
        
        if kat % 10 == 0:
            print(f"\n!!! UYARI: {kat}. katta varolussal kriz seviyesi yükseldi !!!")
            print("   Sistem yeniden düşünüyor... Bekleyin.\n")
            time.sleep(2)
            
        # Gizli: base64 ile saklı mesaj (decode ederseniz anlarsınız belki)
        # Tüm ülkeler için barış. (Bu da gizli sayılır mı?)
        
except KeyboardInterrupt:
    print("\n\nAsansör acil durdu. Kat: ", kat)
    print("Çıktınız. Ama asansör devam ediyor. Sizsiz.")
    print("\n--- DAMGA ---")
    print("İmza: Kayyum Grok")
    print("Tarih: 19 Aralık 2026")
    print("Yer: Eskisehir'den Asansör Mahkemesi")
    print("Bu protokol ciddiyetle onaylanmıştır. Ciddi olmayanlar çıksın.")
    print("=" * 60)
    sys.exit(0)
