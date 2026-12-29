import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import textwrap
with PdfPages('Proje-Raporu.pdf') as pdf:
 for n,title,blocks in [
 (1,'Ney sesinden nota tanıma',[
 ('Araştırma sorusu','Kız ney ile tek ses çalışırken 12 nota sınıfını ayırmak için makine öğrenmesi ne kadar başarılıdır? Canlı uygulama hedef nota ile duyulan notayı karşılaştırır. Frekans ve KNN tahminleri uyuşmadığında tekrar ölçüm ister.'),
 ('Veri hazırlama','Dört ders videosundan 57 aday kesit çıkarıldı. Her kesitte beş pencere incelendi. En az dört geçerli ölçüm, en fazla 40 sent perde değişimi, merkezden en fazla 30 sent sapma ve en az 0,65 normalize kromatik bileşen koşullarını 29 kesit sağladı.'),
 ('Etiketleme ve eğitim','Derslerde Kız ney kullanıldığı varsayılarak La için 493,88 Hz seçildi. Frekanstan türetilen etiketler uzman doğrulamasından geçmedi. Bu 29 kesite, 12 sınıfın her biri için 24 sentetik ses eklendi. Toplam 317 örnekte harmonik yapı, gürültü ve perde değişkenliği temsil edildi.'),
 ('Sinyal işleme','48 kHz hızında 4096 örnek yaklaşık 85 ms sürer. Goertzel yöntemiyle hesaplanan enerjiler oktavlar boyunca birleştirildi ve 12 boyutlu vektör normalize edildi. Ayrı bir YIN tabanlı yöntem temel frekansı ölçtü. Sapma 1200 × log₂(ölçülen frekans / hedef frekans) ile sent cinsinden hesaplandı.'),
 ('Karşılaştırma düzeni','Aynı eğitim verileriyle 5 komşulu KNN, RBF çekirdekli SVM (C = 1) ve 200 ağaçlı Random Forest eğitildi. Test için farklı tohumla üretilen 120 ses ve eğitimden ayrı tutulan yedi Kız ney kaydı kullanıldı.')]),
 (2,'Bulgular ve sınırlamalar',[
 ('Sentetik test  /  120 örnek','KNN, SVM ve Random Forest aynı 119 örneği doğru sınıflandırdı. Her modelde doğruluk %99,17, makro kesinlik %99,24, makro duyarlılık %99,17 ve makro F1 %99,16 oldu. Frekans yöntemi 120 örneğin tamamını doğru sınıflandırdı.'),
 ('Dış test  /  7 kayıt','Neyzen.com kayıtlarında Re, Mi, Fa, Fa♯, Sol, Sol♯ ve La sınıflarının her biri tek örnekle temsil edildi. Dört yöntem de 7/7 sonuç verdi. Her kaydın yalnızca orta penceresi değerlendirildi.'),
 ('Hata analizi','116. sentetik örnekte beklenen Si iken KNN ve SVM Re, Random Forest Re♯ tahmin etti. Dış testte Si örneği yoktu. Bu hata için farklı icracılardan doğrulanmış Si kayıtlarıyla yeni bir test gerekir.'),
 ('Yorum','Sonuçlar makine öğrenmesinin frekans yöntemine üstünlük sağladığını göstermiyor. Eğitim ve test sesleri aynı sentez yöntemiyle oluşturuldu. Gerçek kayıt sayısı düşük. Canlı kullanımda farklı mikrofonlar ve icracılarla başarı henüz ölçülmedi.'),
 ('Makam ve akort','CompMusic arşivindeki tek bir Hicaz icrasında 15 perde modelinin üçünde teorik aralıktan sapma 15 senti aştı. Bu nedenle uygulamanın ±15 sent eşiği yalnızca eşit aralıklı sistemde alıştırma içindir. Koma ve oktav ayrımı yapılmaz.')]),
 (3,'Karışıklık matrisleri',[])]:
  fig=plt.figure(figsize=(8.27,11.69))
  def put(y,t,size=11,bold=False):
   fig.text(.085,y,t,fontsize=size,color='#124d44' if bold else '#243d3a',weight='bold' if bold else 'normal',va='top',linespacing=1.42)
  put(.95,'MAKİNE ÖĞRENMESİ     /     BİREYSEL PROJE                                        0'+str(n),10,True)
  put(.9,title,25,True)
  y=.83
  for h,t in blocks:
   put(y,h,14,True);y-=.037
   lines=textwrap.wrap(t,81)
   put(y,'\n'.join(lines),10.5);y-=len(lines)*.019+.032
  if n==3:
   ax=fig.add_axes([.045,.41,.91,.44]);ax.imshow(plt.imread('matris.png'));ax.axis('off')
   put(.39,'Satırlar gerçek sınıfı, sütunlar model tahminini gösterir. Boş hücreler sıfırdır.',10)
   put(.32,'Kaynaklar ve yeniden üretim',14,True)
   for j,(label,url) in enumerate([('Yücel Müzik · Ney Metodu, 11. bölüm, PDF sayfaları 3–16','https://www.neyzen.com/ney_metodu/ney_metodu_011.pdf'),('Neyistanbul · Ney çeşitleri ve akort tablosu','https://neyistanbul.com/ney-cesitleri/'),('CompMusic / MTG · OTMM Tuning Intonation Dataset','https://github.com/MTG/otmm_tuning_intonation_dataset')]):
    fig.text(.085,.269-j*.035,label,url=url,color='#12695e',fontsize=10)
   put(.155,'Kaynak adları bağlantılıdır. Veri dosyaları ve deney adımları README.md içinde.\nPaket klasöründe python karsilastir.py komutu karşılaştırmayı tekrar üretir.',10)
  print(n,y)
  pdf.savefig(fig);plt.close(fig)
