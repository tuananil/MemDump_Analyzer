import re
import os
from tqdm import tqdm

KAClIK_KALIPLAR = {
    "E-Posta Adresi": r'[a-zA-Z0-9-_\.]+@[a-zA-Z0-9-_\.]+\.[a-zA-Z]{2,5}',
    "Kredi Kartı": r'\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b'
}

def ram_dosyasini_analiz_et(ram_dosya_yolu):
    print(f"🕵️‍♂️ [ADLİ ANALİZ BAŞLADI] Dosya taranıyor: {ram_dosya_yolu}\n")
    
    dosya_boyutu = os.path.getsize(ram_dosya_yolu)
    
    bulunan_deliller = {"E-Posta Adresi": set(), "Kredi Kartı": set()}
    
    with open(ram_dosya_yolu, "rb") as f:

        with tqdm(total=dosya_boyutu, unit="B", unit_scale=True, desc="RAM Okunuyor") as pbar:
            while True:
                parca = f.read(1024 * 1024) # RAM'i megabayt megabayt oku
                if not parca:
                    break
                
                metin = parca.decode('utf-8', errors='ignore')
                
    
                for isim, kalip in KAClIK_KALIPLAR.items():
                    eslesmeler = re.findall(kalip, metin)
                    for eslesme in eslesmeler:
                        bulunan_deliller[isim].add(eslesme)
                
                pbar.update(len(parca))
            
    print("\n📊 --- ADLİ BİLİŞİM RAM ANALİZ RAPORU ---")
    for kategori, sonuclar in bulunan_deliller.items():
        print(f"\n🔑 Bulunan {kategori} Sayısı: {len(sonuclar)}")
        if sonuclar:
            for adli_delil in list(sonuclar):
                print(f"  👉 [DELİL] {adli_delil}")
        else:
            print("  ❌ Herhangi bir delil izine rastlanmadı.")

dosya = "dump_image.raw"
if os.path.exists(dosya):
    ram_dosyasini_analiz_et(dosya)
else:
    print(f"Hata: Analiz edilecek '{dosya}' bulunamadı. Lütfen önce test dosyasını oluşturun.")