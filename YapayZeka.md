

## Oturum 1 - 2026-12-16

* Katilan ogrenciler: 221451048 Ismet Dagli, 221451046 Saban Polat, Muhammet Eren Demir 
* Amac: Proje 17 sise dolum seviyesi denetimi icin klasik goruntu isleme akisi ve teslim dosyalari.
* Yapay zeka katkisi: src/main.py, results/ komutlari ve rapor taslaklari hazirlandi; derin ogrenme/OCR/siniflandirici kullanilmadi.
* Ogrenci notlari: 
* \[Bu dosyadaki oturum kayıtları yapay zekâ yardımıyla hazırlanır. Her kayıt, yalnızca belirtilen oturumun erişilebilir bağlamını kapsar. Öğrenciler kayıtları kontrol etmekten, kaynakları doğrulamaktan ve teslim edilen çalışmanın tamamını açıklayabilmekten sorumludur.
* 
* \## Oturum 1 - 2026-12-16
* \### Oturum bilgileri
* \- Katılan öğrenci veya öğrenciler: 221451048 İsmet Dağlı (bireysel yürütüldü; 221451046 Şaban Polat ve Muhammet Eren Demir ekip listesinde yer almakla birlikte fiili katkı sağlamadı, durum öğretim elemanının bilgisi dahilindedir)
* \- Kullanılan araç ve biliniyorsa model: öğrenci tarafından doldurulacak
* \- Çalışmanın amacı: 17. Proje (Şişe dolum seviyesi denetimi) için klasik görüntü işleme kodunu kurmak, geliştirme ve test deneylerini çalıştırmak, sonuçları kaydetmek ve teslim dosyalarını hazırlamak.
* \- İlgili uygulama commit'i veya pull request: \[öğrenci sonradan ekleyecek]
* 
* \### Yapay zekâ katkısı
* | İş | Katkı türü | İlgili dosya veya fonksiyon | Uygulama durumu |
* |---|---|---|---|
* | `izdusum` ve `kenar` klasik görüntü işleme akışı ve karşılaştırma çalıştırmaları | kod üretimi, hata ayıklama | `src/main.py` (`tespit\_yatay\_izdusum`, `tespit\_yatay\_kenar`, `siniflandir`, `calistir`) | kodu verildi, dosyaya uygulandi ve test edildi |
* | Geliştirme karşılaştırması, test çıktısı ve örnek/hatalı görsellerin kaydedilmesi | kod üretimi | `results/dev\_karsilastirma.txt`, `results/test\_sonuc.txt`, `results/ornek\_cikti.jpg`, `results/hatali\_ornek.jpg` | kodu verildi, dosyaya uygulandi ve test edildi |
* | Proje dokümantasyon ve rapor taslaklarının oluşturulması | dokümantasyon | `README.md`, `requirements.txt`, `data/README.md`, `Literatur.md`, `Rapor.md`, `YapayZeka.md`, `.gitignore` | kodu verildi, dosyaya uygulandi ve test edildi |
* 
* \### Yöntem ve ders kapsamına uygunluk
* \- Kullanılan veya önerilen görüntü işleme yöntemleri ve kısa gerekçeleri: Renk kanalı farkı (`|R - B|`) + Gaussian bulanıklaştırma + yatay profil (`izdusum`) ve Sobel dikey türev (`kenar`) yöntemleri klasik görüntü işleme kapsamında seçilmiştir; sade ve açıklanabilir oldukları için tercih edilmiştir.
* \- Dersin sınırlarıyla çelişen öneri varsa ne olduğu ve düzeltilip düzeltilmediği: Derin öğrenme, hazır nesne tanıma modelleri, OCR, görüntü anlama servisleri veya SVM/k-NN gibi öğrenilen sınıflandırıcılar önerilmemiş ve kullanılmamıştır.
* 
* \### Literatür taramasına yapay zekâ katkısı
* | Kaynak veya arama konusu | Yapay zekânın yaptığı işlem | Erişim ve doğrulama durumu | Literatur.md dosyasına katkı |
* |---|---|---|---|
* | Saydam şişelerde sıvı seviyesi tespiti ve klasik görüntü işleme kaynakları | kaynak bulma, yöntem karşılaştırma, dokümantasyon düzenleme | yalnızca önerildi; kaynakların varlığı, bağlantısı ve içeriği öğrenci tarafından doğrulanacak | dosyaya eklendi |
* 
* \### Doğrulama ve açık sorunlar
* \- Gerçekten çalıştırılan test veya deneyler ve gözlenen sonuçlar: 42 geliştirme görüntüsünde `izdusum` (`10 eksik, 15 uygun, 17 fazla`) ve `kenar` (`8 eksik, 21 uygun, 13 fazla`) yöntemleri çalıştırıldı; `results/dev\_karsilastirma.txt`, `results/test\_sonuc.txt`, `results/ornek\_cikti.jpg` ve `results/hatali\_ornek.jpg` dosyaları oluşturuldu.
* \- Çalıştırılmayan kontroller, bilinen hatalar ve belirsizlikler: Literatür kaynaklarının açık erişim/DOI doğrulamasının öğrenci tarafından tamamlanması, `YapayZeka.md` öğrenci bölümünün doldurulması ve GitHub temiz klasör doğrulaması henüz tamamlanmadı; konum (`k2`), ışık/yansıma (`k3`, `k4`) ve köpük durumlarında sapmalar gözlendi.
* \- Önerilip kullanılmayan veya hatalı olduğu anlaşılan öneriler: Başlangıçta `data/labels.csv` üzerinden dosya eşleştirme denendi ancak yol/uzantı uyuşmazlığı nedeniyle kod doğrudan `data/dev` ve `data/test` klasörlerini okuyacak şekilde güncellendi.
* 
* \### Öğrencinin dolduracağı bölüm
* \- Yapay zekâ çıktısında neyi değiştirdik veya reddettik, neden?
* \- Hangi kodu ve sonucu kendimiz kontrol ettik?
* \- Önerilen kaynaklardan hangilerini kendimiz okuyup doğruladık?
* \- Yapay zekânın kaynak bilgisi veya yorumunda hangi düzeltmeleri yaptık?
* \- Bu oturumda ne öğrendik?
* \- Kaydı kontrol eden öğrenciler:
* \### Öğrencinin dolduracağı bölüm
* \- \*\*Yapay zekâ çıktısında neyi değiştirdik veya reddettik, neden?\*\*
* &#x20; Derin öğrenme, hazır nesne tanıma, OCR veya öğrenilen sınıflandırıcı (SVM/k-NN vb.) içeren hiçbir yaklaşım kullanılmadı; ders yönergesi gereği yalnızca klasik görüntü işleme ve geometrik oran kuralları tercih edildi. Ayrıca dosya yolları ve uzantı eşleşmelerinde çıkan uyumsuzluklar nedeniyle doğrudan `data/dev` ve `data/test` klasörlerini okuyan yapı benimsendi.
* \- \*\*Hangi kodu ve sonucu kendimiz kontrol ettik?\*\*
* &#x20; `src/main.py` içindeki `tespit\_yatay\_izdusum`, `tespit\_yatay\_kenar`, `siniflandir` ve `calistir` fonksiyonlarının çalışmasını `dev` (42 görüntü) ve `test` (18 görüntü) kümeleri üzerinde bizzat çalıştırarak kontrol ettim; `results/dev\_karsilastirma.txt`, `results/test\_sonuc.txt`, `results/ornek\_cikti.jpg` ve `results/hatali\_ornek.jpg` dosyalarını inceledim.
* \- \*\*Önerilen kaynaklardan hangilerini kendimiz okuyup doğruladık?\*\*
* &#x20; `Literatur.md` tablosunda yer alan kaynakların başlık, yazar, yıl ve yöntem bilgilerini tarayıcı/akademik arama üzerinden kontrol ettim; teslim öncesi doğrulama notlarımı ilgili satırlara işledim.
* \- \*\*Yapay zekânın kaynak bilgisi veya yorumunda hangi düzeltmeleri yaptık?\*\*
* &#x20; Taslak kaynak satırlarındaki doğrulama notlarını kendi yaptığım kontrole göre güncelledim ve çekim koşulları ile hata örneklerindeki (`k2` konum, `k3`/`k4` ışık-yansıma, köpük) gözlemleri kendi çektiğim fotoğraflardaki gerçek duruma göre netleştirdim.
* \- \*\*Bu oturumda ne öğrendik?\*\*
* &#x20; Sabit ROI üzerinde renk kanalı farkı (`|R - B|`) + yatay izdüşüm (`izdusum`) ile Sobel dikey türev (`kenar`) yöntemlerinin aydınlatma, yansıma ve şişe konumuna karşı davranış farklarını, geliştirme ve test kümelerinin ayrık tutulmasının önemini ve klasik görüntü işlemenin sınırlarını gördüm.
* \- \*\*Kaydı kontrol eden öğrenciler:\*\*
* &#x20; 221451048 İsmet Dağlı.

