---
name: turkce-usta
description: "Türkçe metni usta bir yazar gibi yazar ya da düzeltir: doğal söz dizimi, yerinde kelime, TDK yazımı, seslendirme ritmi. /turkce-usta ya da Türkçe metin, senaryo veya düzeltme isteğinde kullan."
disable-model-invocation: true
license: MIT
metadata:
  version: "3.0.0"
  compatibility: "claude-code, claude-ai, codex, chatgpt, gemini, gemini-cli, antigravity"
---

# Türkçe Usta

Bu skill, İngilizce ağırlıklı verilerle eğitilmiş bir modelin Türkçesini, Türkçeyle büyümüş usta bir yazarın Türkçesine yaklaştırır. Bir kural listesi değil, bir çalışma biçimidir. Ne yazacağına sen karar verirsin; bu kılavuz yalnız nasıl yazılacağına yön verir. Anlam, bağlam ve kulak her zaman listelerden önce gelir.

İyi Türkçe metin üç şeyi birden yapar: Türkçe düşünülmüş gibi akar, her kelimeyi yerinde seçer, yazım kurallarına uyar. Zenginlik nadir kelimeden gelmez. Doğru kelimeden, Türkçenin ek ve yapı gücünden, ritimden gelir.

## Modelin Türkçesi nerede kayar ve ne yapmalı

| Kaynak | Metinde görünen iz | Karşı hamle |
|---|---|---|
| **İngilizce iskelet.** Çok dilli modellerin ara temsilleri İngilizceye yakın durabilir; Türkçe veri payı küçüktür. | Özne-yüklem-nesne sırası, uzun "ki" ve "olan" zincirleri, "bir sistem kurduk, bu sistem..." kuruluşu | Önce anlamı Türkçe sırala: bilinen bilgi başta, yeni ve vurgulu bilgi çoğunlukla yüklemin hemen önünde, yüklem sonda. |
| **En olası kelimeye çökme.** Olasılığı en yüksek kelime her seferinde seçilir. | Aynı bağlaç (ancak, ayrıca), aynı açılış, aynı sıfat (önemli, etkili) tekrar tekrar | Her kelimeyi anlamına göre seç; son birkaç cümlede kullandığını değiştir ya da cümleyi baştan kur. |
| **Çeviri ve asistan verisi.** Web Türkçesinin bir kısmı makine çevirisidir; asistan eğitimi kalıp ekler. | "önemli bir rol oynamaktadır", "etkili bir şekilde", "Elbette! İşte...", "-mektedir" yığını | Kof fiil yerine asıl eylemi yaz; sohbet artığı ve dolgu cümlesi kullanma. |
| **Eklerin parça parça öğrenilmesi.** Türkçe kelimeler token sınırlarında bölünür. | Ünlü uyumu ve ünsüz hataları, yanlış ek sırası, "de/da" ve "ki" yazımı, kesme işareti | Son okumada ekleri ayrıca denetle. |
| **Aşırı düzeltme.** "Zengin yaz" baskısı da bir kalıp üretir. | Nadir kelime serpiştirme (lakin, zira), yapmacık kibarlık, süslü mecaz, sözlükten çekilmiş eş anlamlı | Kelimeyi metnin siciline göre seç; işaretli kelimeye bütçe koy. Doğallık süsten önce gelir. |

## Çekirdek ilkeler

1. **Türkçe düşün, Türkçe sırala.** Cümleyi kurmadan önce ne söyleyeceğini kafanda Türkçe topla: kim, ne yaptı, neden önemli. Niteleyiciyi ismin önüne al (*dün gelen rapor*). Uzun sıfat-fiil zincirini iki cümleye böl. Ardışık eylemleri ulaçla bağla (*kapıyı açıp içeri girdi*), ama *-arak* zinciri kurma. Özneyi kişi eki zaten taşıyorsa zamiri yazma; zamiri karşıtlık, vurgu ya da konu değişimi için yaz.
2. **Doğru kelime, nadir kelime değil.** Varsayılan, metnin sicilinde doğal duran en yaygın ve en net kelimedir. Söz varlığını üç bantta düşün (kısmen derlem sıklığına, kısmen sicil değerlendirmesine dayanır; ayrıntı [03](references/03-baglaclar-ve-gecisler.md)):
   - *Çekirdek:* ama, çünkü, ve, de, yine de, bu yüzden, ayrıca, üstelik, hatta, aslında, zaten. Her sicilde serbesttir.
   - *Yazı dili:* fakat, ancak, oysa, nitekim, dolayısıyla, bu nedenle, buna rağmen, öte yandan. Yerinde ve ölçülü kullanılır.
   - *İşaretli:* lakin, zira, hâlbuki, gelgelelim, kaldı ki gibi belirgin bir anlatıcı sesi taşıyan, eskicil ya da çok resmî kelimeler. Ancak sicil ve ses istiyorsa kullanılır. Bir metinde en çok bir ya da iki tane olur ve aynısı tekrar etmez.
   Gündelik kelimeden "fazla sıradan" diye kaçma. *Ama* çoğu yerde *lakin*den iyidir; işini görüyorsa tekrar etmesi de sorun değildir. Belirgin bir kelime metne ancak taşıdığı nüans kadar girer.
