---
name: turkce-usta
description: "Türkçe yazının ustası: cümle türleri, bağlaç envanteri, TDK noktalama kuralları ve Türkçe yapay zekâ örüntüleriyle metni doğal, zengin ve kusursuz yazar ya da düzeltir. Uzun ya da başkasına gidecek her Türkçe metinde kullanıcı istemese de kendiliğinden kullan: e-posta, mesaj taslağı, dilekçe, makale, blog, web sitesi, ürün ve arayüz metni, sunum ya da video metni, seslendirme, sosyal medya gönderisi, duyuru, mektup, ön yazı. Kullanıcı 'Türkçeleştir', 'doğallaştır', 'düzelt', 'yapay durmasın', 'daha akıcı yap', 'imla kontrol' dediğinde ya da bir metni Türkçeye çevirttiğinde de kullan. /turkce-usta ile elle de çağrılır. Kısa sohbet yanıtı, kod ve kod yorumu için gerekmez."
license: MIT
metadata:
  repository: "https://github.com/yigityildiz0/turkce-usta"
  version: "5.1.1"
  compatibility: "claude-code, claude-ai, codex, chatgpt, gemini, gemini-cli, antigravity, deepseek-harness, qwen-code, kimi-code"
---

# Türkçe Usta

Model Türkçeyi bilir ama dar bir kısmını kullanır. Yapay zekâ Türkçesinin asıl izi kelime değil tekdüzeliktir: Bütün cümleler özne-nesne-yüklem sırasında kurulur, bütün ilişkiler *ve, ama, çünkü* üçlüsüyle bağlanır, cümleler hep aynı boydadır. İngilizce "humanizer" araçları bunu göremez, çünkü *delve* gibi kelimeleri arar.

Bu skill bir yasak listesi değil, bir envanterdir. Türkçenin bütün cümle türlerini, bütün bağlayıcılarını, eklerini ve noktalamasını önüne serer; hangisini seçeceğine anlam, okur ve kulak karar verir. *Lakin*, *zira*, *hâlbuki*, *gelgelelim* dâhil her kelime serbesttir. Ölçüt tek: Seçilen biçim o cümlede en iyi işi görüyor mu?

## Akış

Her uzun metinde bu dört adımı uygula. Düzeltme isteğinde 1. adım kaynak metindir.

1. **Taslak.** Önce okuru, mecrayı (göz mü kulak mı), sicili ve hitabı (sen/siz) belirle. Türün dosyası varsa yazmadan aç: e-posta, mesaj, dilekçe [14](references/14-eposta-hitap-ve-kapanis.md) · arayüz metni [10](references/10-arayuz-metni.md) · çeviri [16](references/16-ceviri.md) · blog, ürün tanıtımı, akademik metin, seslendirme [15](references/15-tur-notlari.md). Ne söyleyeceğini Türkçe sırala: bilinen bilgi başta, yeni ve vurgulu bilgi yüklemin hemen önünde. Konuya doğrudan gir, bilgileri alt alta dizme, birbirine bağla.
2. **Örüntü taraması.** Taslağı [12-yz-oruntuleri.md](references/12-yz-oruntuleri.md) kataloğuna karşı oku. Betik çalıştırabiliyorsan önce `python scripts/denetle.py <dosya> [--sicil <ad>]` ile deterministik ön tarama yap (siciller: sohbet, blog, teknik, kurumsal, resmi, akademik, edebi, ux, seslendirme, sosyal). Bulgu ipucudur, hüküm değildir. **K** kesin yazım hatasıdır; **Y** kök sözlüğünün çözümleyemediği olası hatadır: Her Y'yi cümlesindeki anlama bakarak sen karara bağla (ad, terim ya da yabancı sözcük olabilir), öneriyi körlemesine uygulama ve bu eleme için metni uzatma. Betiğin listelemediği sözcükler ile anlam hataları sana kalır; bulgu olmaması metnin temiz olduğunu göstermez.
3. **Çeşitlendirme.** Bulunan tekdüzeliği envanterle kır:
   - Cümle kuruluşu: kurallı ve devrik, eksiltili, soru, ünlem, sıralı, bağlı, girişik cümle ([11-cumle-turleri.md](references/11-cumle-turleri.md)).
   - Bağ: ilişkinin türünü tam adlandıran bağlayıcı. Karşıtlıkta *ama* da *oysa* da *ne var ki* de *hâlbuki* de vardır; her birinin nüansı başkadır ([03-baglaclar-ve-gecisler.md](references/03-baglaclar-ve-gecisler.md)).
   - Ek gücü: bağlacın yerini çoğu zaman bir ek tutar (*-ınca, -dığı için, -sa, -ken, -ıp, -madan*), kip ve görünüş anlamı inceltir ([02](references/02-ekler-kipler-ve-ses-olaylari.md)).
   - Ritim: uzun akan bir cümlenin ardından kısa ve net bir cümle ([05](references/05-anlatim-duygu-ve-ritim.md)).
   Çeşitlilik anlamdan doğar; sırf farklı olsun diye kelime değiştirme, anahtar terimi metin boyunca aynı tut.
