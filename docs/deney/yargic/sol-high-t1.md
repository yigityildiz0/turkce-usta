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
Önce pil kullanımına bak. Bilgisayarın ayarlarında pil bölümünü açıp en çok enerji harcayan uygulamaları kontrol et. Kullanmadığın hâlde üst sıralarda görünen bir uygulama varsa kapat veya arka planda çalışmasını sınırla. Ekran parlaklığını biraz düşürüp güç tasarrufu modunu açmak da şarjın daha uzun gitmesini sağlar.

Pil, bilgisayarı pek kullanmadığın hâlde hızla tükeniyorsa pil sağlığını kontrol et. Tam şarj kapasitesi, tasarım kapasitesinin epey altına inmişse pil eskimiş olabilir. Şarj son günlerde birden daha hızlı bitmeye başladıysa yeni kurduğun uygulamalara da bak. Sorun sürüyorsa pil sağlığı sonucuyla birlikte bilgisayarının modeline göre pil değişimini değerlendirebilirsin.

--- Aday B ---
Önce sistem ayarlarından pil kullanımına bak. Kullanmıyor olsan bile arka planda çalışan bir uygulama listenin başında olabilir. Kullanmadığın uygulamaları kapat, ekran parlaklığını biraz düşür ve pil tasarrufunu aç. Ardından bilgisayarı her zamanki gibi kullanıp şarjın ne kadar dayandığına bak.

Pil, internette gezinirken ya da belge yazarken bile eskisinden çok daha çabuk bitiyorsa pil sağlığını kontrol et. Bilgisayarın pil raporunda tam şarj kapasitesi ile tasarım kapasitesini karşılaştırabilirsin. Arada büyük fark varsa pil yıpranmış olabilir. Kapasite hâlâ iyiyse üreticinin tanılama aracıyla pil testi yap. Sonuca göre pil değişiminin gerekip gerekmediğini daha rahat anlarsın.

=== G2: Şiir ===
Görev: Sonbahar akşamında bir vapurda geçen, 8 ile 12 dize arasında kısa bir şiir yaz.

--- Aday A ---
İskele geriye kayıyor,  
bir el havada kalıyor.  
Güvertede ayakkabıma  
ıslak bir çınar yaprağı yapışmış.  
Camda günün son kızıllığı.  
Karşı kıyıda ışıklar  
birer birer yanıyor.  
Rüzgâr yaprağı alır sanmıştım.  
Vapur yanaşıyor.  
Yaprak benimle iniyor.

--- Aday B ---
Islak bir çınar yaprağı  
biniyor vapura ayakkabımla.  
Üst güvertede sandalyeler boş,  
birinde yağmur birikmiş.  
Çaycı, ince belli bardakları  
iki eliyle topluyor.  
Karşı kıyıda ışıklar yanıyor,  
bir evin perdesi henüz açık.  
Vapur iskeleye sürtünürken  
yaprak düşüyor ayağımdan.

=== G3: Kısa hikâye ===
Görev: Yağmurlu bir günde bir otobüs durağında geçen, yaklaşık 150 kelimelik kısa bir hikâye yaz.

--- Aday A ---
Yağmur, durağın çatısındaki deliği bulmuş, bankın tam ortasına damlıyordu. Nermin, fırından aldığı kâğıt torbayı dizlerinin arasına sıkıştırıp bankın kuru ucuna çekildi. Yanında ayakta bekleyen çocuk, her araba geçişinde kaldırımdan bir adım geri sıçrıyordu.

“Biraz yaklaş,” dedi Nermin. “Buraya su gelmiyor.”

Çocuk oturunca torbadan sıcak ekmek kokusu yayıldı. Nermin ekmeğin ucunu koparıp ona uzattı. Çocuk önce avuçlarını montuna sildi, sonra ekmeği aldı.

Otobüs göründüğünde çocuk ayağa kalktı.

“Ben binmeyeceğim,” dedi. “Babam karşıda. Yağmur dursun diye bekliyorum.”

Karşı kaldırımda, kepengi yarıya inmiş bir dükkânın önünde önlüklü bir adam el sallıyordu. Nermin şemsiyesini açtı.

“Gel, seni geçireyim.”

Otobüs durdu. Şoför kapıyı açıp bir süre bekledi, sonra kapattı. Çocuk, şemsiyenin altından çıkıp dükkâna girene kadar ekmeği iki eliyle tuttu. Babası kapıdan başını uzatıp Nermin’e el salladı. Nermin durağa döndüğünde bankın kuru ucuna da su yürümüştü. Bir sonraki otobüsü ayakta beklerken kendine de bir parça ekmek kopardı.

--- Aday B ---
Durağın tavanından tam bankın ortasına su damlıyordu. Derya, pasta kutusunu montunun içine soktu. Pastaneci “Düz tut,” demişti. Durağa koşarken bunu çoktan unutmuştu. Kutuyu açıp baktı. Kremanın üstündeki yazı bir yana kaymış, “baba” kelimesinin son harfi kapağa bulaşmıştı.