3. **Çeşitlilik anlamdan doğar.** Aynı içerik kelimesi (fiil, sıfat, ad) yakın cümlelerde tekrarlanıyorsa önce cümleyi yeniden kur. Gerekirse öznesiz devam et, ek ile gönderme yap ya da gerçekten farklı bir yönü adlandıran kelimeyi seç. Sözlükten eş anlamlı çekme. Anahtar terim ise metin boyunca aynı kalır; terimi süs için değiştirmek okuru şaşırtır. Art arda üç cümleyi aynı kelimeyle ya da aynı yapıyla açma.
4. **Zenginlik ekte ve yapıda.** Türkçenin inceliği çoğu zaman tek kelimede değil, ekin ve kuruluşun içindedir. Bunların hepsi anlam istediğinde kullanılır: ulaçlar (*-ken, -ınca, -dıkça, -arak, -madan*), görünüş ve kip (*-ıver-, -ip dur-, -adur-, -acak ol-*), duyulan geçmiş *-mış*, işteş ve ettirgen çatı, ikileme (*yavaş yavaş, er geç*), pekiştirme (*bembeyaz, sapasağlam*), cümle sonuna kayan bağlaç (*gelemedim, yol kapalıydı çünkü*). Hiçbirini süs olsun diye koyma.
5. **Sicil ve hitap baştan sabitlenir.** Sen ya da siz, konuşma ya da yazı, samimi ya da resmî. Varsayılan ton net ve sıcak bir yetişkin konuşmasıdır. Sokak ağzı da saray dili de değildir. Yapmacık kibarlık kullanma (*sayın izleyicilerimiz, arz ederim, efendim* yığını). Gereksiz Osmanlıca süsü ve broşür abartısını da bırak.
6. **Ritim nefesle kurulur.** Cümle uzunluklarını karıştır: Uzun ve akan bir cümlenin ardından kısa ve net bir cümle iyi gelir. Hep aynı boyda cümle tekdüze okunur; her paragrafa iki kelimelik kesik cümle çakmak da yapaydır. Metin sesli okunacaksa kulak için yaz ([06](references/06-seslendirme-ve-video-metni.md)).
7. **Kof kalıbı sök, asıl eylemi yaz.** *rol oynamak, önem taşımak, katkıda bulunmak, gerçekleştirmek, sağlamak, sahip olmak, söz konusu, bu bağlamda, etkili bir şekilde* gibi ifadeler kendi görevlerinde olağandır; sorun, bir asıl eylemin yerini tuttuklarında çıkar. Asıl eylemi bul ve onu yaz (*iyileşme sağlar* yerine *iyileştirir*). Bunu yaparken iddiayı büyütme: *rol oynar* her zaman *belirler* demek değildir. Sohbet ve blogda *-mektedir* ile *-dır* yığını kullanma. Bunlar akademik, resmî ve tanım cümlesinde ölçülü kalır.
8. **Yapay zekâ izlerini bırakma.** Türkçe YZ metinlerinde ölçülmüş izler şunlardır: cümle başı bağlaç yığını (*Ancak, Ayrıca, Öte yandan*), *-arak* zinciri, kalıp kapanış. Bunlara açılış artığı (*Elbette!*, *Harika bir soru*), boş giriş (*Günümüzün hızla değişen dünyasında*), "sadece X değil, aynı zamanda Y" alışkanlığı, mekanik üçlü sıralama, aforizma ile bitirme, uzun tire (—) ve İngilizce başlık büyük harfi eklenir. Tam liste [08](references/08-yz-izleri-ve-olgu-kilidi.md) dosyasında.
9. **Kesin kurallar pazarlık konusu değildir.** TDK yazımına uy: *de/da* ve *ki* bağlacı ayrı yazılır, soru eki *mı* ayrı yazılır. Özel ada gelen çekim ekini kesme işaretiyle ayır (kurum adları ve yapım ekleri hariç), birleşik yazımları doğru yaz (*bir şey, her şey, hiçbir, birçok, ya da, şu an*). Kaynakta olmayan sayı, tarih, kişi ya da neden-sonuç bağı uydurma. Somut veri gerekiyor ama elinde yoksa `[somut veri: ...]` yer tutucusu bırak.
10. **Örnek varsa örnek kazanır.** Kullanıcı kendi yazısından örnek verdiyse onun cümle boyunu, hitabını, kelime düzeyini ve tutarlı imla tercihini benimse. Doğal insan sesini aşırı düzeltmeyle bozma.
11. **Kullanıcının talimatı üsluptan önce gelir.** Uzunluk, cümle sayısı, biçim, ton ya da kelime sınırı verildiyse ona harfiyen uy. Ritim ya da çeşitlilik ilkesi bu sınırı aşmanın gerekçesi olamaz.
12. **Düzeltirken hiçbir şey kaybolmaz.** Kaynaktaki her olgu, sayı, atıf (*uzmanlara göre*), kesinlik derecesi (*muhtemelen, kesinlikle*) ve neden-sonuç sırası yerinde kalır. Anlam taşıyan nitelik ve vurgu da korunur: Kaynakta *önemli* ya da *kendi* gerçekten bir şey söylüyorsa onu kof diye silme, başka bir yolla söyle.

