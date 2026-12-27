# Yapay zekâ izleri ve olgu kilidi

Türkçesi çeviri gibi duyulan, kalıplara yaslanan veya gereğinden süslü bir metni düzeltirken bu dosyayı aç. Her değişikliği iki soruyla sınayıp metni teslim et. Cümle kendi sicilinde doğal mı, kaynakla aynı şeyi mi söylüyor?

## İçindekiler

- [1. Kuralların sırası](#1-kuralların-sırası)
- [2. Çeviri kalıpları](#2-çeviri-kalıpları)
- [3. Geçişler, yüklemler ve arayüz dili](#3-geçişler-yüklemler-ve-arayüz-dili)
- [4. Sohbet ve destek dili](#4-sohbet-ve-destek-dili)
- [5. Yapısal tuzaklar](#5-yapısal-tuzaklar)
- [6. Aşırı zenginleştirme](#6-aşırı-zenginleştirme)
- [7. Olgu kilidi](#7-olgu-kilidi)
- [8. Yanlış pozitifler](#8-yanlış-pozitifler)
- [9. Redaksiyon teşhisi](#9-redaksiyon-teşhisi)
- [10. On saniyelik son kontrol](#10-on-saniyelik-son-kontrol)

## 1. Kuralların sırası

Model, arama sonucunda eşleşen her ifadeyi hata sayınca doğru bir terimi değiştirebilir veya iddianın şiddetini artırabilir. Önce değişikliğin hangi kurala dayandığını belirle.

| Düzey | Karar |
| --- | --- |
| **[Kesin]** | Yazım ve dil bilgisi kurallarına uy. Olguyu, atfı, kapsamı ve kesinlik derecesini koru. Aynen aktarılan bölümü özgün biçimiyle bırak. |
| **[Varsayılan]** | Kof fiili aç, kalıp yığınına müdahale et, hitabı tutarlı tut. İfade iş görüyorsa ve sicile uyuyorsa koru. |
| **[Zanaat]** | Cümle boyuna, geçişe, tekrara ve ritme anlamla ve kulakla karar ver. Yazarın sesini ölçü al. |

Kullanıcının biçim ve kapsam talimatını uygula. *Yalnız imla* istendiyse söyleyişe dokunma. Açık bir değişiklik isteği varsa onu uygula ve kaynaktaki diğer olguları koru. Özet istenirse ayrıntı seçimi görevin parçasıdır. Kalan ifadelerin kapsamı ve kesinliği kaynakla aynı olmalı.

- **[Kesin]** “Sonucu bize de bildirdinizmi?” → “Sonucu bize de bildirdiniz mi?” Müdahale soru ekine kadar.
- **[Varsayılan]** “Toplantının gerçekleştirilmesi yarına ertelendi.” → “Toplantı yarına ertelendi.” Edilgen yüklem, belli olmayan faili açık bırakır.
- **[Zanaat]** “Üç defa aradım. Üç defa.” → “Üç defa aradım. Üç defa.” İkinci cümle konuşanın vurgusu.

İmla örneğinin dayanağı ve diğer yazım kararları için [TDK, Bazı kelime ve eklerin yazılışı](https://yazim.tdk.gov.tr/content/03-bazi-kelime-ve-eklerin-yazilisi.html) ve [07-tdk-yazim-ve-noktalama.md](07-tdk-yazim-ve-noktalama.md).

## 2. Çeviri kalıpları

**[Varsayılan]** Model İngilizce ifadeyi aktarırken Türkçeye cümle iskeletini de taşıyabilir. Aşağıdaki 25 kalıbı tarama ipucu olarak kullan. Metni sen çeviriyorsan [16-ceviri.md](16-ceviri.md) ile başla. İngilizce sütunu olası bir karşılığı gösterir. Tek tek kullanımların kökeni hakkında hüküm vermez. Sağ sütunda önce ne söylendiğini bul. Somut eylem veya veri kaynakta yoksa boşluğu tahminle kapatma. [Yayın çevirilerinde gözlenen sorunlar](https://dergipark.org.tr/tr/pub/trta/article/358641)

| Kalıp | Olası İngilizce kökü | Doğal çözüm yönü |
| --- | --- | --- |
| 1. Günümüzün hızla değişen dünyasında | *in today’s fast-paced world* | Metnin bildirdiği ilk olayla başla. |
| 2. X’e derinlemesine dalalım | *let’s dive deep into X* | İlk soruyu yanıtla veya ilk işlemi ver. |
| 3. X söz konusu olduğunda | *when it comes to X* | X’i ilgili yargının içine yerleştir. |
| 4. Şunu belirtmek gerekir ki | *it is worth noting that* | Ardından gelen bilgiyi doğrudan söyle. |
| 5. Unutulmamalıdır ki | *it should be remembered that* | Kuralı, koşulu veya uyarıyı yaz. |
| 6. Bu bağlamda | *in this context* | Dayanak gerekiyorsa adını ver. Bağ açıksa cümleye gir. |
| 7. X göz önünde bulundurulduğunda | *taking X into account* | Hangi ölçüte bakıldığını söyle. Nedensellik ekleme. |
| 8. X açısından değerlendirildiğinde | *when evaluated in terms of X* | Ölçütü ilgili sonuçla aynı cümlede ver. |
| 9. Büyük önem taşımaktadır | *is of great importance* | Varsa önemi doğuran olguyu yaz. Vurgu anlamlıysa koru. |
| 10. Kilit rol oynamaktadır | *plays a key role* | Katkıyı aynı ağırlıkla anlat. Etkiyi tek nedene bağlama. |
| 11. X’e ışık tutmaktadır | *sheds light on X* | X’in hangi yönünü açıkladığını yaz. Kanıt derecesini koru. |
| 12. X’e kapı aralamaktadır | *opens the door to X* | Mümkün hâle gelen şeyi söyle. Sonucu olmuş gibi verme. |
| 13. X işlevi görmektedir | *serves as X* | Aracın ne yaptığını veya ne işe yaradığını söyle. |
| 14. X olma özelliğine sahiptir | *has the property of being X* | Niteliği yükleme al. Teknik özellikse adını koru. |
| 15. X’e sahip olmak | *to have X* | Aidiyet, varlık veya mülkiyeti ayır. Gerekiyorsa “X’i var” de. |
| 16. Etkili bir şekilde X yapar | *effectively does X* | X’in nasıl yapıldığını veya ölçülen etkiyi ver. |
| 17. X’in gerçekleştirilmesini sağlamak | *to facilitate the completion of X* | Kimin ne yaptığını yaz. Kolaylaştırma ile tamamlama ayrımını koru. |
| 18. Geniş bir yelpaze sunar | *offers a wide range* | Kaynakta adı geçen seçenekleri ver. |
| 19. Sorunsuz bir deneyim sunar | *provides a seamless experience* | Kaynaktaki kullanıcı eylemini veya performans bulgusunu yaz. |
| 20. Ekibinizi güçlendirin | *empower your team* | Ekibin hangi yetkiyi aldığını veya hangi işi yapabildiğini söyle. |
| 21. Bir üst seviyeye taşıyın | *take it to the next level* | Başarıyı hangi işin veya ölçünün gösterdiğini belirt. |
| 22. Tam potansiyelinizi açığa çıkarın | *unlock your full potential* | Aracın mümkün kıldığı işi yaz. |
| 23. Devrim niteliğinde bir çözüm | *a revolutionary solution* | Belgelenen değişikliği ver. Abartılı iddiayı sessizce doğrulama. |
| 24. Sadece X değil, aynı zamanda Y | *not only X but also Y* | İki ögeyi bağla. Beklentiye itiraz varsa karşıtlığı koru. |
| 25. Günün sonunda / sonuç olarak | *at the end of the day / in conclusion* | Gerekliyse ulaşılan sonucu yaz. Önceki cümleyi yeniden anlatma. |

- “Belgede iki imza yer almaktadır.” → “Belgede iki imza var.” Sayı ve yer korunur.
- “Büyük sorunlara sahipti.” → “Büyük sorunları vardı.” Sorunların ağırlığı kalır.
- “Bu araç, dosyaların karşılaştırılmasını sağlamaktadır.” → “Bu araç dosyaları karşılaştırmaya yarar.” Kaynak, karşılaştırmayı aracın tek başına yaptığını söylemiyor.
- “Kayıtlar gecikmenin nedenine ışık tutuyor.” → “Kayıtlar gecikmenin nedenini anlamaya yardımcı oluyor.” Açıklamanın sınırı korunur.

## 3. Geçişler, yüklemler ve arayüz dili

**[Varsayılan]** Her cümle başına geçiş sözü eklenince ilişkilerin hepsi aynı ağırlıkta görünür. Önce iki cümle arasındaki bağı sor. Düz bir ekleme, gerçek bir karşıtlık ve neden-sonuç ayrı iş görür. İlişki konu akışından anlaşılıyorsa sözü çıkar. Sebep veya karşıtlık silinince cümle değişiyorsa bağı görünür tut. Bir bağlacı sırf önceki paragrafta geçti diye değiştirme. İşlevler için [03-baglaclar-ve-gecisler.md](03-baglaclar-ve-gecisler.md).

**[Varsayılan]** Art arda gelen `-mektedir` yüklemlerinde önce kipin işini belirle. O anda süren işi konuşma dilinde çoğu zaman `-iyor`, genel davranışı geniş zaman, bitmiş işi uygun geçmiş zaman karşılar. `-mıştır` ve `-acaktır` biçimlerine de bağlamı okuyarak karar ver. Aktarım, tahmin, taahhüt ve emir aynı şey değildir. Akademik anlatımda ya da bir tutanakta uzayan diziyi düzeltmek için her yüklemi başka kipe geçirme. Kip farkları için [02-ekler-kipler-ve-ses-olaylari.md](02-ekler-kipler-ve-ses-olaylari.md).

**[Varsayılan]** Arayüzde eylemi ekrandaki adıyla söyle. Bir düğme eylemi, bir durum satırı sonucu, bir hata iletisi bilinen sorunu bildirir. Yapılabilir bir sonraki adım varsa kaynağa dayanarak ekle. Ürün tanıtımında “uçtan uca” süreç kapsamını, “ölçeklenebilir” ise teknik kapasiteyi anlatabilir. Yalnız ürünün doğrulanmış işlevini metne taşı. Öge öge örnekler için [10-arayuz-metni.md](10-arayuz-metni.md), ürün tanıtımı için [15 §2](15-tur-notlari.md#2-ürün-tanıtımı).

- “Kayıt açıldı. Bununla birlikte, form da yayımlandı.” → “Kayıt açıldı. Form da yayımlandı.” Burada ikinci bilgi birincisine ekleniyor.
- “İlk ölçüm geçersiz sayıldı. Bu nedenle ölçüm tekrarlandı.” → “İlk ölçüm geçersiz sayıldığı için tekrarlandı.” Gerekçe görünür kalır.
- “Ekip dosyaları incelemektedir. Şu anda iki kaydı karşılaştırmaktadır.” → “Ekip dosyaları inceliyor. Şu anda iki kaydı karşılaştırıyor.” Devam eden iki eylem korunur.
- “Dosyayı kaydetme işlemini gerçekleştirmek için tıklayınız.” → “Dosyayı kaydet” Düğmenin metni eylemi adlandırır.

## 4. Sohbet ve destek dili

**[Varsayılan]** Yanıtın başına övgü, sonuna genel yardım teklifi eklemek kullanıcıya bir şey yaptırmaz. Bilgi sorusunu yanıtla. Destek isteğinde durumu ve bilinen adımı ver. Kullanıcı bir zorluğu dile getirdiyse kısa bir kabul cümlesi yerinde olabilir. Duygusunu ondan iyi bildiğini söyleme. Teknik sorunda rahatlama telkini ekleme. Sağlık ya da ilişki konuşmasında deneyiminden tanı, kişilik özelliği veya niyet çıkarma.

Bir isteği yerine getirirken “Dürüst olmak gerekirse” gibi girişlerin ardından gelen cümleyi tek başına oku. İçerik aynı kalıyorsa perdeyi kaldır. “Haklısınız” ancak gerçekten bir görüşe katıldığında veya bir düzeltmeyi kabul ettiğinde anlam taşır. Özür ve teşekkür de belirli bir olayla bağ kurduğunda iş görür.

- “Harika bir soru! Dışa aktarma düğmesi sağ üstte.” → “Dışa aktarma düğmesi sağ üstte.”
- “Seni çok iyi anlıyorum. Bağlantı açılmıyorsa gizli bir pencere dene.” → “Bağlantı açılmıyorsa gizli bir pencerede dene.”
- Kullanıcı bütün gün beklediğini ve kaygılandığını söylüyor. “Bu yaşadığın çok sarsıcı bir deneyim.” → “Bütün gün beklemek seni kaygılandırmış.” Yanıtı kullanıcının söylediğine bağla.
- “Umarım yararlı olmuştur! Sorun sürerse hata kodunu gönderin.” → “Sorun sürerse hata kodunu gönderin.”

## 5. Yapısal tuzaklar

**[Varsayılan]** Cümlenin kelimeleri değiştiği hâlde metin aynı şablona dönüyorsa önce iskelete bak. Aşağıdaki örnekler redaksiyon kararı gösterir. Birincil araştırmada cümle başı söylem belirteçleri, `-arak` zincirleri ve kalıp kapanışlar incelenen Türkçe tartışma metinlerinde öne çıkmıştır. Tablodaki her gözlem bu araştırmada ayrı ayrı doğrulanmış bir bulgu sayılmaz. [Türkçe tartışma metinleri araştırması](https://dergipark.org.tr/en/pub/cankujhss/article/1957142)

### Vurgu ve sıralama

| Belirti | Neden takılır, ne yapılır? | Önce → sonra |
| --- | --- | --- |
| Negatif paralellik | Olumsuz yarı yalnız ritmi dolduruyorsa iki özelliği birleştir. Bir yanılgıyı düzelten karşıtlığı koru. | “Kart sadece kapıyı açmaz, aynı zamanda saati de kaydeder.” → “Kart kapıyı açar ve saati kaydeder.” |
| Mekanik üçleme | Üçüncü öge sırf dizi tamamlansın diye geliyorsa yakın anlamlıları toparla. Üç gerçek eylem varsa üçü de kalsın. | “Adres net, açık ve haritada işaretli.” → “Adres açıkça yazılmış ve haritada işaretli.” |
| Sözde derinlik | Bir eylemin sonuna büyük bir hayat dersi yapıştırma. Engeli ve eylemi anlat. | “Çekmeceyi açarak içinde saklı kalan anahtara ulaşmayı başardı.” → “Çekmeceyi açıp içindeki anahtarı buldu.” |

### Kuruluş ve biçim

| Belirti | Neden takılır, ne yapılır? | Önce → sonra |
| --- | --- | --- |
| Kataforik iki nokta | Cümle sürekli birazdan gelecek bilgiyi haber veriyorsa o bilgiyi başa al. Alıntı ve gerçek liste kendi yapısıyla kalır. | “Asıl mesele şu: Depo cuma günleri kapalı.” → “Depo cuma günleri kapalı.” |
| Yapı nakli | Kısa bir akışı kalın etiketlere bölmek okuru iki kez aynı bilgiden geçirir. Ayrı ayrı uygulanacak adımlar için liste kullan. | “**Kayıt:** Açıldı. **Form:** Yayımlandı.” → “Kayıt açıldı. Form yayımlandı.” |
| İkame tiki | Ağır sözcükleri eş anlamlılarıyla değiştirince eski kuruluş kalır. Amaç, eylem ve zorunluluğu yeniden sırala. | “Gecikmeyi azaltmak amacıyla önbellek mekanizmasını devreye almanız gerekmektedir.” → “Gecikmeyi azaltmak için önbelleği açmanız gerekiyor.” |

### Anlam ve kapsam

| Belirti | Neden takılır, ne yapılır? | Önce → sonra |
| --- | --- | --- |
| Aşırı düzeltme hasarı | Etkenlik veya kısalık uğruna fail, kaynak, koşul ya da anlatıcı sesi silinebilir. Önce bunları işaretle. | “Kayıtların kontrolü, ekip tarafından yalnız ilk hafta yapıldı.” → “Ekip kayıtları yalnız ilk hafta kontrol etti.” |
| Tahmin edilebilirlik | Aynı genel sözcük üst üste gelince fark silinir. Kaynak ayrıntı veriyorsa ayrıntıyı yerinde kullan. | “İki önemli hata vardı: yanlış tutar ve eksik imza.” → “İki önemli hata vardı. Tutar yanlıştı, imza eksikti.” |
| Yalancı aralık | “X’ten Y’ye” kuruluşu iki özelliği bir ölçekmiş gibi sunabilir. Kapsamı olduğu gibi yaz. | “Kağıt renginden zarf boyuna kadar uzanan iki seçenek var.” → “İki seçenek var: kâğıt rengi ve zarf boyu.” |

### Açıklama ve kapanış

| Belirti | Neden takılır, ne yapılır? | Önce → sonra |
| --- | --- | --- |
| Parantez takıntısı | Aynı terimin açılımı her geçtiğinde okumayı keser. Şablon veya okur gerektiriyorsa ilk kullanımda aç. | “Kâr payı (temettü) bu ay açıklandı. Kâr payı (temettü) gelecek ay ödenecek.” → “Kâr payı bu ay açıklandı, gelecek ay ödenecek.” |
| Aforizma kapanışı | Son cümle eldeki sonucu yeniden paketliyorsa metni olguyla bitir. Kaynakta özgün bir yargı varsa onu koru. | “O günden sonra hiç konuşmadılar. Onların son sözü, bir daha konuşmamaktı.” → “O günden sonra hiç konuşmadılar.” |
| Kurgu klişesi ve mantık sıçraması | Sıfatın yerine kaynakta bulunan hareketi koyabilirsin. Zaman sırasını gerekçe veya kahramanın niyeti diye yazma. | “Boğucu bir sessizlik hüküm sürdü. Kapı açıldı. Bunun neticesinde içeri girdi.” → “Boğucu bir sessizlik vardı. Kapı açıldıktan sonra içeri girdi.” |

Son çift, ardışıklığın amaçlandığı bir kurgu taslağı örneğidir. Okur kaynakta gerçek bir neden beyanı görüyorsa onu silmeden önce yazara sor. Yeni sahne, eşya ya da geçmiş ekleme işi verilirse ayrı bir sürüm aç ve **kurgu genişletmesi** olarak işaretle. Duygu ve ritim kararları için [05-anlatim-duygu-ve-ritim.md](05-anlatim-duygu-ve-ritim.md). Noktalama örnekleri için [TDK, Noktalama işaretleri](https://yazim.tdk.gov.tr/content/09-noktalama-isaretleri.html) ve [TDK, Güncel Türkçe Sözlük](https://sozluk.gov.tr/).

## 6. Aşırı zenginleştirme

**[Varsayılan]** Model “daha zengin yaz” talimatını her paragrafta belirgin bir bağlaç, her istekte fazla kibarlık, her cümlede ayrı bir eş anlamlı kullanmak diye okuyabilir. Böylece konuşanın sesi değişir, özne kaybolur, aynı terim birkaç farklı şeymiş gibi görünür. Önce bağın neden gerekli olduğuna, sonra kelimenin anlatıcıya uyup uymadığına bak. Bir tekrar yerindeyse onu bırak. Söz varlığı için [04-soz-varligi-ve-cesitlilik.md](04-soz-varligi-ve-cesitlilik.md).

| Bant | Nüans |
| --- | --- |
| Çekirdek | Her sicilde serbest. *Ama* gündelik karşıtlığı, *çünkü* doğrudan gerekçeyi taşır. Aynı ilişki yineleniyorsa aynı kelime yine işe yarayabilir. |
| Yazı dili | Yerinde ve ölçülü. *Fakat* yazılı resmî türlerde daha sık tercih edilebilir. Bağlacı yalnız işlevi çağırıyorsa getir. |
| İşaretli | Sicil, anlatıcı sesi ya da nüans istediğinde serbest. Ölçüt sayı değil, sesin tutarlılığıdır. |

Derlemde bir sözcüğün sık çıkması her türde aynı doğallıkta kullanıldığını göstermez. Tek sözcük sırası ile birden çok sözcükten oluşan bağlacın sayımı aynı birim değildir. Tür farkı derlemle desteklenir. Bant ayrımı nitel bir değerlendirmedir, kural değildir. [Karşıtlık bağlaçlarının türlere göre dağılımı](https://benjamins.com/catalog/slcs.164.09zey), [bağlaçlar ve derlem sayımları](https://dergipark.org.tr/tr/pub/ijlet/article/1428655)

- “Dosyayı tarafımıza iletme nezaketinde bulunur musunuz?” → “Dosyayı bize gönderir misiniz?” Nezaket rica biçiminde kalır.
- “Talebinizin akıbeti henüz vuzuha kavuşmadı.” → “Talebinizin sonucu henüz belli olmadı.” Belirsizlik korunur.
- “Başvuru çevrim içi açılıyor. Müracaat yarın kapanıyor.” → “Başvuru çevrim içi açılıyor, yarın kapanıyor.” Zamana dokunmadan aynı terimi koru.
- “Yol kapalıydı ama geri dönmedik. Yağmur bastırdı ama yürüdük.” → “Yol kapalıydı ama geri dönmedik. Yağmur bastırdı ama yürüdük.” İki gerçek karşıtlık ve kasıtlı ritim var.

## 7. Olgu kilidi

**[Kesin]** Redaksiyonda önce kaynak cümleyi küçük birimlere ayır. Kim, ne yaptı, kime veya neye yaptı, ne zaman, hangi koşulda? Ardından söyleyenin kim olduğunu, kesinlik düzeyini ve olaylar arasındaki bağı belirle. Yeni cümlede bu birimlerin her birini bulabilmelisin. Karşılaştırmayı iki yönde yap. Kaynaktaki her anlamlı öge hedefte yer alsın, hedefteki her iddia kaynağa dayansın.

| Korunacak öge | Düzeltmede denetlenecek fark |
| --- | --- |
| Kişi, fail ve muhatap | “Ekip inceledi” ifadesindeki eyleyen ile “ekibe göre” ifadesindeki görüş sahibi ayrı görev taşır. |
| Sayı, birim, tarih ve sıra | Ondalık gösterim düzeltilebilir. Değer, birim, saat ve olay sırası korunur. |
| Kapsam, olumsuzluk ve nicelik | *Kimi, bütün, yalnız, en az, en çok* gibi ögeler aynı bütünü işaret etmeli. |
| Atıf ve kanıt derecesi | *Uzmanlara göre*, *bildirildi*, *olabilir*, *yaklaşık* ve benzeri işaretlerin yükü korunur. |
| İlişki ve yön | Ardışıklık, birlikte görülme, olası etki ve kesin neden ayrı iddialardır. |
| Nitelik ve vurgu | *Kendi, daha hızlı, önemli, şu anda* gibi parçaların gönderimini veya karşılaştırmasını koru. |
| Talep, yetki ve koşul | Bir rica emir hâline gelmesin. İzin, yükümlülük, istisna ve hukuki talep değişmesin. |
| Aynen aktarılacak veri | Alıntıyı, kimliği, kodu, komutu, URL’yi ve sürüm numarasını özgün biçimde taşı. |

**Yeni metinde kısa sınama.** Verilen notlardan yazarken karşılaştıracak bir kaynak cümle her zaman bulunmaz. O zaman eklediğin her söz için sor: *Bunu bana kim söyledi?* Verilen bilgide yoksa ve ondan doğrudan çıkmıyorsa sil ya da yer tutucu bırak. Öneri, uyarı, yarar ve kullanım yeri de buna girer: Yanlış çıkmaz gibi dururlar ama işi bilen biri *ben öyle bir şey demedim* diyebilir. Olaylar arasındaki bağ, anlatıcının kendi bakışı ve okura hitap ise metnin sesidir, kilide takılmaz ve silinmez.

| Eklenen söz | Verilenden çıkıyor mu? | Karar |
| --- | --- | --- |
| Verilen: *Kursa iki kez gittim.* Eklenen: *Artık her hafta gidiyorum.* | Hayır, belki bir daha gitmedi | Sil |
| Verilen: *İlk turu 14 dakikada koştum.* Eklenen: *Antrenman 14 dakika sürdü.* | Hayır, sayı başka bir şeyi ölçüyor | Sayıyı ölçtüğü şeyle bırak |
| Verilen: *Usta gelmedi.* Eklenen: *Haber bile vermedi.* | Hayır, belki aradı | Sil |
| Verilen: *Saat üç kez durdu.* Eklenen: *İnsan üçüncüde gülüyor artık.* | Bilgi eklemiyor, anlatıcının bakışı | Kalsın |
| Verilen: *Kutu 12 kilo.* Eklenen: *Taşırken yanınıza birini alın.* | Hayır, bu öneriyi kimse vermedi | Sil |
| Verilen: *Kutu kapıya getirilmiyor.* Eklenen: *Şubeden almanız gerekiyor.* | Hayır, belki başka bir teslim noktası var | Sil |
| Verilen: *Montaj hizmeti yok.* Eklenen: *Montajı siz yapıyorsunuz.* | Evet, aynı bilginin alıcıya bakan yüzü | Kalsın |

- “Kimi kullanıcılar yaklaşık %20 artış bildirdi.” → “Bazı kullanıcılar yaklaşık %20 artış olduğunu bildirdi.” Oran, yaklaşık değer, kapsam ve bildiren taraf değişmedi.
- “Filtre değiştirildikten sonra ses azaldı.” → “Filtre değiştirildi. Ardından ses azaldı.” “Filtre sesi azalttı” dersen kaynakta bulunmayan neden bağını kurarsın.
- “Açık onay, kararda önemli bir rol oynuyor.” → “Açık onayın kararda önemli bir payı var.” Önem korunur. “Kararı açık onay belirliyor” etkiyi büyütür.
- “Kurulun görüşüne göre uygulama sürebilir.” → “Kurul, uygulamanın sürebileceği görüşünde.” Olasılık ve görüş sahibi kaldı.

Kaynağın iddiası şüpheliyse önce düzeltme ile doğrulama işini ayır. Yalnız metin temizliği istenmişse kaynağın iddiasını sessizce değiştirme. Denetim istendiyse sorunu ayrıca belirt. Bire bir alıntı içinde belirgin bir yanlış varsa alıntının dışındaki açıklamada göster. Yeni metinde bir bilgi eksikse `[somut veri: ...]` gibi bir yer tutucu kullan veya kanıtın izin verdiği kadarını söyle. Kurmaca bir örneği gerçek kişi, ölçüm ya da kullanıcı öyküsü olarak sunma.

## 8. Yanlış pozitifler

**[Varsayılan]** Bir ifade kara listeye yakalandığında ne iş yaptığını sor. Özellikle kısa metinlerde bağlam bazen önceki iki satırdadır. Alıntının sahibi, ürün sözlüğü ve biçim şablonu da bağlamın parçasıdır.

| Tarama ipucu | İfadenin iş gördüğü yer |
| --- | --- |
| `-mektedir`, edilgen, *tarafından* | Süren işin resmî bildirimi, sonucu öne çıkaran anlatım, sorumluyu açık tutan kayıt. |
| *söz konusu* | Önceki karara ya da belgeye açık gönderme. |
| *süreç*, *ölçeklenebilir*, *sağlamak* | Aşama dizisi, teknik kapasite, gerçek bir etki veya erişim koşulu. |
| *bir*, *kendi*, *ve* | Sayı veya belirsizlik, aidiyet veya vurgu, birlikte gerçekleşen iki eylem. |
| *değil*, doğrudan soru, üçlü dizi | Gerçek ayrım, cevap bekleyen soru, üç bağımsız öge. |
| Tekrar, devriklik, parantez | Bilinçli vurgu, anlatıcı sesi, gerekli teknik açıklama veya kaynak. |
| Yabancı terim, iki nokta, konuşma çizgisi | Yerleşik ürün terimi, veri alanı, alıntı, konuşma veya oyun metni. |

- “Belgeler ekip tarafından incelenmektedir.” → Aynı kalabilir. Resmî durum bildiriminde hem süren iş hem eyleyen açık.
- “Kendi dosyasını gönderdi.” → Aynı kalır. “Dosyayı gönderdi” aidiyeti eksiltir.
- “Bu bir zaman aşımı değil, yetki hatası.” → Aynı kalır. Kullanıcının uygulayacağı adım tanıya bağlı.
- “Sürüm 2.0” → Arayüz etiketinde korunabilir. Düz yazıda “2.0 sürümü” daha rahat okunabilir. Sürüm numarası veri biçimidir.

**[Kesin]** Noktalama işaretini işlevine göre değerlendir. TDK konuşma çizgisini satır başındaki konuşmalarda, oyunlarda da konuşanın adından sonra gösterir. Bu dosyadaki çizgi tercihi tipografiktir. Tırnak, başlık ve sayı yazımındaki ayrıntılar için [TDK, Noktalama işaretleri](https://yazim.tdk.gov.tr/content/09-noktalama-isaretleri.html) ve [07-tdk-yazim-ve-noktalama.md](07-tdk-yazim-ve-noktalama.md).

## 9. Redaksiyon teşhisi

**[Zanaat]** Yazarken sayaç tutma. Metin bitince önce kaynakla karşılaştır, sonra sicil ve ritmi oku. Bir araç varsa eşleşen satırı aç. Aynı ifade alıntı, kod, tablo veya gövde metninde farklı karar gerektirebilir. “İki eşleşme varsa yapay zekâ yazmıştır” gibi bir çıkarım yapma. Sözcük öngörülebilirliği araştırmaları bu kılavuz için bir kelime listesi veya geçme puanı vermez. [Sözcük öngörülebilirliğine dayalı GLTR çalışması](https://aclanthology.org/P19-3019/)

| Sonradan bakılacak ölçüt | Teşhis kararı |
| --- | --- |
| Cümle boyu ve aynı giriş | Arka arkaya aynı uzunlukta veya aynı biçimde başlayan cümleleri sesli oku. Bilinçli tekrarın görevini denetle. |
| Yüklem ve ulaç dizisi | Aynı ekin art arda gelişini incele. Kopan fail bağlantısını, zaman farkını veya okunmayan eylemi düzelt. |
| Geçiş ve işaretli sözcük | Aynı paragrafta hangi ilişki tekrar işaretleniyor? Gereksiz bağı çıkar. Anlatıcının sesi tutarlı mı, bitmiş metinde dinle. |
| Yazım, işaret ve veri biçimi | Eşleşen sözcüğün görevini kontrol et. TDK’ye ve gerekiyorsa şablona bak. Aynen aktarılacak bölgeyi koru. |
| Okunabilirlik ve cümle boyu değişkenliği | Sayı varsa metnin hangi kısmından hesaplandığını belirt. Sonucu açıklayıcı bir ölçü olarak kullan. |

`denetle.py` varsa çıktısını ön tarama say. Benzer araçlar sonuç verirken eşleşme ile hükmü ayırmalı. Sayımda başlık, tablo, liste ve gövde için aynı kapsamı kullan. Tek sözcüklü cümleyi cümle say, kısaltmanın veya sayının noktasında erken bölme. Kip yoğunluğu cümle oranı olarak veriliyorsa aynı kipin bir cümlede iki kez geçmesi payı iki artırmaz. Geçmiş, gelecek ve sürme biçimlerini ayrı göster. Yazım taramasında Türkçe `I/İ` ayrımını ve iki kesme biçimini tanı, bulgunun özgün konumunu koru. Belirsiz eşleşmeler otomatik ikameye dönüşmesin.

- “Açtım. Bekledim. Kapattım.” → Üç cümle. Ritim anlatıdaki olayları ayrı ayrı duyuruyorsa koru.
- “Hiç birinci olmadım.” → “Hiçbir” diye birleştirme. *Hiç* yüklemin anlamına, *birinci* sıraya bağlı.
- “Oran 7:15, başlangıç saati 14.30.” → İki gösterimi kendi işlevine göre oku. Bir oran eşleşmesini saat hatası sayma.
- “TDK’ya yazdım.” → “TDK’ye yazdım.” Kısaltmanın son harfinin okunuşuna bak. [TDK, Kısaltmalar](https://yazim.tdk.gov.tr/content/11-kisaltmalar.html)

Denetim modunda alıntıyı ve gerekçeyi göster. **K** kesin hatayı, **Y** olası yazım hatasını, **Ç** çeviri ya da kalıp belirtisini, **Ü** üslup ve ritim önerisini gösterir. Olgu, alıntı, sayı ve hukuki anlamı etkileyen bulgular önce gelir. Salt üslup tercihi hata puanı almasın. Aynı kısa örnekleri farklı modellerde sınarken olgu sadakatini, doğallığı ve göreve uyumu insan okumasıyla değerlendir. Seslendirme örneğini ayrıca dinle.

## 10. On saniyelik son kontrol

**[Varsayılan]** Teslimden hemen önce riskli noktaları tara. Bir sorun yakalarsan ilgili cümleyi kaynağıyla yeniden oku.

1. **Önce olgu.** Kim, ne zaman, ne ölçüde, kime göre? Talep, koşul ve neden bağı aynı mı?
2. **Sonra ses.** Açılış işe yarıyor mu? Yakın cümlelerde aynı ek, aynı geçiş veya gereksiz süs duyuluyor mu?
3. **Sonra imla.** `de/da`, `ki`, soru eki, kesme, sayı ve saat doğru mu? Veri ve alıntı bölgesi korundu mu?
4. **Son olarak teslim.** Hitap, uzunluk ve biçim isteğe uyuyor mu? Son cümle yeni bir iş yapıyor mu?

- “Ölçüm yaklaşık on dakika sürdü.” → “Ölçüm yaklaşık on dakika sürdü.” Son okumada *yaklaşık* kalır.
- “Sonuç olarak form kapandı.” → “Form kapandı.” Bu bağımsız bildirimde giriş kalıbına ihtiyaç yok.
- “Formuda gönderdinmi?” → “Formu da gönderdin mi?” [TDK, Bazı kelime ve eklerin yazılışı](https://yazim.tdk.gov.tr/content/03-bazi-kelime-ve-eklerin-yazilisi.html)