Yanında bekleyen çocuk, kutunun içine bakmak için parmak uçlarına kalktı. Derya kapağı biraz daha kaldırdı.

“Mum var mı?” dedi çocuk.

Derya cebini yokladı. Beş mum, bir de ıslanmış kibrit kutusu. Kibritlerden birini kutunun kuru kalmış köşesine sürttü. Ucu dağıldı. Çocuk annesinin kolunu çekip pastayı gösterdi.

Otobüs sokağın başında görününce herkes kaldırımın kenarına toplandı. Derya yerinde kaldı. Şoför onu görünce önce saatine baktı, sonra ön kapıyı açtı.

“Bu yağmurda ne işin var burada?”

Derya kutuyu kaldırdı. Babası el frenini çekti. Arkadan biri “Bir dakika bekleriz, kaptan,” dedi. Çocuğun annesi çantasından bir çakmak çıkarıp Derya’ya uzattı. Mumları durağın altında yaktılar. Babası son mumu söndürmek için eğildiğinde üniformasının cebinden biletler döküldü.

=== G4: Blog yazısı ===
Görev: Uzaktan çalışmanın üretkenliğe etkisini tartışan, yaklaşık 200 kelimelik bir blog yazısı yaz.

--- Aday A ---
Evden çalıştığınız bir gün öğleye kadar bir raporu bitirebilir, öğleden sonra tek bir onay için saatlerce bekleyebilirsiniz. Uzaktan çalışmanın üretkenliğe etkisi, yaptığınız işe ve o işi tamamlamak için kimlere ihtiyaç duyduğunuza bağlı.

Yazı yazmak, veri incelemek veya tasarım yapmak gibi kesintisiz dikkat isteyen işlerde, evde sessiz bir köşe büyük fark yaratabilir. Yolda geçen sürenin azalması da güne esneklik katar. Öte yandan, evde çalışma alanı ortaksa ya da gün arka arkaya görüntülü toplantılarla doluysa odaklanmak güçleşir. Evden çalışmanın sağladığı esneklik, mesai akşama sarktığında dinlenme süresini de kısaltabilir.

Ekip işlerinde ise küçük bir sorunun cevabını almak bile gecikebilir. Bir taslak üç kişinin onayını bekliyorsa herkes kendi işini vaktinde bitirdiği hâlde teslim tarihi kayabilir. Kimin karar vereceği ve yanıtın ne zamana kadar gerektiği baştan belliyse ekip üyeleri beklerken günlerini planlayabilir. Yeni başlayan bir çalışan için de kime, hangi kanaldan soru soracağını bilmek işi hızlandırır.

Bir ekibin uzaktan çalışmaya geçtikten sonra daha üretken olup olmadığını anlamak için çevrim içi geçirilen süreye bakmak pek işe yaramaz. İşlerin ne zaman teslim edildiği, kaç kez düzeltmeye döndüğü ve çalışanların yetiştirmek için mesaiyi ne sıklıkta uzattığı daha çok şey söyler. Raporlar daha hızlı çıkıyor ama her teslimden sonra daha fazla düzeltme gerekiyorsa kazanılan sürenin bir kısmı orada harcanıyordur.

--- Aday B ---
Evden çalıştığınız günlerde işe gidip gelmeye ayırdığınız zaman size kalır. Sabah o vakitte bir raporu bitirebilirsiniz. Takviminiz toplantılarla doluysa raporu açmaya öğleden önce fırsat bulamayabilirsiniz.

Sessiz bir köşesi olan biri, ofiste sık sık bölündüğü bir işi evde tek oturuşta tamamlayabilir. Aynı kişi, evde bakım sorumluluğu üstlendiği günlerde kesintisiz yarım saat bulmakta zorlanabilir. Ortak işlerde ise başka bir sorun çıkar. Ofiste masasına uğrayıp iki dakikada soru sorabileceğiniz bir ekip arkadaşı, uzaktan çalışırken mesajınızı saatler sonra görebilir. Kararı kimin vereceği ve acil bir durumda kimi arayacağınız belliyse o sırada işin durma ihtimali azalır.

Mesajlara anında yanıt verme beklentisi de dikkati dağıtır. Ekip hangi işlerin hemen ele alınacağını baştan konuştuğunda bildirimleri bir süre kapatmak kolaylaşır. Yeni başlayanlarınsa soru sorabilecekleri birine düzenli olarak ulaşabilmesi, küçük bir belirsizlik yüzünden saatler kaybetmelerini önleyebilir.

Uzaktan çalışmanın etkisini görmek için birkaç hafta boyunca teslim sürelerine ve teslimden sonra yeniden açılan işlere bakılabilir. Bir tasarım ekibi örneğin ilk taslakları evden çalışırken daha erken teslim ediyor olabilir. Ama ekip üyeleri müşteri beklentisini farklı yorumladığı için taslakları baştan yapmak gerekiyorsa ilk teslim tarihi tek başına bir şey söylemez. Süreyi hesaplarken işin kabul edilene kadar aldığı zamanı da hesaba katmak gerekir.

