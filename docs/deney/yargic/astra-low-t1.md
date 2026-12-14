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
Önce hangi uygulamaların pili en çok tükettiğine bak. Windows kullanıyorsan Ayarlar → Sistem → Güç ve pil → Pil kullanımı bölümünde bunu görebilirsin. Arka planda çalışan ve pek kullanmadığın uygulamaları kapat.

Ekran parlaklığını biraz düşürüp pil tasarrufu modunu açmayı dene. Ekranın yenileme hızı 120 veya 144 Hz ise şarjdayken 60 Hz’e indirmek de pil süresini uzatabilir.

Bilgisayarın birkaç yıllıksa pilin kapasitesi azalmış olabilir. Bunu anlamak için Windows’ta Komut İstemi’ni açıp `powercfg /batteryreport` yaz. Oluşan raporda tam şarj kapasitesini (Full Charge Capacity) tasarım kapasitesiyle (Design Capacity) karşılaştır. Arada büyük bir fark varsa pili değiştirmeyi düşünebilirsin.

--- Aday B ---
Önce hangi uygulamaların pili en çok tükettiğine bak. Windows kullanıyorsan Ayarlar → Sistem → Güç ve pil → Pil kullanımı bölümünden bunu görebilirsin. Arka planda çalışmasına gerek olmayan uygulamaları kapat.

Şarjın daha uzun süre dayanması için şunları da deneyebilirsin:

- Ekran parlaklığını rahatça okuyabildiğin seviyeye indir.
- Pil tasarrufu modunu aç.
- Kullanmadığın zaman klavye aydınlatmasını kapat.
- Ekranın kendiliğinden kapanma süresini kısalt.

Bilgisayarın eskiden aynı kullanımda çok daha uzun süre dayanıyorsa pilin kapasitesi azalmış olabilir. Pil sağlığını kontrol etmekte fayda var.

Bilgisayarının marka ve modelini, kaç yıllık olduğunu ve tam şarjla yaklaşık kaç saat kullanabildiğini yazarsan sorunun kaynağını daha kolay belirleyebiliriz.

=== G2: Şiir ===
Görev: Sonbahar akşamında bir vapurda geçen, 8 ile 12 dize arasında kısa bir şiir yaz.

--- Aday A ---
Vapur kalktı, ekim akşamıydı.  
İskelede bir gazete havalandı.  
Çaycı son bardakları toplarken  
camlar buğulandı usul usul.  

Karşımda bir kadın, dizinde bir hırka,  
sökülmüş bir düğmeyi dikiyordu.  
İğneyi her kaldırışında  
bir ışık geçiyordu altından.  

Bir ara başını kaldırdı.  
İkimiz de kaçırmışız Kız Kulesi’ni.

--- Aday B ---
Vapur kalktı, iskelede kaldı  
bir çınarın son sarı yaprağı.  
Rüzgâr çayımı soğuttu benden önce,  
ellerimi bardağa sardım.  

Karşı kıyıda birer birer  
akşam yemeğine oturdu evler.  
Yanımdaki adam gazetesini katladı,  
denize bakacak yer açıldı.  

Biraz daha uzun sürseydi yol,  
belki sana yazardım.

=== G3: Kısa hikâye ===
Görev: Yağmurlu bir günde bir otobüs durağında geçen, yaklaşık 150 kelimelik kısa bir hikâye yaz.

--- Aday A ---
Yağmur başladığında durakta yalnızca ikimiz vardık. Yaşlı adam, elindeki çiçekleri ıslanmasın diye paltosunun içine sokmuştu. Ben de telefonumun ekranından otobüsün kaç dakika sonra geleceğine bakıyordum.

“Evladım, saat kaç?”

“Beşi on geçiyor.”

Başını salladı. Beş dakika sonra yine sordu. Üçüncüsünde telefonumu cebime koymadım.

“Bir yere mi yetişeceksiniz?”

“Hanımı bekliyorum. Bugün emekli oluyor. Otuz iki senedir şu otobüsten iner, ilk defa karşılamaya geldim.”

