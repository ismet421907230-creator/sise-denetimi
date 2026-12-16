# Sise Dolum Seviyesi Denetimi (Proje 17)

Bu proje, sabit kamera ile cekilen saydam sise goruntulerinden klasik goruntu isleme yontemleriyle sivi seviyesini tespit edip eksik, uygun veya fazla olarak siniflandirir.

## Calistirma

```bash
python src/main.py --split dev --method izdusum
python src/main.py --split dev --method kenar
python src/main.py --split test --method izdusum
```

# Şişe Dolum Seviyesi Denetimi (Proje 17)

Bu proje, Digital Image Processing dönem projesi kapsamında 17. konu olan **Şişe Dolum Seviyesi Denetimi** için geliştirilmiştir[cite: 1, 7]. Sabit kamera ile çekilen saydam şişe görüntülerinden klasik görüntü işleme yöntemleriyle sıvı sınırı tespit edilerek dolum durumu **eksik**, **uygun** veya **fazla** olarak sınıflandırılır[cite: 1, 7].

## Ekip Bilgileri
- **221451048** — İsmet Dağlı
- **221451046** — Şaban Polat
- **Muhammet Eren Demir**

*(Not: Çalışmalar süresince diğer ekip üyelerinden fiili destek alınamamış; süreç öğretim elemanının bilgisi dahilinde yürütülmüştür.)*

## Yöntem Özeti
Projede yalnızca klasik görüntü işleme ve geometrik kurallar kullanılmıştır; derin öğrenme, hazır nesne tanıma modelleri, OCR veya öğrenilen sınıflandırıcılar (SVM, k-NN vb.) kullanılmamıştır.
- **Yatay Profil / Kanal Farkı (`izdusum`):** İlgi bölgesi (ROI) içindeki renk kanalı farkının Gaussian bulanıklaştırma sonrası yatay profili ve türev/fark tepe noktasına göre sıvı sınırının dikey oranı hesaplanır.
- **Yatay Kenar Analizi (`kenar`):** Gri seviyeye dönüştürülen ROI üzerinde Sobel dikey türev (`Sobel_y`) enerjisinin yatay profili ile sınır konumu kestirilir.

## Kurulum ve Çalıştırma

Gerekli kütüphaneleri kurun:
```bash
pip install -r requirements.txt
# Veri Seti Bilgisi ve Toplama Planı

## Üretim ve Ekip Durumu
- **Veriyi üreten:** Çalışmalar 221451048 İsmet Dağlı, 221451046 Şaban Polat ve Muhammet Eren Demir adına kayıtlı olsa da çekim ve uygulama süreci bireysel olarak yürütülmüştür; durum öğretim elemanının bilgisi dahilindedir.
- **Dış veri kullanımı:** Hazır veya ücretli dış veri seti kullanılmamıştır; tüm görüntüler yerel ortamda üretilmiştir.(Evde)
- **Güvenlik notu:** Çekimlerde kişilerin yüzleri kadraja alınmamıştır.

## Malzeme ve Çekim Koşulları
- **Düzen:** Gri duvar önünde saydam şişe/bardak içerisinde limonata ile 10 farklı sıvı seviyesi (`s01`–`s10`) hazırlanmış ve 6 farklı koşulda (`k1`–`k6`) çekilerek toplam 60 görüntü elde edilmiştir.
- **Koşullar:** Beyaz ışık/merkez konum, sarı ışık/farklı konum, sarı+beyaz karışık ışık, el feneri ile camda parlama/yansıma, köpük veya düzen değişimi ve farklı açı/çekim oturumu.

## Geliştirme ve Test Ayrımı ve Etiket Biçimi
- **Bölünme:** Toplam 60 görüntüden 42 adedi geliştirme (`data/dev/`) ve 18 adedi test (`data/test/`) için ayrılmıştır. Test kümesinde farklı açı/oturum kareleri yer almaktadır ve parametre/eşik ayarı yapılırken test görüntülerine bakılmamıştır.
- **Etiket sınıfları:** `eksik`, `uygun` ve `fazla` sınıfları ile seviye/koşul bilgileri (`s01`–`s10`, `k1`–`k6`) esas alınmıştır.