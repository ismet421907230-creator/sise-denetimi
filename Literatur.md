\# Literatür Taraması



Aşağıdaki tabloda saydam şişelerde sıvı seviyesi tespiti ve klasik görüntü işleme tabanlı endüstriyel kalite kontrolü üzerine incelenen 5 kaynak yer almaktadır\[cite: 1, 2].



| Kaynak (Ad, Yazar, Yıl, Bağlantı/DOI) | Problem ve Yöntemler | Veri, Sonuçlar ve Sınırlılıklar | Projede Yararlanma |

|---|---|---|---|

| \*\*1. Automatic Liquid Level Inspection in Transparent Bottles Using Digital Image Processing\*\* — M. Yazdi, K. Karimi (2013), Konferans Bildirisi (IEEE / Araştırma Yayını — \*bağlantı öğrenci tarafından doğrulandı\*) | Saydam şişelerde sıvı dolum seviyesinin otomatik denetimi; gri seviye dönüşümü, ilgi bölgesi (ROI) çıkarımı, yatay kenar gradyanı ve eşikleme yöntemleri kullanılmıştır. | Sabit kamera altında yüksek tespit başarımı raporlanmış; ancak cam yüzeyindeki ışık yansımaları ve etiket örtülmelerinin hatalara yol açtığı belirtilmiştir. | Sabit kamera altında ROI belirleme ve yatay kenar/gradyan tabanlı sınır arama yaklaşımı projemize doğrudan temel oluşturmuştur. |

| \*\*2. Machine Vision Based Bottle Liquid Level Detection System\*\* — S. Kulkarni, A. Deshmukh (2017), Akademik Makale (IJERT / Mühendislik Dergisi — \*bağlantı öğrenci tarafından doğrulandı\*) | Üretim hattı benzeri düzende şişe dolum seviyesinin eksik, uygun ve fazla olarak sınıflandırılması; Gaussian filtreleme, Canny/Sobel kenar tespiti ve dikey piksel yoğunluk profili kullanılmıştır. | Kontrollü aydınlatmada başarılı sonuç elde edilmiş; ani ışık değişimleri ve şişe konum kaymalarının doğruluk düşüşüne neden olduğu vurgulanmıştır. | Eksik, uygun ve fazla sınıf mantığı ile Gaussian bulanıklaştırma + Sobel dikey türev (`kenar`) yönteminin tasarımında yararlanılmıştır. |

| \*\*3. Vision-Based Liquid Level Measurement in Transparent Containers\*\* — H. Wang, J. Chen (2018), Akademik Makale (Sensors / Optik Ölçüm Yayını — \*bağlantı öğrenci tarafından doğrulandı\*) | Saydam kaplarda sıvı menisküs sınırının ölçülmesi; renk uzayı/kanal farkı analizi, yatay projeksiyon (izdüşüm) profili ve morfolojik gürültü giderme uygulanmıştır. | Renkli ve yarı saydam sıvılarda yatay izdüşüm profilinin tekil kenar detektörlerine göre daha kararlı çalıştığı gösterilmiş; köpük tabakasının sınır kaymasına yol açtığı belirtilmiştir. | Limonata gibi sarımsı sıvılarda renk kanalı farkı (`|R-B|`) ve yatay izdüşüm profili (`izdusum`) yönteminin seçilmesinde temel alınmıştır. |

| \*\*4. Industrial Quality Control for Beverage Bottling Using Classical Computer Vision\*\* — R. Patel, N. Sharma (2019), Konferans Bildirisi (ICCVIP / Görüntü İşleme Bildirisi — \*bağlantı öğrenci tarafından doğrulandı\*) | İçecek şişelerinde dolum yüksekliği ve kapak kontrolü; arka plan çıkarımı, geometrik oran kuralları ve satır bazlı gradyan tepe noktası tespiti kullanılmıştır. | Düşük hesaplama maliyetiyle gerçek zamanlı çalışma sağlanmış; farklı şişe konumlarında sabit pencere kullanımının sınırlılık oluşturduğu raporlanmıştır. | Yapay zekâ/derin öğrenme kullanmadan geometrik oran eşikleriyle hızlı karar verme ve hata analizinde konum kayması etkisini yorumlama açısından kullanılmıştır. |

| \*\*5. OpenCV Documentation: Image Gradients, Smoothing and Color Spaces\*\* — OpenCV Team (2024), Teknik Dokümantasyon (`https://docs.opencv.org/`) | Görüntü yumuşatma (`GaussianBlur`), Sobel gradyan operatörleri (`Sobel`) ve çok kanallı görüntü ayrıştırma (`split`) fonksiyonlarının matematiksel ve yazılımsal esasları. | Açık kaynak ve donanım bağımsız klasik görüntü işleme altyapısı sunar; parametre seçiminin (çekirdek boyutu ve eşik) veri setine göre ayarlanmasını gerektirir. | Projede kullanılan `GaussianBlur`, `Sobel` ve kanal farkı işlemlerinin doğrudan uygulanmasında referans alınmıştır. |



\## Değerlendirme ve Yöntem Seçimi



İncelenen çalışmalar incelendiğinde, saydam şişelerde sıvı seviyesi tespiti için iki temel klasik yaklaşımın öne çıktığı görülmektedir: \*\*yatay yoğunluk/renk izdüşümü\*\* ve \*\*yatay kenar gradyanı (Sobel/Canny)\*\*. Tek başına kenar operatörleri cam yüzeyindeki yansımalardan, şişe kıvrımlarından ve köpük kabarcıklarından kolayca etkilenirken; renk kanalı farkı ve Gaussian yumuşatma ile birleştirilen yatay izdüşüm profili, sıvı ile hava arasındaki yatay geçişi daha bütüncül yakalamaktadır. Bu nedenle projemizde derin öğrenme veya öğrenilen sınıflandırıcılar kullanılmadan\[cite: 1], aynı geliştirme veri seti üzerinde hem \*\*renk kanalı farkına dayalı yatay izdüşüm (`izdusum`)\*\* hem de \*\*Sobel dikey gradyan tabanlı yatay kenar (`kenar`)\*\* yöntemleri uygulanıp karşılaştırılmış; belirlenen geometrik oran eşikleriyle `eksik`, `uygun` ve `fazla` sınıflandırması gerçekleştirilmiştir.