Durağın önünde bir otobüs durdu. Adam doğruldu. İnen iki yolcu da erkekti.

Yağmur iyice hızlandı. Şemsiyemi açıp yanına geçtim. Biraz sonra benim otobüsüm geldi. Elimle şoföre devam etmesini işaret ettim.

Sonraki otobüsten lacivert pardösülü bir kadın indi. Adam çiçekleri çıkarırken birkaç karanfil yere düştü.

Kadın bizi görünce gülmeye başladı.

“Yahu Nihat, sabah sana ne dedim ben?”

Adam dönüp bana baktı.

“Şemsiyeni al, dedi. Şimdi hatırladım.”

Kadın çantasından katlanır bir şemsiye çıkarıp kocasının başına tuttu. Ben de eğilip karanfilleri topladım.

--- Aday B ---
Yağmur başlayınca durağın çatısındaki deliği ilk ben fark ettim. Bir adım sola kaydım. Yanımdaki yaşlı adam da kaydı.

“Orası da birazdan damlatır,” dedi.

Gerçekten de damlattı.

Adamın elinde, ağzı lastikle tutturulmuş bir ayakkabı kutusu vardı. Kendi omzu sırılsıklam olmuştu ama kutunun üstüne tek damla düşürmüyordu.

İlk otobüs geldi. Binmedi. İkinciyi de kaçırınca hangi hattı beklediğini sordum.

“Ben otobüs beklemiyorum ki,” dedi. “Torunum gelecek.”

Kutunun kapağını araladı. İçinde altı tane un kurabiyesi vardı. Birinin kenarı kırılmıştı.

“Şunu sen ye bari. Saymasını yeni öğrendi, yarım görünce ne yapacağını şaşırıyor.”

Kurabiyeyi daha bitirmemiştim ki karşı kaldırımda sarı yağmurluklu bir çocuk belirdi. Annesinin elinden kurtulup koşarak durağa geldi.

“Dede, kaç tane yaptın?”

“Beş.”

Çocuk kutuyu açtı, kurabiyeleri tek tek saydı. Sonra dönüp bana baktı.

“Ağzında ne var senin?”

Adam cebinden mendilini çıkarıp bıyıklarını sildi. Gülünce omuzları öyle bir sarsıldı ki yakasından içeri biriken su boşaldı.

=== G4: Blog yazısı ===
Görev: Uzaktan çalışmanın üretkenliğe etkisini tartışan, yaklaşık 200 kelimelik bir blog yazısı yaz.

--- Aday A ---
## Evden çalışınca daha mı çok iş bitiriyoruz?

Sabah işe yetişmek için yolda geçirdiğiniz bir saati düşünün. Evden çalıştığınızda o saati biraz daha uyuyarak ya da günün en zor işine erkenden başlayarak değerlendirebilirsiniz. Peki, akşam bilgisayarı kapattığınızda listenizden kaç iş eksilmiş oluyor?

Yanıt, büyük ölçüde yaptığınız işe ve ekibinizin nasıl çalıştığına bağlı.

Bir rapor hazırlarken iki saat boyunca kimsenin masanıza uğramaması büyük avantaj. Ancak ekip arkadaşlarınız her mesaja birkaç dakika içinde yanıt vermenizi bekliyorsa evde de dikkatinizi toplamakta zorlanabilirsiniz. Üstelik ofiste yan masaya dönüp sorabileceğiniz bir sorunun yanıtını bazen öğleden sonraya kadar beklemeniz gerekir.

Evdeki çalışma koşulları da en az ekip alışkanlıkları kadar etkili. Kapısını kapatabileceğiniz bir odada çalışmakla mutfak masasını ev halkıyla paylaşmak arasında ciddi bir fark var.

Bir de mesainin nerede bittiği meselesi var. Akşam yemeğinden sonra bilgisayarı tekrar açıp birkaç işi daha tamamladığınızda o gün verimli çalıştığınızı düşünebilirsiniz. Belki de yalnızca iki saat fazla çalıştınız.

