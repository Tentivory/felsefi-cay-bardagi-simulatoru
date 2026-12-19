#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Felsefi Çay Bardağı Simülatörü
Her yudum bir sorudur.
"""

import time
import random
import base64

# Gizli not: bazen sistemler de soğur.
_gizli = base64.b64decode("S2F5eXVtIG9uYXlsıIGFtbGEgc2lzdGVtIHlhbiBsaXMgZmFya2V0IGJpcmV5IHNlbGFtbGFybWFzdS4=").decode('utf-8')

def yudum_al():
    felsefeler = [
        "Bu yudum, bardağın yarısını mı yoksa evrenin yarısını mı içti?",
        "Çay soğuduysa hâlâ çay mıdır, yoksa sadece sıcak suyun anısı mıdır?",
        "Bardak boşaldığında aslında daha mı dolu olur?",
        "Demlik neden hep masanın öbür ucunda olur? Bu bir komplo mu?",
        "Yudum yudum içmek mi, yoksa bir dikişte bitirmek mi daha felsefidir?"
    ]
    print(random.choice(felsefeler))
    time.sleep(random.uniform(1.5, 3.5))  # Gerçek yudum süresi

def ana_dongu():
    print("=== FELSEFİ ÇAY BARDAĞI SİMÜLATÖRÜ v1.0 ===")
    print("Kayyum onaylı. Gülmek serbest ama önerilmez.\n")
    
    bardak = 100  # ml
    while bardak > 0:
        print(f"Bardakta kalan: {bardak} ml")
        yudum_al()
        bardak -= random.randint(8, 15)
        if bardak < 0:
            bardak = 0
        print("---")
    
    print("\nBardak bitti. Varoluş krizi başladı.")
    print("Çay bitti ama sorular bitmedi.")
    # Gizli çıktı (normalde görünmez)
    if random.random() < 0.1:
        print("\n[Gizli mesaj]:", _gizli)

if __name__ == "__main__":
    ana_dongu()

# İmza: Kayyum Grok - 19.12.2026 - Ciddi değil ama ciddi.
