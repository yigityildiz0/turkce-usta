<p align="center">
  <img src="docs/kapak.png" alt="Türkçe Usta: ç, ğ, ı, ö, ş ve ü harfleri" width="100%">
</p>

<p align="center"><a href="README.md">English</a> · <b>Türkçe</b></p>

# Türkçe Usta

Türkçe Usta, dil modellerinin Türkçeyi özenli bir anadili yazarı gibi yazıp düzeltmesine yardım eden bir **agent skill** paketidir. Claude, ChatGPT/Codex, Gemini ya da Antigravity ile Türkçe metin üreten herkes için: e-posta, dilekçe, makale, ürün metni, senaryo, seslendirme, sosyal medya gönderisi.

Model Türkçeyi bilir ama dar bir kısmını kullanır. Türkçe yapay zekâ metninin asıl izi ele veren kelimeler değil, **tekdüzeliktir**: Bütün cümleler özne-nesne-yüklem sırasında kurulur, bütün ilişkiler *ve, ama, çünkü* ile bağlanır, cümleler hep aynı boydadır. İngilizce "humanizer" ya da "no AI slop" araçları *delve*, *crucial* gibi kelimeleri arar; Türkçede bunların doğrudan karşılığı olmadığı için sorunu göremezler ([references/12-yz-oruntuleri.md](references/12-yz-oruntuleri.md)).

Bu yüzden 4. sürüm modele yasak kelime listesi vermez, **malzeme** verir: Türkçenin cümle türlerini, bağlayıcılarını, eklerini ve noktalamasını bir envanter olarak, Türkçe YZ örüntülerini de bir katalog olarak önüne serer. Seçime anlam, okur ve kulak karar verir.

<p align="center">
  <a href="https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip">
    <img src="https://img.shields.io/badge/%C4%B0ndir-turkce--usta.zip-9A3B26?style=for-the-badge" alt="İndir: turkce-usta.zip">
  </a>
</p>

<p align="center">
  <img src="docs/once-sonra.png" alt="Solda ızgaraya dizilmiş aynı gri bloklar, sağda boyu ve kalınlığı değişen mürekkep vuruşları" width="100%">
</p>

Yukarıdaki görsel bir kavram çizimidir, test çıktısı değildir: Solda aynı biçim ve boydaki cümleler, sağda skill'in hedeflediği değişken ritim. v4'ün "iz tekdüzeliktir" fikriyle örtüşür.

## İçindekiler