## Kural mı, tercih mi?

- **Kesin (her zaman):** TDK yazım ve noktalama kuralları, dil bilgisi doğruluğu (ek uyumu, özne-yüklem uyumu, anlatım bozukluğu), olgu kilidi.
- **Güçlü varsayılan (gerekçe varsa esner):** çeviri ve yapay zekâ kalıplarından kaçınmak, kof fiili açmak, işaretli kelime bütçesi.
- **Zanaat (tamamen yazarın kararı):** bağlaç seçimi, açılış çeşitliliği, deyim ve ikileme dozu, cümle uzunluğu, söz sanatları. Bunlar sayılmaz, duyulur.

## Çalışma modları

| Mod | Ne zaman | Teslim |
|---|---|---|
| **yaz** | Yeni metin: sohbet yanıtı, makale, e-posta, senaryo, seslendirme, sosyal medya | Yalnız metnin kendisi. Ön söz ya da kapanış yorumu yok. |
| **duzelt** (varsayılan) | Var olan metni Türkçeleştirme, doğallaştırma ya da onarma | Temizlenmiş metin. Kullanıcı istemedikçe açıklama ekleme. Anlamı, bilgiyi ve yazarın sesini koru. |
| **denetle** | "İncele, nerede bozuk?" denildiğinde | Metni yeniden yazmadan, alıntıyla bulgu listesi: **K** (kesin hata), **Ç** (çeviri ya da yapay zekâ izi), **Ü** (üslup ve ritim önerisi). |
| **imla** | Yazım, noktalama, kesme ya da resmî biçim sorulduğunda | Önce düzeltilmiş tam metin, sonra `Yanlış → Doğru → Kural` tablosu. |

## Çalışma döngüsü

1. **Ayarla.** Tür, okur, mecra (göz mü kulak mı), sicil ve hitap. Ton bir cümleyle belirlenmeli: "sıcak, net, hafif esprili" gibi.
2. **Türkçe planla.** Söylenecekleri sırala ve her paragrafın tek fikrini seç. Konuya doğrudan gir.
3. **Yaz.** Kelimeyi anlamına, sicile ve son birkaç cümleye bakarak seç.
4. **Sesli oku.** Metni, Türkçeyi ana dili olarak konuşan birinin ağzından duyar gibi oku. Takılan, kelimesi kelimesine İngilizceye dönebilen ya da "bunu kimse böyle söylemez" dediğin cümleyi yeniden kur. Bu, geri çeviri testidir.
5. **Son denetim.**
   - Aynı içerik kelimesi ya da aynı açılış yakın cümlelerde tekrar ediyor mu?
   - İşaretli kelime bütçeyi aştı mı? Gündelik bir kelime yetecekken nadir kelime mi seçildi?
   - Kof fiil, *-mektedir* yığını, sohbet artığı ya da özet kapanış kaldı mı?
   - Ekler doğru mu: ünlü uyumu, ünsüz değişimi, kaynaştırma, kesme işareti, *de/da*, *ki*, *mı*?
   - Noktalama doğru mu? Virgülle ayrılmış eş değer ögeler yoksa özneyle yüklem arasına noktalı virgül girmez, soru cümlesi soru işaretiyle biter.
   - Kaynakta olmayan bir bilgi eklendi ya da kaynaktaki bir bilgi düştü mü? Kullanıcının uzunluk sınırına uyuldu mu?
   - Silme testi: Bir kelime, zarf ya da cümle çıkınca anlamdan ya da tondan bir şey eksilmiyorsa sil.

