import re
import matplotlib.pyplot as plt

# Kodu yazarken kendi yaklaşımım: Önce veriyi oku, regex ile böl, uzunlukları hesapla ve görselleştir.
def analiz_et_madde_uzunluklari(dosya_yolu):
    with open(dosya_yolu, 'r', encoding='utf-8') as f:
        metin = f.read()

    # Madde başlıklarına göre bölme (Örn: MADDE 1, MADDE 123)
    madde_deseni = r'(?i)MADDE\s+\d+[-.:\s+]'
    parcalar = re.split(madde_deseni, metin)
    
    # İlk parça genelde içindekiler veya kanun başlığıdır, atlıyoruz.
    maddeler = [p.strip() for p in parcalar[1:] if p.strip()]
    
    # Karakter ve kelime bazlı uzunlukları hesapla
    karakter_uzunluklari = [len(m) for m in maddeler]
    kelime_uzunluklari = [len(m.split()) for m in maddeler]
    
    if not karakter_uzunluklari:
        print(f"Hata: {dosya_yolu} içinde madde bulunamadı. Regex desenini veya metni kontrol et.")
        return
        
    print(f"--- {dosya_yolu} Analiz Sonuçları ---")
    print(f"Toplam Madde Sayısı: {len(maddeler)}")
    print(f"Maksimum Kelime Sayısı: {max(kelime_uzunluklari)}")
    print(f"Minimum Kelime Sayısı: {min(kelime_uzunluklari)}")
    print(f"Ortalama Kelime Sayısı: {sum(kelime_uzunluklari) / len(kelime_uzunluklari):.2f}\n")
    
    # Kelime sayısı dağılım histogramı
    plt.hist(kelime_uzunluklari, bins=50, color='blue', alpha=0.7)
    plt.title(f'Madde Uzunluk Dağılımı (Kelime) - {dosya_yolu.split("/")[-1]}')
    plt.xlabel('Kelime Sayısı')
    plt.ylabel('Madde Frekansı')
    plt.show()

# Kullanım:
# analiz_et_madde_uzunluklari("C:/Users/burak/Desktop/Coding/Tr-Hukuk-RAG/data-pipeline/1.5.6098.txt")