=== G5: İş e-postası ===
Görev: Bir müşteriye, siparişinin teslimatının iki gün gecikeceğini bildiren kısa ve kibar bir e-posta yaz. Müşteri adı yerine [AD SOYAD], sipariş numarası yerine [SİPARİŞ NO] yer tutucusunu kullan.

--- Aday A ---
**[SİPARİŞ NO] numaralı siparişinizin teslimatı**

Sayın [AD SOYAD],

[SİPARİŞ NO] numaralı siparişiniz, planlanan teslim tarihinden iki gün sonra teslim edilecektir.

Anlayışınız için teşekkür ederiz.

Saygılarımızla

--- Aday B ---
**Siparişinizin teslimatı hakkında**

Sayın [AD SOYAD],

[SİPARİŞ NO] numaralı siparişiniz planlanan tarihten iki gün sonra teslim edilecek. Anlayışınız için teşekkür ederiz.

Saygılarımızla

=== G6: Resmî dilekçe ===
Görev: Belediyeye, mahalledeki bir sokak lambasının arızalandığını bildiren kısa bir dilekçe yaz. Ad, adres ve tarih için [AD SOYAD], [ADRES], [TARİH] yer tutucularını kullan.

--- Aday A ---
**Belediye Başkanlığına**

Mahallemizde [ADRES] adresindeki sokak lambası arızalanmıştır. Lambanın onarılmasını arz ederim.

[TARİH]  
[AD SOYAD]  
İmza

--- Aday B ---
**İLGİLİ BELEDİYE BAŞKANLIĞINA**

Aşağıda belirttiğim adresteki sokak lambası çalışmamaktadır. Arızanın giderilmesini arz ederim.

[TARİH]  
[AD SOYAD]  
İmza  
[ADRES]

=== G7: Metin düzeltme (olgu kilidi) ===
Görev: Aşağıdaki metni doğal ve akıcı Türkçeye çevir; içerik ve olgular değişmesin, yeni bilgi ekleme:

Günümüzün hızla değişen dünyasında, kütüphaneler toplum hayatında kritik bir rol oynamaktadır. Bu bağlamda, belediye kütüphanesi 12 Mart'ta yeni bir okuma salonu açmıştır. Salon 80 kişilik kapasiteye sahiptir. Ayrıca hafta sonları sabah 09.00'dan akşam 18.00'e kadar hizmet verilmektedir. Sonuç olarak, bu gelişmenin okuma alışkanlığını artırması beklenmektedir.

--- Aday A ---
Dünyanın hızla değiştiği bugünlerde kütüphaneler toplum hayatında önemli bir yer tutuyor. Belediye kütüphanesi 12 Mart’ta 80 kişilik yeni bir okuma salonu açtı. Salon hafta sonları 09.00’dan 18.00’e kadar açık. Yeni salonun okuma alışkanlığını artırması bekleniyor.

--- Aday B ---
Dünyanın hızla değiştiği günümüzde kütüphaneler toplum yaşamında önemli bir yer tutuyor. Belediye kütüphanesi, 12 Mart’ta 80 kişilik yeni bir okuma salonu açtı. Hafta sonları 09.00 ile 18.00 arasında hizmet veriliyor. Yeni salonun okuma alışkanlığını artırması bekleniyor.

=== G8: Seslendirme metni ===
Görev: Evde fesleğen yetiştirmenin püf noktalarını anlatan, yaklaşık 45 saniyelik bir video seslendirme metni yaz.

--- Aday A ---
Fesleğeninizi günün birkaç saati güneş alan aydınlık bir pencerenin önüne koyun. Saksının altında delik olsun ki suladığınızda fazla su akıp gitsin. Sulama zamanını anlamak için toprağa dokunun. Üstü kurumuşsa sulayın, hâlâ nemliyse biraz bekleyin. Saksı tabağında su birikirse boşaltın.

Fesleğen biraz büyüyünce yaprakları tek tek koparmak yerine sürgünün ucunu, bir yaprak çiftinin hemen üzerinden alın. O noktadan yeni dallar çıkar ve bitki gürleşir. Yaprak toplamak istiyorsanız çiçek tomurcuklarını da erkenden koparın. Böylece mutfakta kullanmak için her seferinde birkaç taze dalınız olur.

--- Aday B ---
Fesleğeni evin en çok güneş alan penceresine koy. Saksının altında delik olsun ki fazla su akıp gitsin. Sulamadan önce toprağa parmağınla dokun. Üstü hâlâ nemliyse bekle. Kurumuşsa sula, tabakta biriken suyu da dök.

Yaprak toplarken sürgünün ucuna bak. İki yaprağın karşılıklı çıktığı yeri bul ve hemen üstünden kes. Böylece fesleğen o noktadan iki yana dallanır. Bir seferde birkaç sürgün ucu alıp bitkinin üzerinde bolca yaprak bırak. Yaprağı için yetiştiriyorsan çiçek tomurcuklarını da açmadan kopar.
