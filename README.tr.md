<p align="center">
  <img src="docs/kapak.png" alt="Türkçe Usta kapağı: ç, ğ, ı, ö, ş ve ü harfleri" width="100%">
</p>

<p align="center"><a href="README.md">English</a> · <b>Türkçe</b></p>

<h1 align="center">Türkçe Usta</h1>

<p align="center"><b>Dil modellerine doğal ve TDK'ye uygun Türkçe yazdıran, metni düzelttiren bir agent skill.</b><br>
Claude Code, claude.ai, Codex, ChatGPT, Gemini CLI, Gemini ve Antigravity ile çalışır.</p>

<p align="center">
  <a href="https://github.com/yigityildiz0/turkce-usta/releases/latest"><img src="https://img.shields.io/github/v/release/yigityildiz0/turkce-usta?label=s%C3%BCr%C3%BCm&color=9A3B26" alt="Son sürüm"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/yigityildiz0/turkce-usta?label=lisans&color=555" alt="Lisans: MIT"></a>
  <img src="https://img.shields.io/badge/%C3%A7al%C4%B1%C5%9Ft%C4%B1%C4%9F%C4%B1%20yer-Claude%20%7C%20Codex%20%7C%20Gemini%20%7C%20Antigravity-3B5B7A" alt="Çalıştığı yer: Claude, Codex, Gemini ve Antigravity">
  <img src="https://img.shields.io/badge/betik-Python%203%20standart%20k%C3%BCt%C3%BCphane-3776AB?logo=python&logoColor=white" alt="Betik: Python 3, yalnız standart kütüphane">
  <img src="https://img.shields.io/badge/belge-EN%20%7C%20TR-6B6B6B" alt="Belgeler İngilizce ve Türkçe">
</p>

<p align="center">
  <a href="https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip"><img src="https://img.shields.io/badge/%C4%B0ndir-turkce--usta.zip-9A3B26?style=for-the-badge&logo=github&logoColor=white" alt="turkce-usta.zip dosyasını indir"></a>
  <a href="https://github.com/yigityildiz0/turkce-usta/releases"><img src="https://img.shields.io/badge/S%C3%BCr%C3%BCmler-t%C3%BCm%C3%BC-3B5B7A?style=for-the-badge" alt="Bütün sürümler"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/De%C4%9Fi%C5%9Fiklik%20g%C3%BCnl%C3%BC%C4%9F%C3%BC-ne%20de%C4%9Fi%C5%9Fti-555555?style=for-the-badge" alt="Değişiklik günlüğü"></a>
</p>

