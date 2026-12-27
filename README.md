<p align="center">
  <img src="docs/kapak.png" alt="Türkçe Usta kapağı: ç, ğ, ı, ö, ş ve ü harfleri" width="100%">
</p>

<p align="center">
  <img src="assets/logo.svg" width="96" height="96" alt="Türkçe Usta logosu: dolma kalem ucu ve yumuşak g işareti">
</p>

<h1 align="center">Türkçe Usta</h1>

<p align="center"><b>Yapay zekâya doğal, TDK'ye uygun Türkçe yazdıran ve metninizi düzelten bir beceri (skill).</b><br>
Claude, ChatGPT, Gemini, Codex, Antigravity ve DeepSeek Harness gibi araçlarda çalışır.</p>

<p align="center">
  <a href="https://github.com/yigityildiz0/turkce-usta/releases/latest"><img src="https://img.shields.io/github/v/release/yigityildiz0/turkce-usta?label=s%C3%BCr%C3%BCm&color=9A3B26" alt="Son sürüm"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/yigityildiz0/turkce-usta?label=lisans&color=555" alt="Lisans: MIT"></a>
  <img src="https://img.shields.io/badge/dil-yaln%C4%B1z%20T%C3%BCrk%C3%A7e-3B5B7A" alt="Dil: yalnız Türkçe">
  <img src="https://img.shields.io/badge/betik-Python%203%2C%20ba%C4%9F%C4%B1ml%C4%B1l%C4%B1k%20yok-3776AB?logo=python&logoColor=white" alt="Betik: Python 3, bağımlılık yok">
</p>

<p align="center">
  <a href="https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip"><img src="https://img.shields.io/badge/%C4%B0ndir-Ajan%20paketi-9A3B26?style=for-the-badge&logo=github&logoColor=white" alt="Ajan paketini indir"></a>
  <a href="https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta-web.zip"><img src="https://img.shields.io/badge/%C4%B0ndir-Web%20paketi-3B5B7A?style=for-the-badge&logo=github&logoColor=white" alt="Web paketini indir"></a>
  <a href="https://github.com/yigityildiz0/turkce-usta/releases"><img src="https://img.shields.io/badge/S%C3%BCr%C3%BCmler-t%C3%BCm%C3%BC-555555?style=for-the-badge" alt="Bütün sürümler"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/De%C4%9Fi%C5%9Fiklik%20g%C3%BCnl%C3%BC%C4%9F%C3%BC-ne%20de%C4%9Fi%C5%9Fti-555555?style=for-the-badge" alt="Değişiklik günlüğü"></a>
</p>

## Bir bakışta

Yapay Türkçeyi ele veren şey çoğu zaman kelimeler değil, metnin iskeletidir: cümle başına dizilen *ayrıca* ve *sonuç olarak*, gereksiz noktalı virgüller, art arda *-arak* ekleri, metni özetleyen son paragraf. Bir de uydurulmuş ayrıntı vardır: verilmemiş bir neden, istenmemiş bir öğüt. Türkçe Usta modele Türkçenin cümle türlerini, bağlaçlarını, eklerini ve noktalamasını açar, bir de sınır çizer: Verilmeyen bilgi yazılmaz.

```mermaid
flowchart LR
    A["Siz:<br/>'Bu e-postayı doğallaştır'"] --> B["Taslak<br/>okur, tür, hitap"]
    B --> C["Örüntü taraması<br/>yapay kalıp var mı?"]
    C --> D["Çeşitlendirme<br/>cümle, bağ, ek, ritim"]
    D --> E["Yazım ve noktalama<br/>TDK"]
    E --> F["Temiz metin"]
```

Sayılar, adlar, tarihler ve iddianın gücü yerinde kalır. Kaynakta olmayan bilgi, öneri ve kullanım yeri eklenmez.

**Kime göre?** Yapay zekâya e-posta, dilekçe, makale, ürün metni ya da çeviri yazdırıp sonucu elle düzeltmekten yorulanlara. Kısa sohbet yanıtına ve koda karışmaz. Metni yapay zekâ denetleyicilerinden geçirmeyi de vadetmez; amacı okunur Türkçedir.