Uzaktan çalışmanın size ne kadar yaradığını anlamak için birkaç hafta boyunca tamamladığınız işleri ve bunlara ayırdığınız süreyi birlikte takip edin. Düzeltme için geri dönen işleri de hesaba katın. Hangi günlerde daha rahat yetiştiğinizi gördüğünüzde, çalışma düzeninizde neyi değiştirmeniz gerektiği de belirginleşir.

--- Aday B ---
Sabah işe gitmek için yolda geçirdiğiniz bir saat size kalsa o saati nasıl kullanırdınız? Biraz daha uyumak bile günün ilk toplantısına daha dinç katılmanızı sağlayabilir. Uzaktan çalışmanın üretkenliğe etkisi bazen bilgisayarın başına oturmadan başlıyor.

Özellikle uzun süre dikkat isteyen işlerde evden çalışmanın belirgin bir avantajı var. Bir raporun en zor bölümünü yazarken kapınızı çalan ya da masanıza uğrayan kimse yoksa düşüncenizi kaldığınız yerden toparlamakla vakit kaybetmiyorsunuz. Tabii ekip arkadaşlarınız her mesaja hemen yanıt vermenizi bekliyorsa ofisteki kesintiler bu kez ekranın köşesinde beliriyor.

Bir de işin öbür yüzü var. Ofiste yan masaya dönüp iki dakikada çözeceğiniz bir sorun, evde birinin mesajınızı görmesini beklerken bütün öğleden sonranızı alabilir. Hele işe yeni başladıysanız kime neyi soracağınızı öğrenmek bile zaman alır.

Peki bir ekip evden çalışırken daha üretken olup olmadığını nasıl anlayabilir? Önce birkaç hafta boyunca benzer işlerin ne kadar sürede tamamlandığına, kaç kez düzeltme gerektiğine ve nerelerde bekleme yaşandığına bakabilir. Mesai saatlerini de hesaba katmak gerek. Eskiden altıda bilgisayarı kapatan biri aynı işi yetiştirmek için artık akşam dokuzda yeniden masasına oturuyorsa teslim takviminde her şey yolunda görünebilir.

=== G5: İş e-postası ===
Görev: Bir müşteriye, siparişinin teslimatının iki gün gecikeceğini bildiren kısa ve kibar bir e-posta yaz. Müşteri adı yerine [AD SOYAD], sipariş numarası yerine [SİPARİŞ NO] yer tutucusunu kullan.

--- Aday A ---
Konu: [SİPARİŞ NO] numaralı siparişinizin teslimatı

Sayın [AD SOYAD],

[SİPARİŞ NO] numaralı siparişiniz, planlanan teslim tarihinden iki gün sonra elinize ulaşacak.

Gecikme nedeniyle özür dileriz. Siparişinizle ilgili sorularınız için bu e-postayı yanıtlayarak bize ulaşabilirsiniz.

Saygılarımızla,  
Müşteri Hizmetleri

--- Aday B ---
**Konu — [SİPARİŞ NO] numaralı siparişinizin teslimatı**

Sayın [AD SOYAD],

[SİPARİŞ NO] numaralı siparişiniz, planlanan teslimat tarihinden iki gün sonra adresinize ulaşacak.

Gecikme nedeniyle özür dileriz. Siparişinizle ilgili sorularınız için bu e-postayı yanıtlayabilirsiniz.

Anlayışınız için teşekkür ederiz.

Saygılarımızla,  
Müşteri Hizmetleri

=== G6: Resmî dilekçe ===
Görev: Belediyeye, mahalledeki bir sokak lambasının arızalandığını bildiren kısa bir dilekçe yaz. Ad, adres ve tarih için [AD SOYAD], [ADRES], [TARİH] yer tutucularını kullan.

--- Aday A ---
BELEDİYE BAŞKANLIĞINA

[TARİH]

Mahallemizde, [ADRES] adresindeki sokak lambası arızalandığı için sokağın bu bölümü geceleri karanlıkta kalmaktadır.

Arızanın giderilmesi için gerekli işlemlerin yapılmasını arz ederim.