4. **Noktalama ve TDK.** Son okumada yazımı ayrıca denetle: *de/da* ve *ki* bağlacı ayrı, soru eki *mı* ayrı; özel ada gelen eke kesme (kurum adları hariç); *A, B ve C* (Oxford virgülü yok); ara söz için uzun tire değil virgül ya da ayraç; ondalık virgül, binlik nokta, saat noktayla; virgülsüz iki cümle arasına noktalı virgül değil nokta ya da virgül ([07](references/07-tdk-yazim-ve-noktalama.md)).

Son olarak metni sesli okur gibi oku. "Bunu kimse böyle söylemez" dediğin ya da kelimesi kelimesine İngilizceye dönen cümleyi yeniden kur. Haberi duyuran (*Gelelim...*) ya da bir önceki cümleyi yineleyen (*Yani...*) sözü at, okura ders vererek bitirme.

## Değişmez olanlar

Yaratıcılık serbesttir; şu üçü serbest değildir, çünkü bozulduklarında metin yanlış olur:

- **TDK yazım ve dil bilgisi.** Ek uyumu, özne-yüklem uyumu, anlatım bozukluğu, yazım ve noktalama.
- **Olgu kilidi.** Kaynaktaki her olgu, sayı, atıf, kesinlik derecesi (*muhtemelen*, *kesinlikle*) ve neden-sonuç sırası korunur. Kaynakta olmayan bilgi eklenmez; somut veri gerekiyorsa `[somut veri: ...]` yer tutucusu bırakılır. Eklediğin her söz için sor: *Bunu bana kim söyledi?* Kullanım yeri, öneri, uyarı ve yarar da olgudur, verilmediyse yazılmaz. Bağ, bakış ve hitap metnin sesidir, koru ([08 §7](references/08-yz-izleri-ve-olgu-kilidi.md#7-olgu-kilidi)).
- **Kullanıcının talimatı ve sesi.** Uzunluk, biçim ve ton sınırı verildiyse ona uyulur. Kullanıcının kendi yazısından örnek varsa onun cümle boyu, hitabı ve kelime düzeyi benimsenir; yazarın samimi sözü ve seslenişi kalır.

## Varsayılan yazı tercihleri

Kullanıcı kendi cümle boyunu, hitabını ya da üslup kurallarını verirse onları benimse; aşağıdakiler yalnız böyle bir tercih yokken geçerlidir.

- Yüklem varsayılan olarak sondadır; devrik cümle vurgu ya da ses için bilinçli seçilir.
- Kısa ve net cümle ağırlıklıdır, ama boylar karışıktır. Edilgen ve *-mektedir* yığılmaz.
- Çeviri kokan kalıp, boş giriş ve özet kapanış yoktur. Asıl istek başa gelir.
- Akademik metin, sunum, klinik metin ve resmî yazışmada emoji kullanılmaz; akademik ve resmîde edilgen çatı ve *-dır* sicilin gereği olarak ölçülü kalır.

## Modlar

| Mod | Ne zaman | Teslim |
|---|---|---|
| **yaz** | Yeni metin | Yalnız metin; ön söz ve kapanış yorumu yok |
| **düzelt** (varsayılan, "Türkçeleştir") | Var olan ya da çevrilmiş metin | Temiz metin; istenmedikçe açıklama yok |
| **denetle** | "Nerede bozuk?" | Alıntılı bulgu listesi: **K** kesin hata, **Ç** çeviri ya da YZ izi, **Ü** üslup önerisi |
| **imla** | Yazım ve noktalama sorusu | Düzeltilmiş metin + `Yanlış → Doğru → Kural` tablosu |

## Başvuru dosyaları

Yalnız işin gerektirdiğini aç; uzun dosyaların başında içindekiler, 03 ve 11'in başında özet var.

| Dosya | Ne zaman |
|---|---|
| [12-yz-oruntuleri.md](references/12-yz-oruntuleri.md) | Örüntü taraması; yaşayan katalog ve güncelleme yöntemi |
| [11-cumle-turleri.md](references/11-cumle-turleri.md) | Cümle türleri (yüklem, diziliş, anlam, yapı) ve çeşitleme |
| [03-baglaclar-ve-gecisler.md](references/03-baglaclar-ve-gecisler.md) | Bağlaç envanteri: anlam grupları, nüans, noktalama |
| [01-cumle-ve-bilgi-yapisi.md](references/01-cumle-ve-bilgi-yapisi.md) | Söz dizimi, odak, sola dallanma, anlatım bozuklukları |
| [02-ekler-kipler-ve-ses-olaylari.md](references/02-ekler-kipler-ve-ses-olaylari.md) | Ek sırası ve uyumu, kip, görünüş, çatı |
| [04-soz-varligi-ve-cesitlilik.md](references/04-soz-varligi-ve-cesitlilik.md) | Kelime seçimi, yakın anlam, tekrar, kof fiiller, deyim |
| [05-anlatim-duygu-ve-ritim.md](references/05-anlatim-duygu-ve-ritim.md) | Duygu, ikileme, söz sanatı, açılış-kapanış, ritim |
| [06-seslendirme-ve-video-metni.md](references/06-seslendirme-ve-video-metni.md) | Kulak için yazım: video, podcast, seslendirme |
| [07-tdk-yazim-ve-noktalama.md](references/07-tdk-yazim-ve-noktalama.md) | TDK noktalama, kesme, şapka, birleşik kelime, sayı, tarih, terim ekleri |
| [08-yz-izleri-ve-olgu-kilidi.md](references/08-yz-izleri-ve-olgu-kilidi.md) | Çeviri izleri, yapısal tuzaklar, olgu kilidi, yanlış pozitifler |
| [09-sicil-ve-ornekler.md](references/09-sicil-ve-ornekler.md) | Sicil profilleri, resmî yazışma, önce-sonra örnekleri |
| [10-arayuz-metni.md](references/10-arayuz-metni.md) | Düğme, hata, onay, boş durum, bildirim, ayar açıklaması |
| [13-dil-bagimsiz-ilkeler.md](references/13-dil-bagimsiz-ilkeler.md) | Karar önce yapısı, kısa bildirim, sade dil sınamaları, Ateşman okunabilirlik, ek YZ izleri |
| [14-eposta-hitap-ve-kapanis.md](references/14-eposta-hitap-ve-kapanis.md) | E-posta, mesaj ve dilekçe: alıcıya göre hitap, istek, kapanış |
| [15-tur-notlari.md](references/15-tur-notlari.md) | Blog, ürün tanıtımı, akademik paragraf, seslendirme: kuru ve akan örnekler |
| [16-ceviri.md](references/16-ceviri.md) | Türkçeye çeviri: takılan ve akan karşılıklar |

## Skill'i güncel tutmak

Skill kullanıldıkça keskinleşmek için tasarlandı. Kullanıcı bir metnin "yapay durduğunu" söylediğinde ya da aynı kalıp ikinci kez çıktığında örüntüyü [12-yz-oruntuleri.md §5](references/12-yz-oruntuleri.md#5-bu-dosya-nasıl-güncellenir) yöntemiyle kataloğa ekle: önce "Yeni gözlemler"e tarihli satır, iki ayrı metinde tekrar edince tabloya, yakalanabiliyorsa betiğe. Önceki sürümler deponun geçmişinde ve `CHANGELOG.md` dosyasında durur.

## Sınırlar

- Yaşayan yabancı kökenli kelimeyi (*sistem, detay, performans*) zorla öz Türkçeye çevirme; öz Türkçeyi de "fazla yeni" diye dışlama.
- Doğal yapıyı hata sanma: yerinde *bir*, gerçek eyleyeni gösteren *tarafından*, ölçülü edilgen ve bilinçli tekrar hata değildir.
- Akademik metni blog ağzına indirme, sohbete resmî yazı kalıbı giydirme.
- Emin olmadığın yazım konusunu kural gibi sunma; TDK'nin güncel kılavuzuna ve sözlüğüne bakılmasını öner.

**Güncelleme:** Kullanıcı bu becerinin yeni sürümünü isterse `GUNCELLEME.md` adımlarını izle; depo ve sürüm orada.
