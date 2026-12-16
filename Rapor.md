# Proje Raporu — 17. Proje: Şişe Dolum Seviyesi Denetimi

- **Ekip Üyeleri:** 221451048 İsmet Dağlı, 221451046 Şaban Polat, Muhammet Eren Demir
- **Çalışma Durumu:** Proje çalışmaları ekipsel olarak yürütülmüş olup evimizdeki bilgisayar üzerinden tamamen yapay zeka yardımlarıyla gerçekleştirilmiştir.

## 1. Problem Tanımı ve Yöntem Gerekçesi
Bu çalışmada sabit kamera ile çekilen saydam şişe görüntülerinden sıvı sınırının dikey konumunun belirlenmesi ve tanımlı eşiklere göre **eksik**, **uygun** veya **fazla** olarak sınıflandırılması amaçlanmıştır. Ders yönergesi uyarınca derin öğrenme, hazır nesne tanıma modelleri, OCR, görüntü anlama API'leri ve SVM veya k-NN gibi öğrenilen sınıflandırıcılar kullanılmamış; yalnızca klasik görüntü işleme ve geometrik kurallara dayalı bir boru hattı kurulmuştur.

Uygulanan iki klasik yaklaşım:
- **Yatay İzdüşüm / Kanal Farkı (`izdusum`):** İlgi bölgesi (`roi_box = (0.30, 0.20, 0.70, 0.85)`) içindeki BGR kanallarında `|R - B|` renk farkı alınıp Gaussian bulanıklaştırma (`(9, 9)`) uygulanır; satır bazlı ortalama profilin dikey farkındaki maksimum değişim sıvı sınırı adayı olarak seçilir.
- **Yatay Kenar Analizi (`kenar`):** Gri seviyeye dönüştürülen ROI üzerinde Gaussian bulanıklaştırma (`(7, 7)`) sonrası Sobel dikey türev (`Sobel_y`, `ksize=3`) büyüklüklerinin yatay profili çıkarılır ve en yüksek kenar enerjisine sahip satır seçilir.

Elde edilen normalize dikey oran (`0.0` üst, `1.0` alt) `fazla_esik = 0.35` ve `eksik_esik = 0.65` eşikleriyle sınıflandırılır (`oran > 0.65` ise `eksik`, `oran < 0.35` ise `fazla`, aksi halde `uygun`)].

## 2. Veri Seti ve Bölünme
Gri duvar önünde limonata bulunan saydam şişe ile **10 farklı sıvı seviyesi (`s01`–`s10`)** ve **6 çekim koşulunda (`k1`–`k6`)** toplam **60 görüntü** üretilmiştir[cite: 2, 7, 9]. Çekim koşulları; beyaz ışık/merkez konum, sarı ışık/farklı konum, sarı+beyaz karışık ışık, el feneri ile parlama/yansıma, köpük/düzen değişimi ve farklı açı/çekim oturumu olarak kurgulanmıştır.

Veriler baştan yaklaşık %70 geliştirme (**42 görüntü**, `data/dev/`) ve %30 test (**18 görüntü**, `data/test/`) olarak ayrılmış; test kümesinde farklı açı/oturum kareleri bulundurulmuş ve parametre/eşik belirlenirken test görüntülerine bakılmamıştır[cite: 2]. Çekimlerde kişilerin yüzleri kadraja alınmamıştır[cite: 2].

## 3. Karşılaştırmalı Deney ve Sayısal Sonuçlar
Aynı 42 görüntülük geliştirme kümesinde (`--split dev`) iki yöntem karşılaştırılmıştır[cite: 1, 2]:

| Yöntem | Okunan Adet | `eksik` Tahmin | `uygun` Tahmin | `fazla` Tahmin | Gözlenen Davranış |
|---|---|---|---|---|---|
| `izdusum` | 42 | 10 | 15 | 17 | Seviye arttıkça (`s01` -> `s10`) oran genel olarak `~0.85` bandından `~0.02–0.28` bandına inmektedir. |
| `kenar` | 42 | 8 | 21 | 13 | Şişe kenarları, parlama ve köpük çizgileri nedeniyle `uygun` sınıfına kayma daha fazladır. |

Ayrılmış 18 görüntülük test kümesinde (`--split test`, `--method izdusum`) sabit parametrelerle son ölçüm alınmış ve `results/test_sonuc.txt` dosyasına kaydedilmiştir[cite: 2, 3]. Detaylı satır çıktıları `results/dev_karsilastirma.txt` ve `results/test_sonuc.txt` dosyalarında yer almaktadır.

## 4. Hata Analizi ve İleri Hedef Değerlendirmesi
İleri hedef kapsamında farklı şişe konumları, yansıma/parlama ve köpük etkileri incelenmiştir[cite: 7]:
- **Konum değişimi (`k2`):** Sabit ROI penceresi kullanıldığı için şişenin yatay/dikey konumu değiştiğinde pencere kenarı veya arka plan geçişleri tepe noktası üretebilmektedir (örneğin `s10_k2.jpeg` için `oran=0.757` -> `eksik`)[cite: 7].
- **Yansıma ve ışık değişimi (`k3`, `k4`):** El feneri kaynaklı cam parlamaları veya farklı ışık koşullarında parlama çizgisi gerçek sıvı sınırından daha güçlü gradyan/kenar verebilmektedir (örneğin `s09_k3.jpeg` için `oran=0.995` -> `eksik`, `results/hatali_ornek.jpg`).
- **Köpük ve kenar yöntemi:** Sıvı yüzeyindeki köpük veya şişe kavis/etiket kenarları `kenar` yönteminde ek yatay çizgiler oluşturarak sınır tahminini kaydırabilmektedir.

## 5. Ekip ve Bireysel Katkı Durumu
- **221451048 — İsmet Dağlı:** Veri çekimi, geliştirme/test ayrımı, `src/main.py` kodunun yazılması ve çalıştırılması.
- **221451046 — Şaban Polat:`src/main.py` kodunun yazılması ve çalıştırılması.
- **Muhammet Eren Demir:`results/` çıktılarının alınması ve rapor/dokümantasyon dosyalarının hazırlanması.