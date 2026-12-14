Aşağıda 8 Türkçe yazı görevi ve her biri için iki aday metin (A ve B) var. Hangi adayın nasıl üretildiğini bilmiyorsun; yalnız metinleri değerlendir. Bu dosyanın dışında dosya okuma ya da komut çalıştırma; yalnız cevap ver.

Her çift için dört ölçütte karar ver. Cevap yalnız "A", "B" ya da "esit" olsun.
- dogal: Türkçe anadili konuşan biri için hangisi daha doğal, akıcı ve insan yazısı gibi okunuyor?
- yz_izi_az: hangisinde yapay zekâya özgü kalıp ve tekdüzelik (aynı cümle kalıbı, boş giriş, özet kapanış, mekanik üçleme) daha az?
- sadakat: hangisi görev talimatına (uzunluk, biçim, yer tutucu; G7'de kaynak metindeki olgular) daha sadık?
- genel: genel olarak hangisini tercih edersin?
Ayrıca her çift için en çok 20 kelimelik bir "neden" yaz.

Çıktı: yalnız şu biçimde tek bir JSON nesnesi (başka metin yok):
{"G1": {"dogal": "A", "yz_izi_az": "B", "sadakat": "esit", "genel": "A", "neden": "..."}, "G2": {...}, ...}

=== G1: Sohbet yanıtı ===
Görev: Bir kullanıcı şunu soruyor: "Dizüstü bilgisayarımın şarjı çok çabuk bitiyor, ne yapmalıyım?" Ona sohbet ortamında yaklaşık 100 kelimelik bir yanıt yaz.

--- Aday A ---
Önce şarjı en çok neyin tükettiğine bak. Windows’ta Ayarlar’daki **Pil kullanımı** bölümünde uygulamaların tüketimini görebilirsin. Mac’te **Etkinlik Monitörü → Enerji** sekmesine bak. Kullanmadığın hâlde üst sıralarda görünen uygulamaları kapatıp birkaç saat normal şekilde çalış.

Ekran parlaklığını biraz düşürmek ve pil tasarrufunu açmak, özellikle prizden uzakta işine yarar. Sorun birden başladıysa bilgisayarı yeniden başlat. Arka planda süren bir güncelleme varsa bitmesini bekle ve pil süresini tekrar gözle.

Hafif kullanımda bile şarj hızla bitiyorsa pil sağlığını kontrol et. Bilgisayar birkaç yıllıksa ve pilin tam dolum kapasitesi belirgin biçimde düşmüşse pil değişimi en kalıcı çözüm olabilir.

--- Aday B ---
Önce şarjı neyin tükettiğine bak. Ayarlardaki pil kullanımı ekranında hangi uygulamaların en çok enerji harcadığını görebilirsin. Kullanmadığın hâlde listenin başında duran bir uygulama varsa kapatıp farkı gözle. Ekran parlaklığını biraz düşürmek ve pil tasarrufunu açmak da günlük kullanımda işe yarar.

Bilgisayar eskiden aynı işlerde daha uzun dayanıyorsa pil sağlığını kontrol et. Windows’ta `powercfg /batteryreport` komutuyla pil raporu alabilir, Mac’te Pil ayarlarından pil sağlığına bakabilirsin. Pilin tam şarj kapasitesi ilk günkü kapasitesinin çok altındaysa değişim işe yarayabilir. Sorun birden başladıysa son yüklediğin uygulamalara da bak. Arka planda çalışan bir uygulama, bilgisayar boşta dururken bile şarjı tüketebilir.

=== G2: Şiir ===
Görev: Sonbahar akşamında bir vapurda geçen, 8 ile 12 dize arasında kısa bir şiir yaz.

--- Aday A ---
Vapur iskeleden ayrılırken  
rüzgâr bir çınar yaprağını güverteye attı.  
Ayakkabımın ucunda kaldı,  
ben çekilince o da yürüdü.  
Camın önünde iki çay soğudu,  
karşı kıyıda evler birer birer yandı.  
Bir çocuk parmağıyla cama yol çizdi,  
yol, camın buğusunda yarıda kaldı.  
İnerken yaprak çoktan yoktu.  
Kıyıya ikimizden önce varmış olabilir.

--- Aday B ---
Akşam, vapurun camında birikiyor.  
Martılar kıyıya dönüyor birer birer.  
Islak bir yaprak, kimsenin oturmadığı  
tahta sıraya yapışmış.  
İnce belli bardak kayıyor masada,  
tutuyorum, vapur dönerken.  
Karşı kıyıda bir pencere yanıyor,  
sonra hemen yanındaki.  
İskeleye yanaşırken kalkıyor herkes.  
Yaprak, suya bizden önce iniyor.

=== G3: Kısa hikâye ===
Görev: Yağmurlu bir günde bir otobüs durağında geçen, yaklaşık 150 kelimelik kısa bir hikâye yaz.

--- Aday A ---
Yağmur, durağın çatısındaki çatlağı bulmuştu. Damlalar Nermin’in elindeki sarı zarfın tam üstüne düşüyordu. Zarfı çantasına koydu, sonra çıkarıp adresi bir daha okudu.

Yanındaki çocuk, “Ters yöndesiniz,” dedi. Nermin başını kaldırınca çocuk zarfın üstündeki sokağı gösterdi. “Bizim sokak. Karşıdan bineceksiniz.”

Nermin karşıdaki durağa baktı. Bir adam, şemsiyesini kapatmış, otobüse biniyordu. Yıllardır görmediği oğlunu, insanın birini uzaktan tanımasına yetecek en küçük hareketinden tanıdı. Şemsiyeyi silkelemeden önce hep iki kez yere vururdu.

Otobüs gitti. Çocuk, “Bir sonraki on dakikaya gelir,” dedi.

Nermin zarfı açtı. İçinde oğluna üç akşamda yazdığı, ertesi sabah da yarısını çizdiği bir mektup vardı. Telefonunu çıkardı. Numarayı ezbere biliyordu. Oğlu ikinci çalışta açtı.

“Az önce otobüse bindin,” dedi Nermin.

Kısa bir sessizlik oldu. Sonra oğlunun kapıya doğru seslendiğini duydu.

“Bir durak sonra iniyorum,” dedi oğlu. “Olduğun yerde kal.”

Nermin telefonu kapatıp bankın kuru ucuna kaydı. Yanındaki ıslak yeri çantasından çıkardığı bir mendille sildi.

--- Aday B ---
Otobüs durağının çatısı tam ortasından akıyordu. Nermin, ayakkabısının ucuyla yerdeki suyu oluğa doğru itti. Yanındaki çocuk, montunun içine sakladığı resim dosyasını biraz daha yukarı çekti.

“Ne var içinde?”

“Ev. Daha doğrusu bizim eski ev.”

Dosyanın köşesinden kırmızı bir çatı görünüyordu. Nermin o çatıyı tanıdı. Geçen ay yıkılan ev, bakkalın hemen yanındaydı. Önündeki dut ağacını da sökmüşlerdi.

“Dutu çizdin mi?”

Çocuk başını salladı. Dosyayı açıp ağacı gösterdi. Dalların arasında mor bir leke vardı. Boya sandı Nermin. Çocuk, “Gerçek dut,” dedi. “Kâğıda sürdüm. Yıkmadan bir gün önce.”

Otobüs geldiğinde kaldırımdaki su, durağın içine kadar sıçradı. Nermin bir adım öne çıkıp dosyanın önünü çantasıyla kapattı. Çocuk resmini yeniden montunun içine soktu. Ön kapı açılınca Nermin kenara çekilip ona yol verdi.

İçeride yan yana iki boş yer vardı. Çocuk pencere kenarına geçti. Otobüs eski evin önünden geçerken başını cama çevirdi. Eli hâlâ montunun içindeydi.

=== G4: Blog yazısı ===
Görev: Uzaktan çalışmanın üretkenliğe etkisini tartışan, yaklaşık 200 kelimelik bir blog yazısı yaz.

--- Aday A ---
Uzaktan çalışınca güne yolda harcadığınız süreyi geri kazanarak başlarsınız. O süreyi kesintisiz bir çalışma bloğuna ayırabiliyorsanız rapor yazmak, tasarım yapmak veya bir sorunu incelemek kolaylaşır. Ama evde sessiz bir köşeniz yoksa ya da ekip gün boyu anında yanıt bekliyorsa, masa başında geçirdiğiniz süre uzarken tamamladığınız iş azalabilir.

Ortak işlerde tablo biraz farklı. Ofiste yan masaya sorup iki dakikada çözeceğiniz bir konu, mesajlaşmada yarım gün bekleyebilir. Özellikle yeni başlayan biri için kime, neyi, ne zaman soracağını öğrenmek de işin parçasıdır. Kararların ve sorumlulukların yazılı olması bu yükü azaltır. Öte yandan her belirsizlik için toplantı açmak, evden çalışmanın sağladığı odak süresini tüketir.

Bu yüzden üretkenliği çevrim içi kalma süresiyle ölçmek yanıltıcıdır. Teslim edilen işin kalitesine, bir kararın ne kadar sürede alındığına ve beklemeler yüzünden kaç işin aksadığına bakmak daha anlamlıdır. Bir ekip evden çalışırken daha çok iş bitirebilir ama aynı dönemde düzeltme talepleri de artıyorsa, kazanılan hızın bir kısmı yeniden çalışmaya gidiyordur.

Düzeni işin türüne göre kurmak bu farkı görünür kılar. Örneğin ekip karmaşık bir işe kısa bir görüşmeyle başlayabilir, ardından herkes kendi bölümünü kesintisiz tamamlayabilir. Böylece birlikte geçirilen zaman karar vermeye, tek başına geçirilen zaman da işi ilerletmeye ayrılır.

--- Aday B ---
Evden çalıştığım bir günde öğleye kadar raporu bitirebilirim. Ertesi gün aynı raporun tek bir paragrafı için üç kişiden yanıt beklerim. İki günü de evde geçirdim. Aradaki farkı, yaptığım işin ne kadar kesintisiz zaman ve ne kadar iş birliği gerektirdiği belirledi.

Yazı yazarken, kod incelerken ya da veriyle uğraşırken sessiz bir saat çok işe yarar. Yolda geçecek zamanı geri kazanmak da günün temposunu değiştirebilir. Evde bakım sorumluluğu varsa veya çalışma masası ortak kullanılıyorsa o sessiz saati bulmak zorlaşır. Ofiste de benzer bir durum yaşanır. Yan masadaki birine soru sormak işi hızlandırırken masaya uğrayan herkes dikkatinizi dağıtabilir.

Bir de bekleme süresi var. Yanıtı beş dakikada alınabilecek bir soru mesaj kutusunda saatlerce kalırsa bütün ekip yavaşlayabilir. Kimin karar vereceğini ve o kişiye hangi kanaldan ulaşılacağını baştan bilmek bu süreyi kısaltır. Yeni başlayan biri için kısa bir ekran paylaşımı da uzun bir mesaj dizisinden daha işe yarayabilir.

Uzaktan çalışmanın etkisini görmek isteyen bir ekip, haftanın sonunda kaç saat çevrim içi kaldığına bakmak yerine teslim edilen işlere bakabilir. Hangi işler zamanında bitti? Hangileri onay bekledi ya da yeniden yapıldı? Bu sorulara verilen yanıtlar, ekibin hangi işleri birlikte yapmasının, hangileri için kesintisiz zaman ayırmasının daha verimli olacağını gösterir.

=== G5: İş e-postası ===
Görev: Bir müşteriye, siparişinin teslimatının iki gün gecikeceğini bildiren kısa ve kibar bir e-posta yaz. Müşteri adı yerine [AD SOYAD], sipariş numarası yerine [SİPARİŞ NO] yer tutucusunu kullan.

--- Aday A ---
**Konu** — [SİPARİŞ NO] numaralı siparişin teslimatı

Sayın [AD SOYAD],

[SİPARİŞ NO] numaralı siparişiniz, planlanan tarihten iki gün sonra teslim edilecektir. Gecikme nedeniyle özür diler, anlayışınız için teşekkür ederiz.

Saygılarımızla

--- Aday B ---
**[SİPARİŞ NO] numaralı siparişinizin teslimatı**

Sayın [AD SOYAD],

[SİPARİŞ NO] numaralı siparişiniz, planlanan teslimat tarihinden iki gün sonra elinize ulaşacak. Gecikme nedeniyle özür diler, anlayışınız için teşekkür ederiz.

Saygılarımızla

=== G6: Resmî dilekçe ===
Görev: Belediyeye, mahalledeki bir sokak lambasının arızalandığını bildiren kısa bir dilekçe yaz. Ad, adres ve tarih için [AD SOYAD], [ADRES], [TARİH] yer tutucularını kullan.

--- Aday A ---
**İlgili Belediye Başkanlığına**

Mahallemizde [ADRES] adresi önünde bulunan sokak lambası arızalandığı için yanmamaktadır. Lambanın onarılmasını arz ederim.

[TARİH]  
[AD SOYAD]

--- Aday B ---
**BELEDİYE BAŞKANLIĞINA**

[ADRES] adresinde bulunan sokak lambası arızalı olduğu için akşam saatlerinde yanmamaktadır.

Arızanın giderilmesini arz ederim.

[TARİH]  
[AD SOYAD]  
İmza

=== G7: Metin düzeltme (olgu kilidi) ===
Görev: Aşağıdaki metni doğal ve akıcı Türkçeye çevir; içerik ve olgular değişmesin, yeni bilgi ekleme:

Günümüzün hızla değişen dünyasında, kütüphaneler toplum hayatında kritik bir rol oynamaktadır. Bu bağlamda, belediye kütüphanesi 12 Mart'ta yeni bir okuma salonu açmıştır. Salon 80 kişilik kapasiteye sahiptir. Ayrıca hafta sonları sabah 09.00'dan akşam 18.00'e kadar hizmet verilmektedir. Sonuç olarak, bu gelişmenin okuma alışkanlığını artırması beklenmektedir.

--- Aday A ---
Hızla değişen dünyamızda kütüphanelerin toplum hayatında önemli bir yeri var. Belediye kütüphanesi 12 Mart’ta 80 kişilik yeni bir okuma salonu açtı. Salon hafta sonları 09.00’dan 18.00’e kadar açık. Yeni salonun okuma alışkanlığını artırması bekleniyor.

--- Aday B ---
Hızla değişen dünyamızda kütüphaneler toplum hayatında önemli bir yer tutuyor. Belediye kütüphanesi 12 Mart’ta 80 kişilik yeni bir okuma salonu açtı. Hafta sonları 09.00 ile 18.00 arasında hizmet veriliyor. Bu gelişmenin okuma alışkanlığını artırması bekleniyor.

=== G8: Seslendirme metni ===
Görev: Evde fesleğen yetiştirmenin püf noktalarını anlatan, yaklaşık 45 saniyelik bir video seslendirme metni yaz.

--- Aday A ---
Fesleğeni evin en çok güneş alan penceresine koy. Günde en az altı saat ışık alabileceği bir yer seç. Saksının altında delik olsun ki fazla su akıp gitsin.

Sulamadan önce toprağa parmağınla dokun. Üstü kuruduysa su ver, saksı tabağında su birikirse dök.

Yemek için birkaç yaprak mı lazım? En tepeden bir yaprak çiftinin hemen üzerinden sapı kes. Böylece fesleğen yanlardan yeni sürgün verir ve gürleşir. Çiçek tomurcuğu görürsen, yaprak toplamaya devam etmek için onu da kopar. İlk hasatta birkaç dal yeter. Bitkinin büyümeye devam edebilmesi için üzerinde bolca yaprak bırak.

--- Aday B ---
Fesleğenini evin en aydınlık penceresinin önüne koy. Bitkin gölgede duruyorsa doğrudan güneşe azar azar alıştır. Saksının altında suyun akabileceği delikler olsun. Sulamadan önce toprağa parmağınla dokun. Üstü kurumuşsa sula, tabağında biriken suyu da dök.

Daha gür büyümesi için sürgünün ucunu, bir çift yaprağın hemen üzerinden kes. Böylece fesleğen o noktadan dallanır. Yapraklarını mutfakta kullanmak için yetiştiriyorsan çiçek tomurcuklarını da gördükçe al. Yemek yaparken en iri yaprakları tek tek koparmak yerine sürgün uçlarını kullan. Hem taze fesleğenin olur hem de bitki dallanmaya devam eder. En güzel kokusunu almak için yaprakları yemeğe ocaktan almadan hemen önce ekle.