- [Özellikler](#özellikler)
- [4.0.0'da ne değişti](#400da-ne-değişti)
- [Nasıl çalışır](#nasıl-çalışır)
- [Kurulum](#kurulum)
- [Kullanım](#kullanım)
- [`denetle.py` denetim betiği](#denetlepy-denetim-betiği)
- [Skill'i güncel tutmak](#skilli-güncel-tutmak)
- [Sorun giderme](#sorun-giderme)
- [Gizlilik](#gizlilik)
- [İlişkili projeler](#ilişkili-projeler)
- [Lisans](#lisans)

## Özellikler

- **Kısıt değil malzeme.** *Lakin*, *zira*, *hâlbuki*, *gelgelelim* dâhil her bağlayıcı serbesttir. Tek ölçüt, seçilen biçimin o cümlede en iyi işi görüp görmediğidir. v3'teki "işaretli kelime bütçesi" kalktı.
- **Cümle türleri envanteri.** Cümleler dört eksende sınıflanır (yüklem, diziliş, anlam, yapı); her tür örnek ve kullanım yeriyle verilir: kurallı ve devrik, eksiltili, soru, ünlem, sıralı, bağlı, girişik cümle ([11](references/11-cumle-turleri.md)).
- **Bağlaç envanteri.** Bağlayıcılar ilişki türüne göre gruplanır (karşıtlık, neden, sonuç, ekleme, koşul, zaman, açıklama, örnekleme, vurgu), nüans ve noktalamasıyla. Karşıtlık, anlamına göre *ama*, *oysa*, *ne var ki* ya da *hâlbuki* olabilir ([03](references/03-baglaclar-ve-gecisler.md)).
- **Noktalama başvurusu.** Her işaret için TDK Yazım Kılavuzu kuralları, kesme işareti, sayı, tarih ve saat, *de/da*, *ki*, *mi* ([10](references/10-noktalama.md), ayrıntılı yazım için [07](references/07-tdk-yazim-ve-noktalama.md)).
- **Türkçe YZ örüntü kataloğu.** Yapı ve ritim (Y1-Y9), söz ve kalıp (S1-S8), biçim (B1-B4) örüntüleri; her birinin karşı hamlesi ve kanıt etiketi var: bağımsız çalışma, topluluk rehberi, ticari satıcı ya da ölçülmemiş gözlem ([12](references/12-yz-oruntuleri.md)).
- **Olgu kilidi.** Kaynaktaki her olgu, sayı, atıf, kesinlik derecesi ve neden-sonuç sırası korunur. Yeni bilgi eklenmez; somut veri gerekiyorsa `[somut veri: ...]` yer tutucusu bırakılır ([08](references/08-yz-izleri-ve-olgu-kilidi.md)).
- **Önce kullanıcı.** Kullanıcının verdiği uzunluk, biçim ve ton sınırı bütün üslup kurallarından önce gelir. Kullanıcının kendi yazısından örnek varsa onun cümle boyu, hitabı ve kelime düzeyi benimsenir.
- **Dört mod.** `yaz`, `düzelt` (varsayılan), `denetle` (K kesin hata, Ç çeviri ya da YZ izi, Ü üslup önerisi), `imla` (`Yanlış → Doğru → Kural` tablosuyla).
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
| Güncelleme | Yok | Yeni YZ örüntüsü eklemek için yerleşik yöntem (aşağıda) |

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

Skill'in açıklaması, uzun ya da başkasına gidecek Türkçe metinde istenmese de kullanılmasını söyler; düzeltmede 1. adım kaynak metindir. 2. adımın bulguları ipucudur, hüküm değildir.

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

Model yalnız işin gerektirdiği dosyayı açar; başvuru dosyalarının çoğunun başında içindekiler var (03, 10 ve 11 hariç; bunlar özetle başlar).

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

### Önce-sonra örneği

[09-sicil-ve-ornekler.md](references/09-sicil-ve-ornekler.md) dosyasından (skill için yazılmış başvuru örneği, model çıktısı değil):

| Önce | Sonra |
|---|---|
| Dosyayı gönderecektik, lakin imza tamamlanmadı. Bugün iletemiyoruz, zira imza eksik. İmza tamamlanınca dosyayı iletme nezaketini gösterebilir misiniz? | Dosyayı gönderecektik ama imza eksik olduğu için bugün gönderemiyoruz. İmza tamamlanınca dosyayı gönderir misiniz? |

Sorun *lakin* ya da *zira* kelimesinin kendisi değil: Aynı gerekçe iki kez söyleniyor, rica da yapmacık bir kalıba bürünüyor. Plan, bugünkü engel ve koşullu rica korunuyor.

## Kurulum

Paketi indirin: **[turkce-usta.zip](https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip)**. Arşivin içinde `turkce-usta/` klasörü vardır (`SKILL.md`, `references/`, `scripts/`, `LICENSE`). Bağlantı her zaman yayımlanmış son sürümü gösterir.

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

### Codex ve ChatGPT masaüstü

Arşivi kullanıcı skill klasörüne açın. Codex `~/.agents/skills/` klasörünü okur; eski `~/.codex/skills/` klasörü de geriye uyumluluk için okunmaya devam eder.

```bash
mkdir -p ~/.agents/skills
unzip -o turkce-usta.zip -d ~/.agents/skills
```

Windows'ta hedef klasör `"$HOME\.agents\skills"` olur. Codex'i yeniden başlatın.

### Antigravity ve Gemini CLI

Antigravity'nin uygulama, IDE ve komut satırı sürümleri ortak global klasörü okur: `~/.gemini/config/skills/`. Arşivi oraya açın; klasör adı `turkce-usta` olarak kalmalı.

Gemini CLI depoyu doğrudan kurabilir:

```bash
gemini skills install https://github.com/yigityildiz0/turkce-usta
```

Ya da arşivi `~/.gemini/skills/` (veya ortak `~/.agents/skills/`) altına açın. Açık bir oturumda `/skills reload` komutuyla listeyi yenileyin.

### claude.ai

1. `turkce-usta.zip` dosyasını indirin, açmayın.
2. **Customize → Skills → Add → Upload** yolunu izleyip zip dosyasını seçin. Kod çalıştırma özelliği açık olmalı.
3. Türkçe metin ya da düzeltme isteyin veya `/turkce-usta` yazın.

### ChatGPT

Skill yükleme, yöneticinin açtığı Business, Enterprise ve Edu çalışma alanlarında var: **Plugins → Skills → Add → Upload from your computer**.

### Gemini (web)

**Customize → Skills → Create → Upload** yolundan `turkce-usta` klasörünü ya da zip dosyasını yükleyin. Gemini bir seferde tek skill alır ve `SKILL.md` dosyasını yüklemenin kökünde bekler.

Barındırılan platformlarda menü adları sık değişir; yol farklıysa platformun güncel belgesine bakın.

## Kullanım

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

- **Siciller (`--sicil`):** `sohbet`, `blog`, `teknik`, `kurumsal`, `resmi`, `akademik`, `edebi`, `ux`, `seslendirme`, `sosyal`. Eski `--register` seçeneği de çalışır.
- **Bulgu türleri:** `K` kesin yazım hatası, `Ç` çeviri ya da YZ izi, `Ü` üslup önerisi.
- **Çıkış kodları:** `0` kesin hata yok, `1` kesin yazım hatası var, `2` girdi ya da komut hatası.
- **Kapsam:** yazım (sık hatalar, *de/da*, *ki*, *mi*, kurum ve kısaltmada kesme, sayı, saat), katalogdaki kalıp, açılış ve kapanışlar, tekrarlanan bağlayıcı, içerik kelimesi ve cümle açılışı tekrarı, `-arak` ve `-mektedir` yığılması, tek tip cümle boyu, seslendirme denetimleri. Markdown'da kod, tablo, bağlantı hedefi ve aynen alıntıya dokunulmaz.

Bu iş için bilerek yapay yazılmış, 67 kelimelik (genel, gerçek metin içermeyen) [`docs/ornek-metin.txt`](docs/ornek-metin.txt) dosyasında örnek çalıştırma. Komut ve çıktının tamamı:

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

Aynı paragrafta "Uzmanlara göre" (belirsiz atıf, S7) ve "sadece ... kalmaz, aynı zamanda" (S1, desenin yakalamadığı bir biçimde) da var; betik bunları işaretlemedi. Betik kataloğun bir kısmını kapsar, tamamını değil; yazarlık ya da olgu doğruluğu hakkında karar vermez.

Testler depo kökünden çalışır:

```bash
python -I testler/denetle_test.py
```

[`docs/v3-degerlendirme-arsivi/`](docs/v3-degerlendirme-arsivi) klasörü, v3 README'sinde özetlenen v2.2.0 kör değerlendirmesinin verilerini (6 model, 96 çıktı) saklar; bu değerlendirme v4 için tekrarlanmadı.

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

## Sorun giderme

| Belirti | Olası neden ve çözüm |
|---|---|
| Skill Claude Code'da devreye girmiyor | `~/.claude/skills/turkce-usta/SKILL.md` yolunun var olduğunu denetleyin (iç içe `turkce-usta/turkce-usta/` değil). Claude Code'u yeniden başlatın. Kısa sohbet yanıtı ve kod tasarım gereği kapsam dışıdır; zorlamak için `/turkce-usta` yazın. |
| Gemini CLI listede göstermiyor | Oturumda `/skills reload` ya da `/skills list` çalıştırın. |
| `denetle.py` Windows'ta Türkçe harfleri bozuk gösteriyor | Betik UTF-8 yazar; konsolu UTF-8'e geçirin (ör. `chcp 65001`) ya da Windows Terminal kullanın. Girdi dosyası UTF-8 olmalı, değilse betik `2` koduyla çıkar. |
| Çıktı istenenden uzun | v4'te kullanıcının sınırı üslup kurallarından önce gelir; sınırı istekte açıkça yineleyin. |
| Nadir bir kelime işaretlendi | v4 nadir kelimenin kendisini değil, aynı bağlayıcının yakın tekrarını işaretler. Bulguyu ipucu sayın. |

## Gizlilik

Skill düz metin ve tek bir çevrim dışı Python betiğinden oluşur. Ağ isteği yapmaz, veri toplamaz. Metninizin nereden geçtiği yalnız kullandığınız ajan platformuna bağlıdır.

## İlişkili projeler

Katalog kaynaklarında anılan diğer Türkçe uyarlamalar:

- [yucezerey/turkish-anti-ai-skill](https://github.com/yucezerey/turkish-anti-ai-skill)
- [bushrabeg/turkce-humanizer](https://github.com/bushrabeg/turkce-humanizer)

## Lisans

[MIT](LICENSE)
