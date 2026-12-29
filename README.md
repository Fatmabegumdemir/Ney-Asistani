# Ney Asistanı

Windows'ta Baslat.cmd dosyasına çift tıkla. Python 3 gereklidir. Tarayıcıya mikrofon izni ver. Kapatmak için terminalde Ctrl+C kullan. Sesler ağ üzerinden gönderilmez.

## Sunum
1. Modeli mikrofonsuz dene bölümünde testi çalıştır.
2. Dersindeki La frekansını doğruladıysan gir. Varsayılan La 493,88 Hz. Kız ney varsayımı hocanın kayıtları için de kullanıldı. Konser sesi için 440 Hz gir. Kaynak https://neyistanbul.com/ney-cesitleri/
3. Hedef seç ve tek nota üfle. Büyük yazı temel frekanstan bulunan notadır. Altta bağımsız KNN tahmini görünür. İki yöntem aynı sonucu verdiğinde hedef ve ±15 sent toleransı kontrol edilir.
4. Gerçek kayıtlarla test bölümüne her biri tek ses içeren, doğrulanmış Do_01.wav gibi dosyaları seç. Her dosyanın ilk kanalının ortasındaki 4096 örnek incelenir. Sessiz veya kararsız orta bölüm hata sayılabilir. Çözülemeyen veya etiketsiz dosyalar atlanır. Videolar önce tek notalık seslere ayrılmalıdır.

## Yöntem
Python yalnızca yerel sayfayı sunar. JavaScript başlangıçta 12 sınıf için 24'er sentetik örnek üretir. Üç oktavda temel sinüse harmonikler, akort sapması ve gürültü eklenir. Goertzel yöntemiyle nota frekanslarındaki enerji ölçülür ve oktavlar birleştirilerek 12 boyutlu normalize kromatik özellik vektörü oluşturulur. KNN bu 288 vektörü saklar. En yakın 5 örneğin çoğunluk oyu kullanılır. Karşılaştırma yöntemi YIN tabanlı periyot tahminidir.

Farklı rastgele tohum, daha büyük sapma ve gürültüyle üretilen 120 test örneğinde KNN 119, frekans yöntemi 120 doğru verdi. Bu deney KNN üstünlüğü göstermiyor. İki küme aynı sentez yöntemine dayanır. Gerçek ney, nefes gürültüsü ve farklı icracılar için başarı bilinmiyor. Sistem oktav ve koma ayrımı yapmaz. Testi terminalde tekrarlamak için isteğe bağlı olarak Node.js ile node test.cjs çalıştır.



## Ders kayıtları
Varsayılan karma model 288 sentetik ve 29 otomatik etiketli örnek kullanır. Kutuyu kaldırarak yalnız sentetik modeli deneyebilirsin. İki KNN sürümü de aynı sentetik testte 119/120 sonuç verdi. Gerçek seslerde iyileşme gösterilmedi.
Yerel çalışma klasöründe python kesit.py (numpy ve imageio-ffmpeg) ile 57 aday çıkarıldı. node egit.cjs ile her kesitte beş pencere incelendi. En az dört geçerli perde, en fazla 40 sent değişim, en yakın notadan en fazla 30 sent sapma ve en az 0,65 normalize nota enerjisi arandı. 29 kesit sekiz sınıfa dağıldı. Frekanstan türetilen etiketler bağımsız test için uygun değildir. etiketler.csv tüm kararları gösterir. Sesler ve videolar teslim arşivine dahil edilmedi. Model özellikleri ney.html içine gömülüdür. Yeniden veri üretmek için özgün videolar gerekir. Yeni model.json içeriği ayrıca ney.html içindeki const real dizisine aktarılmalıdır.

## Dış test ve kaynaklar
https://www.neyzen.com/ney_metodu/ney_metodu_011.pdf Yücel Müzik, PDF sırasıyla 3, 5, 7, 9, 11, 13 ve 16. sayfalardaki Kız Ney satırları. Her kaydın merkezinden 48 kHz hızında 4096 örnek alındı. Perde adları en yakın ders notası sınıfına eşlendi. Nim Şehnaz için La bemol eşdeğeri Sol diyez kullanıldı. 7/7 her iki KNN ve frekans yöntemi için aynı. Test tek kaynaktan ve sınıf başına tek örnekten oluşur. Tarayıcı saklanan kromatik özellikleri yeniden sınıflandırır. Dağıtımda ham ses yok.