| Durumunuz | Gidilecek yer |
|---|---|
| 🤖 Yapay zekâm kursun | [Yapay zekâya kurdurun](#yapay-zekaya-kurdur) |
| 🌐 claude.ai, ChatGPT ya da Gemini (web) | [Web uygulamaları](#web-uygulamalari) |
| 💻 Claude Code, Codex, Antigravity, Gemini CLI | [Komut satırı ajanları](#komut-satiri-ajanlari) |
| 🔬 İçinde ne var? | [Nasıl çalışır](#nasil-calisir) |
| 📊 İşe yarıyor mu? | [Deney](#deney) |

<a id="once-sonra"></a>

## Önce ve sonra

Aşağıdakiler beceri için elle yazılmış örneklerdir. Gerçek model çıktıları [deney bölümünde](#deney).

| Sorun | Önce | Sonra |
|---|---|---|
| Cümle başı bağ sözleri | Kayıtlar açıldı. Ayrıca kontenjan da artırıldı. Dolayısıyla başvurular başladı. | Kayıtlar açıldı, kontenjan da arttı. Başvurular başladı. |
| *-arak* zinciri, noktalı virgül | Ekip verileri toplayarak ve karşılaştırarak raporu hazırladı; sonuçlar olumluydu. | Ekip verileri toplayıp karşılaştırdı, raporu yazdı. Sonuçlar olumluydu. |
| Kalıp fiil | Uygulama, çevrim dışı çalışmaya olanak sağlamaktadır ve üç farklı temaya sahiptir. | Uygulama çevrim dışı da çalışır, üç teması var. |
| Arayüz dili | Geçersiz giriş gerçekleştirildi. | Parola yanlış. Yeniden deneyin. |
| Yazım | Türk Dil Kurumu'na saat 17:30'da % 12.5 | Türk Dil Kurumuna saat 17.30'da %12,5 |

<a id="kurulum"></a>

## Kurulum

Üç yol var. Hangisi size uyuyorsa onu izleyin; hepsi birkaç dakikalık iş.

<a id="yapay-zekaya-kurdur"></a>

### 🤖 Yapay zekâya kurdurun

Komut çalıştırabilen bir yapay zekâ ajanınız varsa (Claude Code, Codex, Antigravity, Gemini CLI ve benzerleri) kurulumu ona bırakabilirsiniz. Aşağıdaki istemi kopyalayıp ajana yapıştırın:

```text
https://github.com/yigityildiz0/turkce-usta deposundaki KURULUM.md dosyasını oku ve Türkçe Usta skill'ini bu bilgisayara kur. Kurmadan önce hangi klasöre ne yazacağını bana söyle ve onayımı iste. İş bitince ne kurduğunu üç satırda özetle.
```

Ajan, [KURULUM.md](KURULUM.md) dosyasındaki adımları izler: platformu belirler, paketi indirir, özetini doğrular, doğru klasöre açar. Bir adımda takılırsa size sorar. claude.ai, ChatGPT ve Gemini (web) gibi dosya yazamayan uygulamalarda ajan sizi aşağıdaki web adımlarına yönlendirir.

<a id="web-uygulamalari"></a>

### 🌐 Web uygulamaları: claude.ai, ChatGPT, Gemini

Bu uygulamalara skill'i zip ya da klasör olarak yüklersiniz. Önce **web paketini** indirin:

<p>
  <a href="https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta-web.zip"><img src="https://img.shields.io/badge/%C4%B0ndir-turkce--usta--web.zip-3B5B7A?style=for-the-badge&logo=github&logoColor=white" alt="turkce-usta-web.zip dosyasını indir"></a>
</p>

Web paketi ajan paketiyle aynı içeriktir; tek farkı `SKILL.md` dosyasındaki açıklamanın kısa tutulmasıdır. Sebebi şu: claude.ai'nin yardım sayfası ile geliştirici belgesi açıklama sınırında çelişiyor (200 ve 1024 karakter), kısa açıklama ikisini de karşılıyor. Dosyayı indirdikten sonra uygulamanızın adımına geçin.

<details open>
<summary><b>claude.ai</b></summary>

1. İndirdiğiniz zip dosyasını **açmayın**, olduğu gibi kullanacaksınız.
2. [claude.ai](https://claude.ai) adresine girin. Sol altta adınıza tıklayın, **Ayarlar**'ı seçin.
3. **Özelleştir** (Customize) bölümünde **Skills** sekmesini açın.
4. **+** (Ekle) düğmesine, ardından **Skill yükle** seçeneğine tıklayın ve `turkce-usta-web.zip` dosyasını seçin.
5. Listede Türkçe Usta'nın anahtarının **açık** olduğunu görün.
6. Yeni bir sohbet açın ve şunu yazın: `/turkce-usta düzelt: Bu özellik kullanıcılara önemli bir rol oynamaktadır.`

Olmuyorsa: **Ayarlar → Özellikler** bölümünde "Kod yürütme ve dosya oluşturma" açık olmalı. Team ve Enterprise hesaplarında skill yüklemeye yönetici izin vermiş olmalı. Menü adları sürüme göre biraz değişebilir.

</details>

<details>
<summary><b>ChatGPT</b></summary>

1. İndirdiğiniz zip dosyasını **açmayın**.
2. [chatgpt.com/skills](https://chatgpt.com/skills) adresine gidin (Eklentiler menüsünde **Beceriler** sekmesi).
3. Sağ üstte **Ekle**'ye, sonra **Bilgisayardan yükle**'ye tıklayın ve `turkce-usta-web.zip` dosyasını seçin.
4. "Beceri zaten mevcut" uyarısı çıkarsa **Var olanı değiştir**'i seçin; eski sürümü yenisiyle günceller.
5. Skill **Yüklü** listesinde görünmelidir. Sohbette "Bu e-postayı doğallaştır" gibi bir istek yeterli.

ChatGPT'de skill menüsü her hesap türünde ya da bölgede açık olmayabilir. Menüyü göremiyorsanız hesabınız bu özelliğe henüz açılmamış demektir.

</details>

<details>
<summary><b>Gemini (web)</b></summary>

1. İndirdiğiniz zip dosyasını **açın**; içinden `turkce-usta` adlı bir klasör çıkar. Gemini klasör yüklemesiyle en sorunsuz çalışır.
2. [gemini.google.com](https://gemini.google.com) adresinde sol menüden **Daha fazla → Özelleştir → Beceri** yolunu izleyin.
3. **Oluştur**'a, ardından **Yükle**'ye tıklayın ve `turkce-usta` klasörünü seçin.
4. Açılan düzenleme ekranında sağ üstteki **Oluştur** düğmesine basın.
5. Skill listede görünmüyorsa **Tümü** sekmesine bakın; bazen yükleme sonrası orada durur.

Gemini bir seferde yalnız bir skill alır. Güncellemek için listedeki skill'in **⋯ → Beceriyi değiştir** seçeneğini kullanın.

</details>

<a id="komut-satiri-ajanlari"></a>

### 💻 Komut satırı ajanları

Bu ajanlarda "kurmak", `turkce-usta` klasörünü doğru yere koymak demektir. Önce **ajan paketini** indirin:

<p>
  <a href="https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip"><img src="https://img.shields.io/badge/%C4%B0ndir-turkce--usta.zip-9A3B26?style=for-the-badge&logo=github&logoColor=white" alt="turkce-usta.zip dosyasını indir"></a>
</p>

| Ajan | Klasör | Not |
|---|---|---|
| **Claude Code** | `~/.claude/skills/turkce-usta/` | Uzun Türkçe metinde kendiliğinden devreye girer; `/turkce-usta` ile elle de çağrılır |
| **Codex**, ChatGPT masaüstü | `~/.agents/skills/turkce-usta/` | Eski `~/.codex/skills/` klasörü de okunuyor |
| **Antigravity** (uygulama, IDE, `agy`) | `~/.gemini/config/skills/turkce-usta/` | Ortak `~/.agents/skills/` klasörü de okunur |
| **Gemini CLI** | `gemini skills install https://github.com/yigityildiz0/turkce-usta` | Ya da `~/.gemini/skills/turkce-usta/` klasörüne açın |
| **DeepSeek Harness** | `~/.dsh/skills/turkce-usta/` | Belgeye göre destekleniyor, burada denenmedi |
| **Qwen Code** | `~/.qwen/skills/turkce-usta/` | Belgeye göre destekleniyor, burada denenmedi |
| **Kimi Code** | `~/.kimi-code/skills/turkce-usta/` | Belgeye göre destekleniyor, burada denenmedi |

<details open>
<summary><b>macOS ve Linux</b></summary>

Claude Code için (başka bir ajanda yalnız klasör yolunu değiştirin):

```bash
curl -L -o turkce-usta.zip https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip
mkdir -p ~/.claude/skills
unzip -o turkce-usta.zip -d ~/.claude/skills
```

</details>

<details>
<summary><b>Windows (PowerShell)</b></summary>

Windows'ta komutları yapıştırmak için PowerShell penceresine sağ tıklamanız yeter. Claude Code için:

```powershell
Invoke-WebRequest https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip -OutFile turkce-usta.zip
Expand-Archive turkce-usta.zip -DestinationPath "$HOME\.claude\skills" -Force
```

Codex için hedef klasör `"$HOME\.agents\skills"`, Antigravity için `"$HOME\.gemini\config\skills"` olur.

</details>

**Kurulduğunu nasıl anlarsınız?** Ajanı kapatıp yeniden açın. Ardından `~/.claude/skills/turkce-usta/SKILL.md` dosyasının var olduğunu görmelisiniz (klasör iç içe `turkce-usta/turkce-usta/` olmasın). Sonra ajana uzun bir Türkçe metin yazdırın ya da `/turkce-usta` yazın. Gemini CLI'da `/skills list` komutu da listeyi gösterir.

<a id="kullanim"></a>

## Nasıl kullanılır?

| Mod | Ne zaman | Ne döner |
|---|---|---|
| `yaz` | Yeni metin | Yalnız metin |
| `düzelt` (varsayılan) | Var olan ya da çevrilmiş metin | Temiz metin |
| `denetle` | "Nerede bozuk?" | Alıntılı bulgular: **K** kesin hata, **Y** olası yazım hatası, **Ç** çeviri ya da YZ izi, **Ü** üslup |
| `imla` | Yalnız yazım ve noktalama | Düzeltilmiş metin ve `Yanlış → Doğru → Kural` tablosu |

```text
/turkce-usta düzelt: Bu özellik, kullanıcıların verilerini daha etkili bir şekilde yönetmelerine olanak sağlamaktadır.
/turkce-usta yaz: Belediyeye yıkılan çocuk parkı duvarı için dilekçe. Ad, adres ve tarih yer tutucu olsun.
/turkce-usta imla: Sende yarınki toplantıya gelecekmisin?
```

Destekleyen uygulamalarda düz istek de yeter: "Bu e-postayı doğallaştır." Kısa sohbet yanıtında ve kodda devreye girmez.

<a id="nasil-calisir"></a>

## Nasıl çalışır?

`SKILL.md` dört adımdan oluşur: taslak, örüntü taraması, çeşitlendirme, yazım ve noktalama. E-posta, dilekçe, arayüz metni, çeviri, blog, ürün tanıtımı, akademik metin ve seslendirmede model yazmaya o türün rehberini açarak başlar. Öteki dosyalar yalnız gerekince okunur.

Üç şey her adımda sabittir: TDK yazımı, olgu kilidi ve sizin talimatınız. Olgu kilidinin sorusu kısadır: *Bunu bana kim söyledi?* Yanıtı yoksa söz metne girmez.

### Kurallar neye dayanıyor?

Yapı kurallarının bir bölümü ölçülmüş farklara dayanır. Oranlar, özelliğin görüldüğü metinlerin payıdır.

| Özellik | İnsan | Yapay zekâ | Kaynak |
|---|---:|---:|---|
| Cümle başı söylem belirteci (*öncelikle, ayrıca, sonuç olarak*) | %26 | %84 | [Kocagül 2026](https://doi.org/10.47777/cankujhss.1957142) |
| Noktalı virgül | %15 | %77 | aynı |
| *-arak* zinciri | %32 | %82 | aynı |
| Devrik cümle | %4,5 | %54 | aynı |
| Yüklemi düşmüş (eksiltili) cümle | %21 | %4 | aynı |
| Farklı deyim sayısı (147'şer metin) | 205 | 107 | [Bergin ve Atasoy 2026](https://doi.org/10.5281/zenodo.21986509) |

Bu yüzden beceri devrik cümleyi ve deyimi süs diye serpmez, anlam gerektirince kullanır. İlk çalışma tek konulu tartışma metinlerine, ikincisi tek bir modele (ChatGPT-4o mini) dayanır; sayılar yön gösterir, eşik değildir.

Yazım kuralları [TDK Yazım Kılavuzu](https://yazim.tdk.gov.tr/content)'ndan alınır. Ölçüme dayanmayan öneriler dosyalarda "gözlem" diye işaretlidir.

### Başvuru dosyaları

| Dosya | Ne zaman açılır |
|---|---|
| [14-eposta-hitap-ve-kapanis](references/14-eposta-hitap-ve-kapanis.md) | E-posta, mesaj, dilekçe |
| [10-arayuz-metni](references/10-arayuz-metni.md) | Düğme, hata, onay, boş durum, bildirim, ayar açıklaması |
| [15-tur-notlari](references/15-tur-notlari.md) | Blog, ürün tanıtımı, akademik paragraf, seslendirme |
| [16-ceviri](references/16-ceviri.md) | Türkçeye çeviri |
| [12-yz-oruntuleri](references/12-yz-oruntuleri.md) | Örüntü kataloğu ve güncelleme yöntemi |
| [08-yz-izleri-ve-olgu-kilidi](references/08-yz-izleri-ve-olgu-kilidi.md) | Çeviri izleri, olgu kilidi, denetim |
| [07-tdk-yazim-ve-noktalama](references/07-tdk-yazim-ve-noktalama.md) | Yazım ve noktalama |
| [09-sicil-ve-ornekler](references/09-sicil-ve-ornekler.md) | Kurumun resmî yazısı, hukuk dili, türler arası uyarlama |
| [06-seslendirme-ve-video-metni](references/06-seslendirme-ve-video-metni.md) | Video, podcast, seslendirme |
| [05-anlatim-duygu-ve-ritim](references/05-anlatim-duygu-ve-ritim.md) | Hikâye, anı, deneme |
| [13-dil-bagimsiz-ilkeler](references/13-dil-bagimsiz-ilkeler.md) | Rapor, kısa bildirim, sade dil |
| [01](references/01-cumle-ve-bilgi-yapisi.md) · [02](references/02-ekler-kipler-ve-ses-olaylari.md) · [03](references/03-baglaclar-ve-gecisler.md) · [04](references/04-soz-varligi-ve-cesitlilik.md) · [11](references/11-cumle-turleri.md) | Söz dizimi, ekler, bağlaçlar, söz varlığı, cümle türleri |

<a id="denetle"></a>

## `denetle.py` ön taraması

Yazım hatalarını bir kök sözlüğü ve ek çözümleyiciyle, metnin iskeletindeki yığılmaları düzenli ifadelerle arar. Python 3.9 ya da üstü yeter; ek paket, ağ erişimi ve ekran kartı (GPU) gerekmez. Ölçülen değerler (Windows 11, Python 3.14): 10.000 sözcük 0,7-0,9 saniye, kısa metin 0,3 saniyenin altında, bellek en çok 65 MB.

```bash
python scripts/denetle.py metin.md --sicil blog
```

[`docs/ornek-metin.txt`](docs/ornek-metin.txt) üzerindeki gerçek çıktıdan bir bölüm:

```text
blog | 67 kelime | 8 cümle | 10 bulgu | tarandı: yazım (kök sözlüğü ve ek çözümleme), noktalama ve üslup kalıpları
1:1 [Ç] kalıp-açılış  Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru. → "Günümüzün hızla değişen dünyasında"
1:124 [Ç] kalıp  Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru. → "sadece bireyleri güçlendirmekle kalmaz, aynı zamanda"
1:342 [Ç] kalıp-fiil  67 kelimede 3 kalıp fiil ya da bağ var (rol oynamak, olanak sağlamak, aynı zamanda...). Asıl fiili yaz. → "katkı sağlamaktadır"
1:363 [Ç] söylem-açılışı  8 cümlenin 5 tanesi bir geçiş sözüyle açılıyor. Bağ sıradan anlaşılıyorsa sil ya da «de» ile, ekle kur. → "Bununla birlikte"
1:248 [Ü] makta-yığılması  8 cümlenin 5 tanesinde «-maktadır» veya «-mektedir» var. → "oynamaktadır"
...
```

| Seçenek | Değer |
|---|---|
| `--sicil` | `sohbet` (varsayılan), `blog`, `teknik`, `kurumsal`, `resmi`, `akademik`, `edebi`, `ux`, `seslendirme`, `sosyal` |
| `--json` | Makinenin okuyacağı rapor |
| `--duzelt` | Tek karşılığı olan kesin hataları düzeltip metni standart çıktıya yazar; kod, alıntı, satır sonu ve dosyanın kendisi değişmez |
| `--sozluk terimler.txt` | Kendi terimleriniz (satır başına bir gövde); ekli biçimleri de tanınır, olası hata sayılmaz |
| Çıkış kodu | `0` kesin hata yok · `1` kesin yazım hatası var · `2` girdi hatası |

Bulgu ipucudur. Betik bir metni kimin yazdığını söylemez. Testler: `python -m unittest discover -s testler -p "*_test.py"`

### Yazım denetimi nasıl çalışır, neyi göremez?

Sözlükte yaklaşık 32.000 giriş vardır. Betik her sözcüğü bir köke ve Türkçede kurulabilen bir ek dizisine ayırmayı dener: ünlü uyumu, yumuşama (*kitabı*), ünlü düşmesi (*ağzı*), ikizleşme (*hakkı*), daralma (*başlıyor*) ve uyuma girmeyen alıntılar (*saati*) hesaba katılır.

| Düzey | Anlamı | Örnek |
|---|---|---|
| **K** | Kesin yazım hatası; çıkış kodu `1` | *herkezin, herşeyde, gelicem, gelirmisin, Ankaraya, Bende geleceğim* |
| **Y** | Olası hata: sözcük çözümlenemedi; en çok üç öneri, çıkış kodunu değiştirmez | *ogretmen → öğretmen, sürecinide → sürecini de* |

Göremedikleri:

- **Anlam ve bağlam.** Yanlış seçilmiş ama sözlükte bulunan sözcük (*yalnız* yerine *yalın*) hata görünmez.
- **Bağlama bağlı ayrı yazım.** Ayrı yazılacak *de, da, ki* çoğu zaman geçerli bir biçim üretir (*okulda* gibi); yalnız belirgin durumlar yakalanır.
- **Özel adlar ve terimler.** Cümle ortasında büyük harfle yazılan sözcük sözlükte aranmaz. Yakın bir yazımı olmayan sözcük (çoğu terim ve yabancı ad) bulgu yapılmaz; raporun sonunda ayrıca sayılır.
- **Cümle yapısı.** Özne-yüklem uyumu ve anlatım bozukluğu denetlenmez.

Bu yüzden **0 bulgu, metnin temiz olduğu anlamına gelmez.** Sınamada elle derlenmiş 206 hatalı biçimin 201'i yakalandı; listeyi kuralları yazan hazırladığı için gerçek metindeki oran daha düşük olabilir.

Kök sözlüğü [Zemberek-NLP](https://github.com/ahmetaa/zemberek-nlp) sözlüklerinden türetilmiştir (Apache-2.0, Copyright 2018 Ahmet A. Akın, Mehmet D. Akın; bkz. [`scripts/sozluk/LISANS`](scripts/sozluk/LISANS)). Yeniden üretmek için: `python -I scripts/sozluk_uret.py <Zemberek tr klasörü>`.

<a id="deney"></a>

## Deney

**5.0, 4.3'ten iyi mi?** Aynı görevi iki sürüm de yazdı. Yargıç hangi metnin hangi sürümden çıktığını bilmiyordu. Her çifti iki kez, metinlerin yeri değiştirilerek okudu; iki okumada karar değiştiyse çift eşit sayıldı.

| Küme | Görev | Çift | 5.0 | 4.3 | Eşit |
|---|---:|---:|---:|---:|---:|
| 1. küme (5.0 adayı) | 8 | 32 | **16** | 10 | 6 |
| 2. küme (5.0 adayı) | 8 | 32 | **16** | 11 | 5 |
| 3. küme (yayımlanan 5.0) | 6 | 6 | **4** | 1 | 1 |

İlk iki kümede türlere göre dağılım:

| Tür | 5.0 adayı | 4.3 | Eşit |
|---|---:|---:|---:|
| Dilekçe | **8** | 0 | 0 |
| E-posta | **5** | 2 | 1 |
| Akademik paragraf | **5** | 2 | 1 |
| Blog | **4** | 1 | 3 |
| Seslendirme | 3 | 2 | 3 |
| Ürün tanıtımı | 3 | 3 | 2 |
| İngilizceden çeviri | 3 | **5** | 0 |
| Arayüz metni | 1 | **6** | 1 |

**Nerede kaybetti?** Aday sürüm bir ürün metninde başlıklara verilmemiş kullanım yerleri yazdı ve yargıç bunu uydurma saydı. Hata iletisinde iki anlama gelen bir cümle kurdu. Bir çeviride de samimi metni kuruttu, dört çiftin dördünü 4.3 aldı. Bu yüzden aday yayımlanmadı; buna yol açan kurallar düzeltildi ve yayımlanan sürüm ayrı bir kümede, zayıf kalınan işlere benzer altı görevle yeniden sınandı.

**Ne kadar güvenilir?** Fark küçük. İlk iki kümede 32'ye 21'lik üstünlük rastlantıyla da çıkabilir (işaret testi, p = 0,17); üstelik aynı görev dört kez yazıldığı için çiftler birbirinden bağımsız değil. Metinleri yalnız Claude Opus ve Sonnet yazdı, okuyan da insan değil yapay zekâydı: ilk iki kümede Claude Opus, üçüncüde başka bir aileden GPT-6.2 Sol. Üçüncü küme altı görev ve tek koşudur, yalnız yön gösterir. Başka modelde sonuç değişebilir. Aynı düzenekte iki eski 5.0 taslağı 4.3'ü geçemediği için elendi.

Görevler, bütün metinler, yargıç kararları ve yöntem: [docs/deney/5.0](docs/deney/5.0).

<details>
<summary><b>Beceri hiç yokken ne oluyor? (4.2 ölçümü)</b></summary>

8 görev, 3 model yapılandırması, 24 çift metin; kör yargıç hangi metnin beceriyle yazıldığını bilmiyordu.

| Ölçüt | Beceri açık | Beceri kapalı | Eşit |
|---|---:|---:|---:|
| Daha az yapay zekâ izi | **12** | 1 | 11 |
| Daha doğal | **15** | 6 | 3 |
| Genel tercih | **15** | 9 | 0 |
| Olgulara daha sadık | 0 | **3** | 21 |

Tek koşuluk bir ön deneydir, 5.0 için yinelenmedi. Beceri açıkken olgu sadakati biraz düştü: Kaynak "hafta sonları hizmet verilmektedir" derken metin "salon hafta sonları açık" diye küçük bir yorum kattı. Düzeltme görevlerinde çıktıyı kaynakla yan yana okuyun. Ham çıktılar: [docs/deney](docs/deney).

</details>

## Kendi kataloğunuzu büyütün

Bir metin yapay duruyorsa ajana söyleyin. Örüntüyü önce [12 numaralı dosyanın](references/12-yz-oruntuleri.md#5-bu-dosya-nasıl-güncellenir) "Yeni gözlemler" bölümüne yazar, ikinci metinde de görürse tabloya taşır, yakalanabiliyorsa betiğe ekler.

## 5.2'de ne değişti?

- **Çelişen kurallar tek karara bağlandı:** *ama* ve *fakat* önünde virgül, sıralı cümlede noktalı virgül, düğmede hitap, isteğin metindeki yeri.
- **Devrik cümle artık çeşitlendirmenin ilk çaresi değil.** Yalnız vurgu ya da ses gerektirdiğinde seçilir.
- **Olgu kilidiyle çelişen iki kural yumuşatıldı:** çıkış yolu ve okura etki, yalnız kaynakta varsa yazılır.
- **Yazım ve örnek düzeltmeleri** yapıldı; "Türkçeleştir", "doğallaştır" ve "imla" istekleri beceriyi yine çağırıyor.

5.2 için kör deneme yapılmadı; [deney](#deney) sonuçları 5.0'a aittir.

<details>
<summary><b>5.1 ve 5.0 değişiklikleri</b></summary>

### 5.1

Yazım denetimi elle yazılmış sözcük listesinin yanına kök sözlüğü ve ek çözümleme aldı; `Y` (olası hata) düzeyi, öneriler, `--duzelt` ve `--sozluk` eklendi. Ayrıntı: [CHANGELOG.md](CHANGELOG.md).

### 5.0

- **Olgu kilidi sıkılaştı.** Verilmemiş kullanım yeri, öneri, uyarı ve yarar da ek olgu sayılıyor.
- **Üç yeni rehber geldi:** arayüz metni, çeviri ve dört tür için (blog, ürün, akademik, seslendirme) kuru ile akan örnekler.
- **Dilekçe ve e-posta rehberi büyüdü:** isteğin yeri, sıra ve tam örnek eklendi.
- **Örüntü kataloğuna** kendi sorup kendi yanıtlama, haberi duyuran cümle, ders veren kapanış, boş sınırlılık duyurusu ve noktalı virgülle bağlama girdi.
- **Noktalama dosyası** yazım dosyasıyla birleşti.
- **`denetle.py`** metnin iskeletini de tarıyor: söylem açılışı, noktalı virgül, *-arak* yoğunluğu, kalıp fiil, eşit paragraf, haberi duyuran cümle, art arda soru-cevap.

</details>

Bütün sürümler: [CHANGELOG.md](CHANGELOG.md).

## Sık sorulanlar

**Bir metni yapay zekânın yazıp yazmadığını söyler mi?** Hayır. Bulgular düzeltme ipucudur, kanıt değildir.

**Metne bilgi ekler mi?** Eklememesi için kural var: Eksik veri yerine `[somut veri: ...]` bırakır. Yine de çıktıyı kaynakla karşılaştırın.

**Yabancı kökenli kelimeleri değiştirir mi?** *Sistem*, *detay* gibi yaşayan kelimelere dokunmaz.

**Akademik metni sohbete çevirir mi?** Hayır. Akademik ve resmî metinde ölçülü edilgen ve *-dır* kalır.

**Python gerekli mi?** Yalnız `denetle.py` için (3.9 ya da üstü, ek paket yok). Becerinin kendisi düz metindir.

## Sorun giderme

<details>
<summary><b>Skill Claude Code'da devreye girmiyor</b></summary>

`~/.claude/skills/turkce-usta/SKILL.md` yolunun var olduğunu denetleyin (iç içe `turkce-usta/turkce-usta/` olmasın). Claude Code'u yeniden başlatın. Kısa sohbet yanıtı ve kod tasarım gereği kapsam dışıdır; zorlamak için `/turkce-usta` yazın.

</details>

<details>
<summary><b>ChatGPT yüklemeyi kabul etmiyor ya da "oturumda kullanılamıyor" diyor</b></summary>

Web paketini (`turkce-usta-web.zip`) kullanın; ajan paketi değil. Zip'i açmadan yükleyin. Paket, dosya izinleri okunabilir olacak biçimde hazırlanır; yine de olmuyorsa Skills sayfasındaki durum rozetine bakın (inceleme ya da engel uyarısı orada görünür).

</details>

<details>
<summary><b>Gemini (web) yüklediğim skill'i listede göstermiyor</b></summary>

**Tümü** sekmesine bakın. Gemini, klasörü yüklediğinizde bazen skill'i orada tutar; **Beceriyi değiştir** ile aynı klasörü yeniden yüklemek onu yeniden etkinleştirir.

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

Kullanıcının sınırı üslup kurallarından önce gelir; sınırı istekte açıkça yineleyin ("en çok 120 kelime" gibi).

</details>

## Güncelleme

Yapay zekâ asistanına **"güncelle"** demek yeterli: indirilen klasördeki [GUNCELLEME.md](GUNCELLEME.md) ona depoyu, kurulu sürümü ve güvenli adımları söyler.

## Kaldırma

<details>
<summary><b>Skill'i her platformdan kaldırmak</b></summary>

`turkce-usta` klasörünü açtığınız yerden silin, ardından ajanı yeniden başlatın:

| Platform | Kaldırılacak |
|---|---|
| Claude Code | `~/.claude/skills/turkce-usta/` |
| Codex, ChatGPT masaüstü | `~/.agents/skills/turkce-usta/` (ya da `~/.codex/skills/turkce-usta/`) |
| Antigravity | `~/.gemini/config/skills/turkce-usta/` |
| Gemini CLI | `gemini skills uninstall turkce-usta` ya da `~/.gemini/skills/turkce-usta/` klasörünü silin |
| claude.ai, ChatGPT, Gemini (web) | Yüklediğiniz ayar sayfasındaki Skills listesinden kaldırın |

Claude Code için macOS ve Linux:

```bash
rm -rf ~/.claude/skills/turkce-usta
```

Windows (PowerShell):

```powershell
Remove-Item -Recurse -Force "$HOME\.claude\skills\turkce-usta"
```

</details>

## Gizlilik

Beceri düz metinden ve çevrim dışı tek bir Python betiğinden oluşur; ağ isteği yapmaz, veri toplamaz. Metninizin nereden geçtiği kullandığınız uygulamaya bağlıdır.

## Benzer projeler

[turkish-anti-ai-skill](https://github.com/yucezerey/turkish-anti-ai-skill) · [turkce-humanizer](https://github.com/bushrabeg/turkce-humanizer) · turkish-humanizer (deligoez, artık yayında değil)

## Lisans

[MIT](LICENSE)