**Claude Code için hızlı kurulum** (macOS / Linux; diğer platformlar [Kurulum](#kurulum) bölümünde):

```bash
curl -L -o turkce-usta.zip https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip
mkdir -p ~/.claude/skills
unzip -o turkce-usta.zip -d ~/.claude/skills
```

İndirme bağlantısı her zaman yayımlanmış son sürümü gösterir.

<p align="center">
  <img src="docs/once-sonra.png" alt="Kavram çizimi. Solda ızgaraya dizilmiş aynı gri bloklar, yani aynı biçim ve boydaki cümleler. Sağda boyu ve kalınlığı değişen mürekkep vuruşları, yani değişken cümle ritmi" width="100%">
</p>

<p align="center"><sub>Kavram çizimi, test çıktısı değil: Solda aynı biçim ve boydaki cümleler, sağda skill'in hedeflediği değişken ritim.</sub></p>

## İçindekiler

- [Fikir: kısıt değil envanter](#fikir-kısıt-değil-envanter)
- [Özellikler](#özellikler)
- [4.0.0'da ne değişti](#400da-ne-değişti)
- [Nasıl çalışır](#nasıl-çalışır)
- [Önce-sonra örnekleri](#önce-sonra-örnekleri)
- [Kurulum](#kurulum)
- [Kullanım](#kullanım)
- [`denetle.py` denetim betiği](#denetlepy-denetim-betiği)
- [Skill'i güncel tutmak](#skilli-güncel-tutmak)
- [SSS](#sss)
- [Sorun giderme](#sorun-giderme)
- [Kaldırma](#kaldırma)
- [Gizlilik](#gizlilik)
- [İlişkili projeler](#ilişkili-projeler)
- [Lisans](#lisans)

## Fikir: kısıt değil envanter

Model Türkçeyi bilir ama dar bir kısmını kullanır. Türkçe yapay zekâ metninin asıl izi ele veren kelimeler değil, **tekdüzeliktir**:

- bütün cümleler özne-nesne-yüklem sırasında kurulur,
- bütün ilişkiler *ve, ama, çünkü* ile bağlanır,
- cümleler hep aynı boydadır.

İngilizce "humanizer" ya da "no AI slop" araçları *delve*, *crucial* gibi kelimeleri arar. Türkçede bunların doğrudan karşılığı olmadığı için sorunu göremezler ([references/12-yz-oruntuleri.md](references/12-yz-oruntuleri.md)).

Bu yüzden 4. sürüm modele yasak kelime listesi vermez, **malzeme** verir. Seçime anlam, okur ve kulak karar verir.

| | Yasak listesi (tipik humanizer) | Envanter (Türkçe Usta v4) |
|---|---|---|
| Modele verilen | Kaçınılacak kelime ve kalıplar | Cümle türleri, bağlayıcılar, ekler, noktalama kuralları ve Türkçe YZ örüntü kataloğu |
| Nadir bağlaçlar (*lakin*, *zira*, *hâlbuki*) | Çoğu zaman yasak ya da bütçeli | Serbest; yalnız aynı bağlayıcının yakın tekrarı bildirilir |
| Seçimin ölçütü | "Listede var mı?" | "Bu biçim o cümlede en iyi işi görüyor mu?" |
| Skill kataloğunun andığı risk | Uzun yasak listeleri modeli adı geçen kelimeye çekebilir (sınırlı kanıt) | Her katalog satırı bir örüntüyü ve yerine geçecek zengin seçeneği adlandırır |

## Özellikler

- **Kısıt değil malzeme.** *Lakin*, *zira*, *hâlbuki*, *gelgelelim* dâhil her bağlayıcı serbesttir. Tek ölçüt, seçilen biçimin o cümlede en iyi işi görüp görmediğidir. v3'teki "işaretli kelime bütçesi" kalktı.
- **Cümle türleri envanteri.** Cümleler dört eksende sınıflanır (yüklem, diziliş, anlam, yapı); her tür örnek ve kullanım yeriyle verilir: kurallı ve devrik, eksiltili, soru, ünlem, sıralı, bağlı, girişik cümle ([11](references/11-cumle-turleri.md)).
- **Bağlaç envanteri.** Bağlayıcılar ilişki türüne göre gruplanır (karşıtlık, neden, sonuç, ekleme, koşul, zaman, açıklama, örnekleme, vurgu), nüans ve noktalamasıyla. Karşıtlık, anlamına göre *ama*, *oysa*, *ne var ki* ya da *hâlbuki* olabilir ([03](references/03-baglaclar-ve-gecisler.md)).
- **Noktalama başvurusu.** Her işaret için TDK Yazım Kılavuzu kuralları, kesme işareti, sayı, tarih ve saat, *de/da*, *ki*, *mi* ([10](references/10-noktalama.md), ayrıntılı yazım için [07](references/07-tdk-yazim-ve-noktalama.md)).
- **Türkçe YZ örüntü kataloğu.** Yapı ve ritim (Y1-Y9), söz ve kalıp (S1-S8), biçim (B1-B4) örüntüleri; her birinin karşı hamlesi ve kanıt etiketi var: bağımsız çalışma, topluluk rehberi, ticari satıcı ya da ölçülmemiş gözlem ([12](references/12-yz-oruntuleri.md)).
- **Olgu kilidi.** Kaynaktaki her olgu, sayı, atıf, kesinlik derecesi ve neden-sonuç sırası korunur. Yeni bilgi eklenmez; somut veri gerekiyorsa `[somut veri: ...]` yer tutucusu bırakılır ([08](references/08-yz-izleri-ve-olgu-kilidi.md)).
- **Önce kullanıcı.** Kullanıcının verdiği uzunluk, biçim ve ton sınırı bütün üslup kurallarından önce gelir. Kullanıcının kendi yazısından örnek varsa onun cümle boyu, hitabı ve kelime düzeyi benimsenir.
- **Dört mod.** `yaz`, `düzelt` (varsayılan), `denetle`, `imla`. Ayrıntı [Kullanım](#kullanım) bölümünde.
- **Sicil profilleri.** Sohbet, blog, teknik, kurumsal, resmî, akademik, edebî, arayüz, seslendirme ve sosyal medya ([09](references/09-sicil-ve-ornekler.md)).
- **Çevrim dışı betik.** `scripts/denetle.py` yalnız Python standart kütüphanesiyle çalışır; ağ ya da dış paket istemez.

## 4.0.0'da ne değişti

| Alan | 3.0.0 | 4.0.0 |
|---|---|---|
| Yaklaşım | Nadir bağlaçlara bütçe (metin başına 1-2) | Sayı sınırı yok; yalnız aynı bağlayıcının yakın tekrarı bildirilir |
| `SKILL.md` | Uzun kural metni | Kısa, dört adımlı akış; ayrıntı başvuru dosyalarında |
| Devreye girme | Claude Code'da elle (`disable-model-invocation: true`) | Uzun ya da başkasına gidecek Türkçe metinde kendiliğinden; `/turkce-usta` yine çalışır |
| Başvuru dosyaları | 9 dosya | 12 dosya: yeni `10-noktalama`, `11-cumle-turleri`, `12-yz-oruntuleri`; `03` bağlaç envanteri olarak yeniden yazıldı |
| `denetle.py` | `işaretli-bütçe`, `işaretli-tekrar` | Bunlar kalktı; yeni kalıp ve kapanış desenleri, tek tip cümle boyu denetimi (`tekdüze-boy`) |
| Güncelleme | Yok | Yeni YZ örüntüsü eklemek için yerleşik yöntem ([aşağıda](#skilli-güncel-tutmak)) |

Tam liste: [CHANGELOG.md](CHANGELOG.md).

## Nasıl çalışır

### Tetik ve akış

```mermaid
flowchart TD
    A["İstek"] --> B{"Uzun ya da başkasına<br/>gidecek Türkçe metin mi?"}
    B -- "Hayır: kısa sohbet yanıtı,<br/>kod ya da kod yorumu" --> Z["Skill gerekmez"]
    B -- "Evet ya da kullanıcı<br/>'Türkçeleştir', 'düzelt', 'imla' dedi<br/>veya /turkce-usta yazdı" --> M["Mod seç:<br/>yaz / düzelt / denetle / imla"]
    M --> S1["Adım 1 · Taslak<br/>okur, mecra, sicil, hitap"]
    S1 --> S2["Adım 2 · Örüntü taraması<br/>12 numaralı katalog + isteğe bağlı denetle.py"]
    S2 --> S3["Adım 3 · Çeşitlendirme<br/>cümle türü, bağlayıcı,<br/>ek, ritim"]
    S3 --> S4["Adım 4 · Noktalama ve TDK"]
    S4 --> L{"Olgu kilidi:<br/>her olgu, sayı ve<br/>atıf yerinde mi?"}
    L -- "Hayır" --> S3
    L -- "Evet" --> R["Bir kez sesli okur gibi oku"]
    R --> O["Çıktı: moda göre yalnız metin<br/>ya da bulgu / tablo"]
```

- Skill'in açıklaması, uzun ya da başkasına gidecek Türkçe metinde istenmese de kullanılmasını söyler.
- Düzeltmede 1. adım kaynak metindir.
- 2. adımın bulguları ipucudur, hüküm değildir.

<details>
<summary><b>Değişmez üç kural ve varsayılan yazı tercihleri</b></summary>

Yaratıcılık serbesttir; şu üçü serbest değildir, çünkü bozulduklarında metin yanlış olur:

| Değişmez | Anlamı |
|---|---|
| TDK yazım ve dil bilgisi | Ek uyumu, özne-yüklem uyumu, anlatım bozukluğu, yazım ve noktalama |
| Olgu kilidi | Olgu, sayı, atıf, kesinlik derecesi (*muhtemelen*, *kesinlikle*) ve neden-sonuç sırası kaynaktaki gibi kalır |
| Kullanıcının talimatı ve sesi | Verilen sınıra uyulur; kullanıcının cümle boyu, hitabı ve kelime düzeyi benimsenir; doğal insan sesi aşırı düzeltmeyle bozulmaz |

Kullanıcı kendi tercihini vermediyse geçerli olan varsayılanlar:

- Yüklem varsayılan olarak sondadır; devrik cümle vurgu ya da ses için bilinçli seçilir.
- Kısa ve net cümle ağırlıklıdır, ama boylar karışıktır. Edilgen ve *-mektedir* yığılmaz.
- Çeviri kokan kalıp, boş giriş ve özet kapanış yoktur. Asıl istek başa gelir.
- Akademik metin, sunum, klinik metin ve resmî yazışmada emoji kullanılmaz; akademik ve resmîde edilgen çatı ve *-dır* sicilin gereği olarak ölçülü kalır.

</details>

### Başvuru haritası

```mermaid
flowchart LR
    SK["SKILL.md<br/>4 adımlı akış"]
    SK --> P["Örüntü taraması"]
    SK --> V["Çeşitlendirme"]
    SK --> T["Noktalama ve TDK"]
    SK --> X["Bağlam"]
    P --> R12["12 YZ örüntü kataloğu"]
    P --> R08["08 Çeviri izleri<br/>ve olgu kilidi"]
    V --> R11["11 Cümle türleri"]
    V --> R03["03 Bağlaç envanteri"]
    V --> R02["02 Ekler, kipler,<br/>ses olayları"]
    V --> R04["04 Söz varlığı<br/>ve çeşitlilik"]
    V --> R05["05 Anlatım ve ritim"]
    V --> R01["01 Cümle ve<br/>bilgi yapısı"]
    T --> R10["10 Noktalama"]
    T --> R07["07 Ayrıntılı TDK yazımı"]
    X --> R09["09 Sicil ve örnekler"]
    X --> R06["06 Seslendirme ve<br/>video metni"]
```

Model yalnız işin gerektirdiği dosyayı açar. Başvuru dosyalarının çoğu içindekilerle başlar; 03, 10 ve 11 bunun yerine özetle açılır.

<details>
<summary><b>12 başvuru dosyası ve hangisinin ne zaman açıldığı</b></summary>

| Dosya | Ne zaman |
|---|---|
| [12-yz-oruntuleri.md](references/12-yz-oruntuleri.md) | Örüntü taraması; yaşayan katalog ve güncelleme yöntemi |
| [11-cumle-turleri.md](references/11-cumle-turleri.md) | Cümle türleri ve çeşitleme |
| [03-baglaclar-ve-gecisler.md](references/03-baglaclar-ve-gecisler.md) | Bağlaç envanteri: anlam grupları, nüans, noktalama |
| [10-noktalama.md](references/10-noktalama.md) | TDK noktalama, kesme, sayı ve tarih, de/da/ki/mi |
| [01-cumle-ve-bilgi-yapisi.md](references/01-cumle-ve-bilgi-yapisi.md) | Söz dizimi, odak, sola dallanma, anlatım bozuklukları |
| [02-ekler-kipler-ve-ses-olaylari.md](references/02-ekler-kipler-ve-ses-olaylari.md) | Ek sırası ve uyumu, kip, görünüş, çatı |
| [04-soz-varligi-ve-cesitlilik.md](references/04-soz-varligi-ve-cesitlilik.md) | Kelime seçimi, yakın anlam, tekrar, kof fiiller, deyim |
| [05-anlatim-duygu-ve-ritim.md](references/05-anlatim-duygu-ve-ritim.md) | Duygu, ikileme, söz sanatı, açılış-kapanış, ritim |
| [06-seslendirme-ve-video-metni.md](references/06-seslendirme-ve-video-metni.md) | Kulak için yazım: video, podcast, seslendirme |
| [07-tdk-yazim-ve-noktalama.md](references/07-tdk-yazim-ve-noktalama.md) | Ayrıntılı yazım: birleşik kelime, şapka, terim ekleri |
| [08-yz-izleri-ve-olgu-kilidi.md](references/08-yz-izleri-ve-olgu-kilidi.md) | Çeviri izleri, yapısal tuzaklar, olgu kilidi, yanlış pozitifler |
| [09-sicil-ve-ornekler.md](references/09-sicil-ve-ornekler.md) | Sicil profilleri, resmî yazışma, önce-sonra örnekleri |

</details>

<details>
<summary><b>Türkçe YZ örüntü kataloğuna kısa bakış (Y1-Y9, S1-S8, B1-B4)</b></summary>

Burada yalnız kısa adlar var; örnekli, karşı hamleli ve kanıt etiketli tablonun tamamı [12-yz-oruntuleri.md](references/12-yz-oruntuleri.md) dosyasında. Bir örüntüyü bulmak hüküm değildir: Tek bir iz metni "yapay" yapmaz, izlerin birikmesi yapar.

| Grup | Örüntüler |
|---|---|
| Yapı ve ritim | Y1 tek kalıp cümle · Y2 *ve, ama, çünkü* üçlüsüne çökme · Y3 tek tip cümle boyu · Y4 cümle başı geçiş yığını · Y5 `-arak` zinciri · Y6 `-mektedir` ve edilgen yığını · Y7 özet kapanış · Y8 mekanik üçleme · Y9 retorik soru-cevap |
| Söz ve kalıp | S1 "sadece X değil, aynı zamanda Y" · S2 şişirilmiş önem, kof fiil · S3 çeviri bağlayıcıları (*bu bağlamda*, *söz konusu*) · S4 boş giriş · S5 sohbet artığı · S6 kalıp vurgu · S7 belirsiz atıf · S8 aforizma kapanışı |
| Biçim | B1 ara söz olarak uzun tire · B2 Markdown aşırılığı · B3 İngilizce başlık büyük harfi · B4 Oxford virgülü |

</details>

## Önce-sonra örnekleri

Örneklerin hepsi [09-sicil-ve-ornekler.md](references/09-sicil-ve-ornekler.md) dosyasından alındı. Bunlar skill için yazılmış başvuru örnekleridir, model çıktısı değildir. Her "sonra" metni, "önce" metnindeki bütün olguları, koşulları ve atıfları korur.

<details open>
<summary><b>Aşırı zenginleştirilmiş iş mesajı</b> (sorun nadir bağlaç değil)</summary>

| Önce | Sonra |
|---|---|
| Dosyayı gönderecektik, lakin imza tamamlanmadı. Bugün iletemiyoruz, zira imza eksik. İmza tamamlanınca dosyayı iletme nezaketini gösterebilir misiniz? | Dosyayı gönderecektik ama imza eksik olduğu için bugün gönderemiyoruz. İmza tamamlanınca dosyayı gönderir misiniz? |

**Ne değişti?** Sorun *lakin* ya da *zira* kelimesinin kendisi değil: Aynı gerekçe iki kez söyleniyor, rica da yapmacık bir kalıba bürünüyor. Plan, bugünkü engel ve koşullu rica korunuyor.

</details>

<details>
<summary><b>Teknik ve ürün anlatımı</b> (boş giriş, şişirilmiş önem, özet kapanış)</summary>

**Önce**

> Günümüzün hızla değişen dijital dünyasında, veritabanı önbelleklemesi sistem performansı açısından kritik bir önem taşımaktadır. Bu bağlamda Redis, düşük gecikmeli yanıtlar sunarak kullanıcı deneyimini üst seviyeye çıkarmada kilit bir rol oynamaktadır. Ayrıca API’ya gelen gereksiz yükü azaltmaktadır. Sonuç olarak, doğru yapılandırılmış bir önbellek katmanı sadece hızı artırmakla kalmaz, aynı zamanda sunucu maliyetlerini de düşürmektedir.

**Sonra**

> Veri tabanı önbelleği sistem performansı için kritik. Redis, düşük gecikmeli yanıtlarla kullanıcı deneyimini iyileştirmede önemli rol oynar ve API’ye binen gereksiz yükü azaltır. Önbellek doğru yapılandırıldığında sistem hızlanır, sunucu maliyetleri düşer.

**Ne değişti?** Giriş ve geçiş dolgusu kalktı. Düşük gecikme, gereksiz yük ve doğru yapılandırma koşulu korundu; sorgu oranı ya da sayfa açılış süresi uydurulmadı. Kısaltma *a-pi* diye okunduğu için *API’ya* yerine *API’ye* yazıldı.

</details>

<details>
<summary><b>Destek yanıtı</b> (sohbet artığı)</summary>

**Önce**

> Harika bir soru! Girişte yaşadığınız sorunun ne kadar zorlayıcı olduğunu çok iyi anlıyorum. Şifre sıfırlama bağlantınızın çalışmaması tarayıcı çerezlerinden kaynaklanıyor olabilir. Çözüm için tarayıcı geçmişini temizleme işlemini gerçekleştirin ve yeni bir gizli pencere açın. Umarım faydalı olmuştur!

**Sonra**

> Şifre sıfırlama bağlantısındaki sorun tarayıcı çerezlerinden kaynaklanıyor olabilir. Tarayıcı geçmişini temizleyin ve yeni bir gizli pencere açın.

**Ne değişti?** Sorun ve iki adım başa alındı. Olası neden yine olası; yanıt kendini doğrulanmış bir çözüm gibi sunmuyor.

</details>

<details>
<summary><b>Geçiş ve yüklem yığını</b></summary>

**Önce**

> Ekip yeni sürümü yayımlamak için gece geç saatlere kadar çalıştı. Ancak test ortamında beklenmedik bir hata ortaya çıktı. Ayrıca sunucu yükü de artış gösterdi ve bununla birlikte yanıt süreleri uzadı. Dolayısıyla planlanan geçişin ertelenmesi gerekti.

**Sonra**

> Ekip yeni sürümü yayımlamak için gece geç saatlere kadar çalıştı. Test ortamında beklenmedik bir hata çıktı. Sunucu yükü arttı, yanıt süreleri uzadı. Bu yüzden planlanan geçişi ertelemek gerekti.

**Ne değişti?** Yakın geçişler azaldı, sonuç bağı korundu. Yük artışının yanıt sürelerini tek başına uzattığı ya da sürelerin ne kadar arttığı ileri sürülmedi.

</details>

<details>
<summary><b>Kurumsal duyuru ve imla</b> (kesme, saat, ondalık virgül)</summary>

**Önce**

> Sosyal Güvenlik Kurumu’na yapılan başvurular saat 17:30’a kadar kabul edilmektedir. Ayrıca 657 sayılı Devlet Memurları Kanunu’ndan doğan haklarınız saklı tutulmuştur ve haklarınızdan vaz geçmeniz söz konusu değildir. %12.5 oranındaki kesinti de önümüzdeki ay düzeltilecektir.

**Sonra**

> Sosyal Güvenlik Kurumuna yapılan başvurular saat 17.30’a kadar kabul edilir. 657 sayılı Devlet Memurları Kanunu’ndan doğan haklarınız saklıdır. Haklarınızdan vazgeçmeniz söz konusu değildir. %12,5 oranındaki kesinti gelecek ay düzeltilecek.

**Ne değişti?** Kurum adına kesme konmadı, saat noktayla, ondalık virgülle yazıldı, *vazgeçmek* bitişik yazıldı. Kanun adındaki kesme kaldı.

</details>

<details>
<summary><b>Kısa sosyal medya duyurusu</b></summary>

**Önce**

> Büyük bir heyecanla duyuruyoruz! Atölyenin kayıt süreci başladı. Son başvuru tarihi 18 Mayıs. Ayrıntılı bilgiye profilimizde bulunan bağlantı üzerinden ulaşabilirsiniz.

**Sonra**

> Atölye kayıtları açıldı.
>
> Son başvuru 18 Mayıs. Ayrıntılar profilimizdeki bağlantıda.

**Ne değişti?** İlk satır haberi veriyor. Son tarih ve ayrıntıların yeri aynı; ücret, kontenjan ya da saat hakkında yeni bilgi eklenmedi. Emoji ve etiket ancak kullanıcı isterse eklenir.

</details>

Diğer örnekler (uzun sıfat-fiil öbeği, duygu ve geçmiş zaman, dilekçede talep, akademik öz) [09-sicil-ve-ornekler.md §5](references/09-sicil-ve-ornekler.md#5-önce-ve-sonra) bölümünde.

## Kurulum

**[turkce-usta.zip dosyasını indirin](https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip)**. Arşivin içinde `turkce-usta/` klasörü vardır (`SKILL.md`, `references/`, `scripts/`, `LICENSE`).

| Platform | Klasörün yeri | Nasıl çağrılır |
|---|---|---|
| Claude Code | `~/.claude/skills/turkce-usta/` | Uzun Türkçe metinde kendiliğinden ya da `/turkce-usta` |
| Codex, ChatGPT masaüstü | `~/.agents/skills/turkce-usta/` | Uzun Türkçe metinde kendiliğinden |
| Gemini CLI | `gemini skills install` ya da `~/.gemini/skills/` | Kendiliğinden; denetlemek için `/skills list` |
| Antigravity | `~/.gemini/config/skills/turkce-usta/` | Kendiliğinden |
| claude.ai, Gemini (web), ChatGPT çalışma alanları | Ayarlardan zip yükleme | Kendiliğinden; claude.ai'de `/turkce-usta` da olur |

### Claude Code

macOS / Linux:

```bash
curl -L -o turkce-usta.zip https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip
mkdir -p ~/.claude/skills
unzip -o turkce-usta.zip -d ~/.claude/skills
```

Windows (PowerShell):

```powershell
Invoke-WebRequest https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip -OutFile turkce-usta.zip
Expand-Archive turkce-usta.zip -DestinationPath "$HOME\.claude\skills" -Force
```

Sonuçta `~/.claude/skills/turkce-usta/SKILL.md` yolu oluşmalı. Claude Code'u yeniden başlatın. Skill artık uzun Türkçe metinde kendiliğinden devreye girer; `/turkce-usta` ile elle de çağırabilirsiniz.

<details>
<summary><b>Codex ve ChatGPT masaüstü</b></summary>

Arşivi kullanıcı skill klasörüne açın. Codex `~/.agents/skills/` klasörünü okur; eski `~/.codex/skills/` klasörü de geriye uyumluluk için okunmaya devam eder.

```bash
mkdir -p ~/.agents/skills
unzip -o turkce-usta.zip -d ~/.agents/skills
```

Windows'ta hedef klasör `"$HOME\.agents\skills"` olur. Codex'i yeniden başlatın.

</details>

<details>
<summary><b>Gemini CLI ve Antigravity</b></summary>

Gemini CLI depoyu doğrudan kurabilir:

```bash
gemini skills install https://github.com/yigityildiz0/turkce-usta
```

Bu komut skill'i kullanıcı profilinize kurar; yalnız o projede kullanmak için `--scope workspace` ekleyin. İsterseniz arşivi `~/.gemini/skills/` (ya da ortak `~/.agents/skills/`) altına da açabilirsiniz. Açık bir oturumda `/skills reload` komutuyla listeyi yenileyin.

Antigravity'nin uygulama, IDE ve komut satırı sürümleri ortak global klasörü okur: `~/.gemini/config/skills/`. Arşivi oraya açın; klasör adı `turkce-usta` olarak kalmalı.

</details>

<details>
<summary><b>claude.ai</b></summary>

1. `turkce-usta.zip` dosyasını indirin, açmayın.
2. **Customize → Skills → Add → Upload** yolunu izleyip zip dosyasını seçin. Kod çalıştırma özelliği açık olmalı.
3. Türkçe metin ya da düzeltme isteyin veya `/turkce-usta` yazın.

</details>

<details>
<summary><b>ChatGPT ve Gemini (web)</b></summary>

**ChatGPT:** Skill yükleme, yöneticinin açtığı Business, Enterprise ve Edu çalışma alanlarında var: **Plugins → Skills → Add → Upload from your computer**.

**Gemini (web):** **Customize → Skills → Create → Upload** yolundan `turkce-usta` klasörünü ya da zip dosyasını yükleyin. Gemini bir seferde tek skill alır ve `SKILL.md` dosyasını yüklemenin kökünde bekler.

Barındırılan platformlarda menü adları sık değişir; yol farklıysa platformun güncel belgesine bakın.

</details>

## Kullanım

| Mod | Ne zaman | Ne döner |
|---|---|---|
| `yaz` | Yeni metin | Yalnız metin; ön söz ve kapanış yorumu yok |
| `düzelt` (varsayılan, "Türkçeleştir") | Var olan ya da çevrilmiş metin | Temiz metin; istenmedikçe açıklama yok |
| `denetle` | "Nerede bozuk?" | Alıntılı bulgu listesi: **K** kesin hata, **Ç** çeviri ya da YZ izi, **Ü** üslup önerisi |
| `imla` | Yazım ve noktalama sorusu | Düzeltilmiş metin + `Yanlış → Doğru → Kural` tablosu |

Mod belirtmezseniz skill `düzelt` modunda çalışır ve yalnız temizlenmiş metni verir.

```text
/turkce-usta düzelt: Bu yeni özellik, kullanıcıların kendi verilerini daha etkili bir şekilde yönetmelerine olanak sağlayarak önemli bir rol oynamaktadır.
```

```text
/turkce-usta yaz: Belediyeye sokak lambası arızası için resmî bir dilekçe. Ad, adres ve tarih yer tutucu olsun.
```

```text
/turkce-usta denetle: (metninizi buraya yapıştırın)
```

```text
/turkce-usta imla: Sende yarınki toplantıya gelecekmisin?
```

Kendiliğinden devreye giren platformlarda "Bu e-postayı doğallaştır" gibi düz bir istek yeterlidir.

## `denetle.py` denetim betiği

Skill'in, kod çalıştırabildiğinde 2. adımda kullandığı deterministik ön tarama. Python 3, yalnız standart kütüphane.

```bash
python -B scripts/denetle.py metin.md --sicil blog
python -B scripts/denetle.py senaryo.txt --sicil seslendirme --json
cat metin.txt | python -B scripts/denetle.py - --sicil sohbet
```

```mermaid
flowchart LR
    I["UTF-8 dosya<br/>ya da standart girdi"] --> S["Paragraf, başlık<br/>ve cümlelere ayır<br/>(kod, tablo, bağlantı hedefi<br/>ve alıntı atlanır)"]
    S --> C1["Yazım<br/>de/da, ki, mi, kesme,<br/>sayı, saat"]
    S --> C2["Çizgi, bağlayıcı<br/>tekrarı, paragraf<br/>geçişleri"]
    S --> C3["Cümle denetimleri<br/>kalıp, açılış, kapanış,<br/>-arak, -mektedir,<br/>tek tip boy, seslendirme"]
    S --> C4["İçerik kelimesi<br/>tekrarı"]
    C1 --> R["Bulgular sıralanır<br/>K → Ç → Ü"]
    C2 --> R
    C3 --> R
    C4 --> R
    R --> O["Metin rapor ya da --json<br/>çıkış kodu 0 / 1 / 2"]
```

| Seçenek ya da çıktı | Değerler |
|---|---|
| `--sicil` (eşi `--register`) | `sohbet` (varsayılan), `blog`, `teknik`, `kurumsal`, `resmi`, `akademik`, `edebi`, `ux`, `seslendirme`, `sosyal` |
| `--json` | Metin yerine makinenin okuyacağı rapor |
| Bulgu türleri | `K` kesin yazım hatası · `Ç` çeviri ya da YZ izi · `Ü` üslup önerisi |
| Çıkış kodları | `0` kesin hata yok · `1` kesin yazım hatası var · `2` girdi ya da komut hatası |

Betik kataloğun bir kısmını kapsar, tamamını değil; yazarlık ya da olgu doğruluğu hakkında karar vermez.

<details>
<summary><b><code>docs/ornek-metin.txt</code> üzerinde örnek çalıştırma</b></summary>

[`docs/ornek-metin.txt`](docs/ornek-metin.txt), bu iş için bilerek yapay yazılmış 67 kelimelik bir paragraftır (genel, gerçek metin içermez). Komut ve çıktının tamamı:

```bash
python -I scripts/denetle.py --sicil blog docs/ornek-metin.txt
```

```text
blog | 67 kelime | 8 cümle | 7 bulgu
1:1 [Ç] kalıp-açılış  Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru. → "Günümüzün hızla değişen dünyasında"
1:57 [Ç] kalıp  Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru. → "büyük bir önem taşımaktadır"
1:86 [Ç] kalıp  Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru. → "Önemle belirtmek gerekir ki"
1:233 [Ç] kalıp  Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru. → "kritik bir rol oynamaktadır"
1:262 [Ç] kalıp  Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru. → "Bu bağlamda"
1:478 [Ç] kalıp-kapanış  Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru. → "Sonuç olarak"
1:248 [Ü] makta-yığılması  8 cümlenin 5 tanesinde «-maktadır» veya «-mektedir» var. → "oynamaktadır"
```

Her satır `satır:sütun [tür] bulgu-kimliği  mesaj → "eşleşen metin"` düzenindedir. Aynı paragrafta "Uzmanlara göre" (belirsiz atıf, S7) ve "sadece ... kalmaz, aynı zamanda" (S1, desenin yakalamadığı bir biçimde) da var; betik bunları işaretlemedi.

</details>

<details>
<summary><b>JSON çıktısının alanları</b></summary>

`--json` ile rapor tek bir nesne olarak gelir:

| Alan | Anlamı |
|---|---|
| `sicil` | Kullanılan sicil |
| `kelime_sayisi`, `cumle_sayisi` | Kelime ve cümle sayısı |
| `bulgu_sayisi` | Bulgu sayısı |
| `bulgular[]` | Her bulgu: `kimlik`, `tur` (`K`/`Ç`/`Ü`), `satir`, `sutun`, `mesaj`, `ornek` (eşleşen metin) |

</details>

<details>
<summary><b>Testler ve v3 değerlendirme arşivi</b></summary>

Testler depo kökünden çalışır:

```bash
python -I testler/denetle_test.py
```

[`docs/v3-degerlendirme-arsivi/`](docs/v3-degerlendirme-arsivi) klasörü, v3 README'sinde özetlenen v2.2.0 kör değerlendirmesinin verilerini (6 model, 96 çıktı) saklar; bu değerlendirme v4 için tekrarlanmadı.

</details>

## Skill'i güncel tutmak

`12-yz-oruntuleri.md` kataloğu kullanıldıkça büyümek için tasarlandı. Kullanıcı bir metnin "yapay durduğunu" söylediğinde ya da düzeltmede aynı kalıp ikinci kez çıktığında ajan o dosyanın §5 yöntemini izler:

```mermaid
flowchart TD
    A["Kullanıcı: bu YZ gibi duruyor<br/>ya da aynı kalıp ikinci kez çıktı"] --> B["Örüntüyü bir cümleyle adlandır,<br/>gerçek bir örnek al"]
    B --> C["§4 Yeni gözlemler bölümüne<br/>tarihli satır ekle"]
    C --> D{"En az iki ayrı<br/>metinde görüldü mü?"}
    D -- "Hayır" --> W["Yeni kanıt bekle"]
    D -- "Evet" --> E["§1-3'teki tabloya numarasıyla taşı:<br/>Y10, S9, B5..."]
    E --> F{"Düzenli ifadeyle<br/>yakalanabilir mi?"}
    F -- "Evet" --> G["denetle.py desenlerine ekle,<br/>örnek dosyada doğrula"]
    F -- "Hayır" --> H["Yalnız katalogda kalır"]
    G --> I{"Yeni model sürümlerinde<br/>artık görülmüyor mu?"}
    H --> I
    I -- "Evet" --> J["Tarihli 'emekli' notu düş,<br/>silme"]
```

§5'in kuralları: Her satır bir örüntüyü ve yerine geçecek zengin seçeneği tarif eder, "şu kelimeyi kullanma" türünden yasak eklenmez; uzun yasak listeleri modeli adı geçen kelimeye çekebilir (dosya bunun için sınırlı kanıt gösteriyor). §4 dışındaki dosyalara yalnız kullanıcı isterse dokunulur.

## SSS

<details>
<summary><b>Bir metni yapay zekânın yazıp yazmadığını tespit eder mi?</b></summary>

Hayır. Ne skill ne de `denetle.py` yazarlık hakkında karar verir. Katalog, Türkçeyi tekdüze ya da çeviri kokulu gösteren örüntüleri listeler; birini bulmak düzeltme ipucudur, bir şeyin kanıtı değildir.

</details>

<details>
<summary><b>Metnimi "zenginleştirmek" için olgu, kaynak ya da sayı ekler mi?</b></summary>

Hayır. Olgu kilidi kaynaktaki her olguyu, sayıyı, atfı ve kesinlik derecesini korur, yeni bilgi eklemez. Somut veri işe yarayacaksa `[somut veri: ...]` yer tutucusu bırakır; eksik kaynak için katalog `[kaynak: ...]` önerir.

</details>

<details>
<summary><b>Yabancı kökenli kelimeleri öz Türkçeyle değiştirir mi?</b></summary>

Hayır. *Sistem*, *detay*, *performans* gibi yaşayan kelimeler zorla öz Türkçeye çevrilmez; öz Türkçe de "fazla yeni" diye dışlanmaz. Anahtar terim metin boyunca aynı kalır.

</details>

<details>
<summary><b>Akademik ya da resmî metni sohbet diline indirir mi?</b></summary>

Hayır. Her sicilin kendi profili var. Akademik ve resmî metinde edilgen çatı ve *-dır* sicilin gerektirdiği ölçüde kalır; sohbete de resmî yazı kalıbı giydirilmez.

</details>

<details>
<summary><b>Python gerekli mi?</b></summary>

Yalnız isteğe bağlı `denetle.py` ön taraması için. Skill'in kendisi düz metindir, kod çalıştıramayan platformlarda da çalışır; o durumda 2. adım yalnız katalogla yapılır.

</details>

<details>
<summary><b>v3'teki işaretli kelime bütçesi neden kalktı?</b></summary>

Çünkü Türkçe YZ metnindeki sorun nadir kelime değil, tekdüzelik. 4. sürüm her bağlayıcıya izin verir, yalnız aynı bağlayıcının yakın tekrarını bildirir. Ayrıntı: [4.0.0'da ne değişti](#400da-ne-değişti).

</details>

## Sorun giderme

<details>
<summary><b>Skill Claude Code'da devreye girmiyor</b></summary>

`~/.claude/skills/turkce-usta/SKILL.md` yolunun var olduğunu denetleyin (iç içe `turkce-usta/turkce-usta/` değil). Claude Code'u yeniden başlatın. Kısa sohbet yanıtı ve kod tasarım gereği kapsam dışıdır; zorlamak için `/turkce-usta` yazın.

</details>

<details>
<summary><b>Gemini CLI listede göstermiyor</b></summary>

Oturumda `/skills reload` ya da `/skills list` çalıştırın. Terminalden `gemini skills list` bulunan skill'leri gösterir.

</details>

<details>
<summary><b><code>denetle.py</code> Windows'ta Türkçe harfleri bozuk gösteriyor</b></summary>

Betik UTF-8 yazar; konsolu UTF-8'e geçirin (ör. `chcp 65001`) ya da Windows Terminal kullanın. Girdi dosyası UTF-8 olmalı, değilse betik `2` koduyla çıkar.

</details>

<details>
<summary><b>Çıktı istenenden uzun</b></summary>

v4'te kullanıcının sınırı üslup kurallarından önce gelir; sınırı istekte açıkça yineleyin.

</details>

<details>
<summary><b>Nadir bir kelime işaretlendi</b></summary>

v4 nadir kelimenin kendisini değil, aynı bağlayıcının yakın tekrarını işaretler. Bulguyu ipucu sayın.

</details>

## Kaldırma

<details>
<summary><b>Skill'i her platformdan kaldırmak</b></summary>

`turkce-usta` klasörünü açtığınız yerden silin, ardından ajanı yeniden başlatın:

| Platform | Kaldırılacak |
|---|---|
| Claude Code | `~/.claude/skills/turkce-usta/` |
| Codex, ChatGPT masaüstü | `~/.agents/skills/turkce-usta/` (ya da `~/.codex/skills/turkce-usta/`) |
| Gemini CLI | `gemini skills uninstall turkce-usta` ya da `~/.gemini/skills/turkce-usta/` klasörünü silin |
| Antigravity | `~/.gemini/config/skills/turkce-usta/` |
| claude.ai, Gemini (web), ChatGPT | Yüklediğiniz ayar sayfasındaki Skills listesinden kaldırın |

Claude Code için macOS / Linux örneği:

```bash
rm -rf ~/.claude/skills/turkce-usta
```

Windows (PowerShell):

```powershell
Remove-Item -Recurse -Force "$HOME\.claude\skills\turkce-usta"
```

</details>

## Gizlilik

<details>
<summary><b>Skill metninizle ne yapar?</b></summary>

Skill düz metin ve tek bir çevrim dışı Python betiğinden oluşur. Ağ isteği yapmaz, veri toplamaz. Metninizin nereden geçtiği yalnız kullandığınız ajan platformuna bağlıdır.

</details>

## İlişkili projeler

Katalog kaynaklarında anılan diğer Türkçe uyarlamalar:

- [yucezerey/turkish-anti-ai-skill](https://github.com/yucezerey/turkish-anti-ai-skill)
- [bushrabeg/turkce-humanizer](https://github.com/bushrabeg/turkce-humanizer)

## Lisans

[MIT](LICENSE) · Hazırlayan: [yigityildiz0](https://github.com/yigityildiz0)