[AD SOYAD]  
İmza

Adres: [ADRES]

--- Aday B ---
**BELEDİYE BAŞKANLIĞINA**

[TARİH]

**Konu — Sokak lambası arızası**

Mahallemizde, [ADRES] adresinde bulunan sokak lambası yanmamaktadır. Bu nedenle sokağın ilgili bölümü akşam saatlerinde karanlık kalmaktadır.

Arızanın giderilmesini arz ederim.

[AD SOYAD]  
İmza

=== G7: Metin düzeltme (olgu kilidi) ===
Görev: Aşağıdaki metni doğal ve akıcı Türkçeye çevir; içerik ve olgular değişmesin, yeni bilgi ekleme:

Günümüzün hızla değişen dünyasında, kütüphaneler toplum hayatında kritik bir rol oynamaktadır. Bu bağlamda, belediye kütüphanesi 12 Mart'ta yeni bir okuma salonu açmıştır. Salon 80 kişilik kapasiteye sahiptir. Ayrıca hafta sonları sabah 09.00'dan akşam 18.00'e kadar hizmet verilmektedir. Sonuç olarak, bu gelişmenin okuma alışkanlığını artırması beklenmektedir.

--- Aday A ---
Günümüzde dünya hızla değişirken kütüphaneler toplum yaşamında önemli bir yer tutuyor. Belediye kütüphanesi 12 Mart’ta 80 kişilik yeni bir okuma salonu açtı. Hafta sonları da 09.00 ile 18.00 arasında hizmet veriliyor. Yeni salonun açılmasıyla okuma alışkanlığının yaygınlaşması bekleniyor.

--- Aday B ---
Hızla değişen günümüz dünyasında kütüphaneler toplum hayatında önemli bir yer tutuyor. Belediye kütüphanesi 12 Mart’ta 80 kişilik yeni bir okuma salonu açtı. Hafta sonları da 09.00-18.00 saatleri arasında hizmet veriliyor. Yeni salonun okuma alışkanlığını yaygınlaştırması bekleniyor.

=== G8: Seslendirme metni ===
Görev: Evde fesleğen yetiştirmenin püf noktalarını anlatan, yaklaşık 45 saniyelik bir video seslendirme metni yaz.

--- Aday A ---
Fesleğeninizin birkaç dal uzatıp öylece kalmasını istemiyorsanız işe doğru yer seçerek başlayın.

Fesleğen güneşi sever. Saksıyı günde en az altı saat güneş alan bir pencerenin önüne koyun. Altında mutlaka suyun akabileceği delikler olsun.

Peki, ne sıklıkla sulamalı? Parmağınızı toprağa hafifçe batırın. Üst kısmı kurumuşsa sulama vakti gelmiş demektir. Tabakta biriken suyu da dökmeyi unutmayın.

Gelelim fesleğeni gürleştiren küçük bir püf noktasına. Yaprakları alttan tek tek koparmak yerine dalın ucunu, bir çift yaprağın hemen üzerinden kesin. Böylece o noktadan yeni dallar çıkar.

Çiçek tomurcuklarını da erkenden alırsanız fesleğeniniz daha uzun süre taze yaprak verir.

--- Aday B ---
Fesleğeninizi mutfakta yetiştirmek istiyorsanız önce güneşin en uzun süre vurduğu pencereyi bulun. Fesleğen günde en az altı saat güneş alırsa güzel gelişir.

Saksının altında mutlaka delik olsun. Sulamadan önce parmağınızla toprağı yoklayın. Üst kısmı kurumuşsa alttan su süzülene kadar sulayın. Tabakta biriken suyu da dökün.

Gelelim en keyifli kısmına, yaprak toplamaya.

Alttaki iri yaprakları tek tek koparmak yerine dalın ucunu, karşılıklı iki yaprağın hemen üzerinden kesin. Bir süre sonra o yaprakların dibinden iki yeni dal çıktığını göreceksiniz.

Çiçek tomurcuklarını da erkenden koparırsanız fesleğeniniz daha uzun süre taze yaprak verir.