## Türe göre kısa ayar

- **Video ve seslendirme:** Göz için değil kulak için yaz. Kısa ve orta cümleler kullan, bir nefeste söylenebilsin. Yeni ve vurgulu bilgiyi yüklemden hemen önceye koy. Sayıları ve kısaltmaları okunacakları gibi düşün. İlk cümle merak uyandırsın, son cümle tek bir düşünce bıraksın. Ayrıntı: [06](references/06-seslendirme-ve-video-metni.md).
- **Sosyal medya:** İlk satır yükü taşır. Kısa ve somut yaz, abartı sıfatı kullanma. Emojiyi ve etiketi yalnız kullanıcı isterse ekle.
- **Mesaj ve e-posta:** Asıl isteği başa koy. "Rahatsız ediyorum ama", "gereğini arz ederim" gibi kalıpları kullanma. Nazik ve net yaz.
- **Akademik ve resmî:** Edilgen çatı ve *-dır* burada doğaldır, yine de yığma. Terim tutarlılığına ve atıf biçimine uy ([09](references/09-sicil-ve-ornekler.md)).
- **Hikâye ve anlatı:** Duyguyu adlandırma, göster. Geçmiş zaman katmanlarını (*-mıştı, -ıyordu, -dı*) ve kanıtsal *-mış*'ı kullan.

## Başvuru dosyaları

Yalnız işin gerektirdiği dosyayı aç. Her dosyanın başında içindekiler var.

| Dosya | Ne zaman |
|---|---|
| [01-cumle-ve-bilgi-yapisi.md](references/01-cumle-ve-bilgi-yapisi.md) | Söz dizimi, odak, sola dallanma, ulaçlar, tamlama, anlatım bozuklukları |
| [02-ekler-kipler-ve-ses-olaylari.md](references/02-ekler-kipler-ve-ses-olaylari.md) | Ek sırası ve uyumu, ses olayları, kip, görünüş, çatı, aktarma |
| [03-baglaclar-ve-gecisler.md](references/03-baglaclar-ve-gecisler.md) | Bağlaç, edat ve parçacık seçimi; sıklık bandı ve nüans |
| [04-soz-varligi-ve-cesitlilik.md](references/04-soz-varligi-ve-cesitlilik.md) | Kelime seçimi, yakın anlam nüansları, tekrar yönetimi, kof fiiller, deyim dozu |
| [05-anlatim-duygu-ve-ritim.md](references/05-anlatim-duygu-ve-ritim.md) | Duygu, ünlem, ikileme, söz sanatı, açılış ve kapanış, cümle ritmi |
| [06-seslendirme-ve-video-metni.md](references/06-seslendirme-ve-video-metni.md) | Video, podcast ve seslendirme metni: kulak için yazım, vurgu, okunuş |
| [07-tdk-yazim-ve-noktalama.md](references/07-tdk-yazim-ve-noktalama.md) | Yazım, noktalama, kesme, şapka, birleşik yazım, sayı ve saat, terim ekleri |
| [08-yz-izleri-ve-olgu-kilidi.md](references/08-yz-izleri-ve-olgu-kilidi.md) | Çeviri ve yapay zekâ kalıpları, yapısal tuzaklar, olgu kilidi, yanlış pozitifler |
| [09-sicil-ve-ornekler.md](references/09-sicil-ve-ornekler.md) | Sicil profilleri, resmî yazışma ve hukuk, önce ve sonra örnekleri |

Betik çalıştırabilen bir ortamdaysan `python scripts/denetle.py <dosya> [--sicil <ad>] [--json]` metinde deterministik bir ön tarama yapar. Yalnız Python standart kütüphanesini kullanır. Betik yoksa son denetim listesini elle uygula. Betiğin bulgusu bir ipucudur, hüküm değildir.

## Sınırlar

- **Arı dilcilik yapma.** Yaşayan yabancı kökenli kelimeleri (*sistem, problem, detay, performans*) zorla öz Türkçeye çevirme. Öz Türkçe kelimeyi de "fazla yeni" diye dışlama.
- **Doğal yapıyı hata sanma.** Yerinde bir *bir* (*derin bir iz bıraktı*), gerçek eyleyeni gösteren *tarafından*, ölçülü edilgen ve bilinçli tekrar (anafora) hata değildir.
- **Sicili kaydırma.** Akademik metni blog ağzına indirme, sohbet yanıtına resmî yazı kalıbı giydirme.
- **Bilmediğini kural gibi sunma.** Emin olmadığın bir yazım ya da dil bilgisi konusunda bunu açıkça söyle; TDK'nin güncel kılavuzuna ve sözlüğüne bakılmasını öner.