CompMusic / MTG, CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/
https://github.com/MTG/otmm_makam_recognition_dataset/blob/master/annotations.json kayıt ve makam sayıları
https://github.com/MTG/otmm_tuning_intonation_dataset/blob/master/data/hicaz/hicaz--kalenderi--aksak--ebrulerinin_zahmi--ii_mahmud/ecd6dafc-13a9-4852-b45c-31ba7a3a21d5/note_models.json
15 modelde gerçekleşen ve teorik aralık farklarının mutlak değerlerinin medyanı 10,5 sent. Bu tek icra ney testi değildir. İki arşiv de KNN eğitimine eklenmedi.
Yerel yeniden üretim için yukarıdaki üç dosyayı sırasıyla kaynak11.pdf, otmm.json, hicaz.json olarak kaydet. pypdf ve imageio-ffmpeg ile python kaynak.py ardından node dis_test.cjs çalıştır.

## Üç modelin karşılaştırması
Karsilastirma.html tarayıcıda açılır. Canlı mikrofon KNN kullanır. SVM ve Random Forest çevrimdışı karşılaştırma içindir. Python 3.14 ortamında python -m pip install -r requirements.txt ardından python karsilastir.py komutlarıyla rapor ve uygulamadaki sabit karşılaştırma yenilenir. ozellikler.json eğitim, sentetik test ve dış test dizilerini sırasıyla içerir. Bu dosya pakette hazırdır. Özellikleri yeniden çıkarmak için node veri.cjs kullanılır.
KNN 5 komşu, SVM RBF çekirdeği C=1 ve gamma=scale, Random Forest 200 ağaç ve random_state=42 kullanır. Her üçü de 12 boyutlu aynı normalize özelliklerle çalışır. Sentetik testte üç model 119/120, klasik frekans yöntemi 120/120 elde etti. Ortak hata 116. örnekte Si yerine KNN ve SVM için Re, Random Forest için Re diyez oldu. Yedi dış örnekte Si yoktur. Bu deney hiçbir modelin üstünlüğünü göstermiyor. Kullanıcının canlı performansı ayrıca değerlendirilmelidir.

## Canlı algılama
30 ms aralıkla son 2048 örnek üzerinde 8 örneklik hareketli ortalama ve YIN tabanlı algılama kullanılır. İlk nota son 4 ölçümün 3 tanesinde, değişen nota son 7 ölçümün 5 tanesinde doğrulanır. Son değer yaklaşık 330 ms korunur. Nefesli seslerde ikinci bir süzülmüş pencere denenir. node karar.cjs geçiş ve kopma senaryolarını denetler. referans klasörü varsa yedi kaydın ilk ve son birer saniyesi hariç frekans takibini sınar. node gecikme.cjs yalnızca ham tespit süresini ölçer. KNN 4096 örnek kullanır. Canlı ölçüm eşikleri çevrimdışı testten farklıdır. node gecikme.cjs sentetik sinyal başlangıcını ölçer. Tarayıcı, mikrofon ve donanım gecikmesi dahil değildir.


## Kesintili ses takibi
İlk nota artık son altı ölçümün üçünde doğrulanır. Periyot bulunamazsa 4096 örneklik spektrumda çevresinden en az 16 dB güçlü bir tepe aranır. Bu tepe bazen üst harmonik olabilir. Son doğrulanan değer ayrı tutulur. Sayaçlar 33 çevrimde bir giriş, perde adayı ve güncel doğrulanmış nota sayılarını gösterir. node gurultu.cjs dört sentetik frekansta gürültülü pencereleri ve yalnızca gürültüyü sınar. Bu testte tolerans %2,5 olup tam nota sınıflandırma başarısını ölçmez.
Canlı girişte tarayıcı otomatik kazancı varsayılan olarak kapalı istenir. Gerçek tarayıcı ayarları mikrofon altında gösterilir. Sayaçlar son 33 ölçüm üzerinden kayan pencereyle hesaplanır.
