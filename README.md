<p align="center">
  <img src="docs/kapak.png" alt="Türkçe Usta kapağı: ç, ğ, ı, ö, ş ve ü harfleri" width="100%">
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

Yapay zekâ Türkçe yazar ama hep aynı kalıpla yazar: cümleler aynı boyda, bağlaçlar hep *ve*, *ama*, *çünkü*, metin baştan sona aynı tonda. Okuyan kişi bunu hemen sezer. Türkçe Usta, modele yasak bir kelime listesi vermez; Türkçenin cümle türlerini, bağlaçlarını ve yazım kurallarını masaya koyar. Model de her cümlede o an en iyi iş göreni seçer.

```mermaid
flowchart LR
    A["Siz:<br/>'Bu e-postayı doğallaştır'"] --> B["Yapay zekâ<br/>Türkçe Usta'yı açar"]
    B --> C["4 adım:<br/>taslak, tarama,<br/>çeşitlendirme, yazım"]
    C --> D["Temiz, doğal<br/>Türkçe metin"]
```

Kısacası: metni siz ya da yapay zekâ yazar, Türkçe Usta metni okunur ve doğal hâle getirir. Anlam, sayılar ve kaynaklar yerinde kalır.

### Hangi yoldan gitmek istersiniz?

| Durumunuz | Gidilecek yer |
|---|---|
| 🤖 **"Yapay zekâm kursun, ben uğraşmayayım."** | [Yapay zekâya kurdurun](#yapay-zekaya-kurdur) |
| 🌐 **claude.ai, ChatGPT ya da Gemini (web) kullanıyorum** | [Web uygulamaları için kurulum](#web-uygulamalari) |
| 💻 **Claude Code, Codex, Antigravity, Gemini CLI ya da başka bir komut satırı ajanı kullanıyorum** | [Komut satırı ajanları için kurulum](#komut-satiri-ajanlari) |
| 👀 **Önce ne yaptığını görmek istiyorum** | [Önce ve sonra](#once-sonra) |
| 🔬 **İçinde neler dönüyor?** | [Nasıl çalışır](#nasil-calisir) |
| 📊 **Gerçekten işe yarıyor mu?** | [Deney sonuçları](#deney) |

<a id="once-sonra"></a>

## Önce ve sonra

Aynı iş, aynı model. Birinde Türkçe Usta yok, ötekinde var. Gerçek çalıştırmalar: görev metinleri, ham çıktılar ve ölçüm betiği [docs/deney](docs/deney) klasöründe duruyor.

### Örnek 1: yapay kokan bir metni düzeltmek

Görev, aşağıdaki metni "doğal ve akıcı Türkçeye çevir; içerik ve olgular değişmesin" talimatıyla düzeltmek (model: `gpt-6.3-astra`, düşük efor).

> **Kaynak metin.** Günümüzün hızla değişen dünyasında, kütüphaneler toplum hayatında kritik bir rol oynamaktadır. Bu bağlamda, belediye kütüphanesi 12 Mart'ta yeni bir okuma salonu açmıştır. Salon 80 kişilik kapasiteye sahiptir. Ayrıca hafta sonları sabah 09.00'dan akşam 18.00'e kadar hizmet verilmektedir. Sonuç olarak, bu gelişmenin okuma alışkanlığını artırması beklenmektedir.

| Skill kapalı | Skill açık |
|---|---|
| Hızla değişen günümüz dünyasında kütüphaneler toplum hayatında önemli bir yer tutuyor. Belediye kütüphanesi 12 Mart’ta 80 kişilik yeni bir okuma salonu açtı. Hafta sonları da 09.00-18.00 saatleri arasında hizmet veriliyor. Yeni salonun okuma alışkanlığını yaygınlaştırması bekleniyor. | Günümüzde dünya hızla değişirken kütüphaneler toplum yaşamında önemli bir yer tutuyor. Belediye kütüphanesi 12 Mart’ta 80 kişilik yeni bir okuma salonu açtı. Hafta sonları da 09.00 ile 18.00 arasında hizmet veriliyor. Yeni salonun açılmasıyla okuma alışkanlığının yaygınlaşması bekleniyor. |

**Ne oldu?** İkisi de "bu bağlamda", "kritik bir rol" ve "sonuç olarak" kalıplarını attı, beş olgunun hepsini korudu. Kör yargıç skill'li sürümü tercih etti: "09.00 ile 18.00 arasında" ifadesi daha temiz ve akıcı. Fark küçük; bu görevde ham model zaten iyi iş çıkardı.

### Örnek 2: sohbet yanıtı

Görev: "Dizüstü bilgisayarımın şarjı çok çabuk bitiyor, ne yapmalıyım?" sorusuna yaklaşık 100 kelimelik sohbet yanıtı (model: `gpt-6.3-astra`, düşük efor).

| Skill kapalı (95 kelime) | Skill açık (89 kelime) |
|---|---|
| Önce hangi uygulamaların pili en çok tükettiğine bak. Windows kullanıyorsan Ayarlar → Sistem → Güç ve pil → Pil kullanımı bölümünden bunu görebilirsin. Arka planda çalışmasına gerek olmayan uygulamaları kapat. Şarjın daha uzun süre dayanması için şunları da deneyebilirsin: *[dört maddelik liste: ekran parlaklığı, pil tasarrufu modu, klavye aydınlatması, ekran kapanma süresi]* Bilgisayarın eskiden aynı kullanımda çok daha uzun süre dayanıyorsa pilin kapasitesi azalmış olabilir. Pil sağlığını kontrol etmekte fayda var. Bilgisayarının marka ve modelini, kaç yıllık olduğunu ve tam şarjla yaklaşık kaç saat kullanabildiğini yazarsan sorunun kaynağını daha kolay belirleyebiliriz. | Önce hangi uygulamaların pili en çok tükettiğine bak. Windows kullanıyorsan Ayarlar → Sistem → Güç ve pil → Pil kullanımı bölümünde bunu görebilirsin. Arka planda çalışan ve pek kullanmadığın uygulamaları kapat. Ekran parlaklığını biraz düşürüp pil tasarrufu modunu açmayı dene. Ekranın yenileme hızı 120 veya 144 Hz ise şarjdayken 60 Hz’e indirmek de pil süresini uzatabilir. Bilgisayarın birkaç yıllıksa pilin kapasitesi azalmış olabilir. Bunu anlamak için Windows’ta Komut İstemi’ni açıp `powercfg /batteryreport` yaz. Oluşan raporda tam şarj kapasitesini (Full Charge Capacity) tasarım kapasitesiyle (Design Capacity) karşılaştır. Arada büyük bir fark varsa pili değiştirmeyi düşünebilirsin. |

**Ne oldu?** Skill'li yanıt madde listesi yerine akan bir metin kurdu, genel öğüt yerine somut bir komut verdi. Kör yargıç bu çiftte de skill'li yanıtı seçti ("somut, akıcı; öteki madde listesi ve genel geçer kapanış sorusuyla kalıplı").

### Örnek 3: skill'in kaybettiği bir çift

Aynı düzeltme görevi, bu kez `gpt-6.2-sol` (orta efor). Kaynak metin yukarıdakiyle aynı.

| Skill kapalı | Skill açık |
|---|---|
| … Belediye kütüphanesi 12 Mart’ta 80 kişilik yeni bir okuma salonu açtı. **Hafta sonları 09.00 ile 18.00 arasında hizmet veriliyor.** Bu gelişmenin okuma alışkanlığını artırması bekleniyor. | … Belediye kütüphanesi 12 Mart’ta 80 kişilik yeni bir okuma salonu açtı. **Salon hafta sonları 09.00’dan 18.00’e kadar açık.** Yeni salonun okuma alışkanlığını artırması bekleniyor. |

**Ne oldu?** Kaynak metin saat bilgisini öznesiz veriyor ("hizmet verilmektedir"). Skill'li sürüm bunu "salon … açık" diye bağladı, yani küçük bir yorum kattı. Kör yargıç kaynağa daha sadık olduğu için skill'siz sürümü seçti. Skill'in olgu kilidi tam bu tür kaymayı yasaklıyor; model yine de kaçırdı. Aynı kayma `gpt-6.2-sol` yüksek eforda da göründü; sadakat satırındaki üçüncü çift ise bir dilekçedeki adres yerleşimiyle ilgili.

Ölçüm sonuçları ve sınırları bir sonraki bölümde.

Elle yazılmış başvuru örnekleri de [aşağıda](#elle-yazilmis-ornekler) açılır bölümde duruyor.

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

Skill dört kipte çalışır. Kip belirtmezseniz `düzelt` çalışır.

| Kip | Ne zaman | Ne döner |
|---|---|---|
| `yaz` | Sıfırdan yeni bir metin | Yalnız metin; ön söz ve kapanış yorumu yok |
| `düzelt` (varsayılan, "Türkçeleştir") | Var olan ya da çevrilmiş bir metin | Temiz metin; istemedikçe açıklama yok |
| `denetle` | "Nerede bozuk?" sorusu | Alıntılı bulgu listesi: **K** kesin hata, **Ç** çeviri ya da YZ izi, **Ü** üslup önerisi |
| `imla` | Yazım ve noktalama sorusu | Düzeltilmiş metin ve `Yanlış → Doğru → Kural` tablosu |

```text
/turkce-usta düzelt: Bu yeni özellik, kullanıcıların kendi verilerini daha etkili bir şekilde yönetmelerine olanak sağlayarak önemli bir rol oynamaktadır.
```

```text
/turkce-usta yaz: Belediyeye sokak lambası arızası için resmî bir dilekçe. Ad, adres ve tarih yer tutucu olsun.
```

```text
/turkce-usta imla: Sende yarınki toplantıya gelecekmisin?
```

Kendiliğinden devreye giren uygulamalarda düz bir istek de yeter: "Bu e-postayı doğallaştır." Kısa sohbet yanıtlarında, kodda ve kod yorumunda skill devreye girmez; zorlamak için `/turkce-usta` yazın.

<a id="nasil-calisir"></a>

## Nasıl çalışır?

Burası biraz daha teknik. İsterseniz atlayıp [deney sonuçlarına](#deney) geçebilirsiniz.

### Fikir: kısıt değil envanter

Skill'in dayandığı gözlem şu: Türkçe yapay zekâ metnini ele veren şey çoğu zaman kelimeler değil, tekdüzeliktir. Cümlelerin hepsi özne, nesne, yüklem sırasıyla kurulur; ilişkiler hep *ve*, *ama*, *çünkü* ile bağlanır; boylar birbirine yakındır. İngilizce "humanizer" araçları *delve* ya da *crucial* gibi kelimeleri arar, Türkçede bunların karşılığı olmadığı için bu sorunu görmezler.

Bu gözlem bağımsız bir kaynakla kesinleştirilmedi. Skill'in kataloğu da bunu saklamaz: her örüntü bir kanıt etiketi taşır (bağımsız çalışma, topluluk rehberi, ticari satıcı ya da ölçülmemiş gözlem).

Bu yüzden 4. sürümden beri skill modele yasak liste vermez. *Lakin*, *zira*, *hâlbuki*, *gelgelelim* dâhil her kelime serbesttir. Seçimin ölçütü tek: Seçilen biçim o cümlede en iyi işi görüyor mu?

| | Yasak listesi (tipik humanizer) | Envanter (Türkçe Usta) |
|---|---|---|
| Modele verilen | Kaçınılacak kelime ve kalıplar | Cümle türleri, bağlayıcılar, ekler, noktalama kuralları ve Türkçe YZ örüntü kataloğu |
| Nadir bağlaçlar | Çoğu zaman yasak ya da bütçeli | Serbest; yalnız aynı bağlayıcının yakın tekrarı bildirilir |
| Seçimin ölçütü | "Listede var mı?" | "Bu biçim o cümlede en iyi işi görüyor mu?" |

### Dört adım

```mermaid
flowchart TD
    A["İstek"] --> B{"Uzun ya da başkasına<br/>gidecek Türkçe metin mi?"}
    B -- "Hayır: kısa sohbet yanıtı,<br/>kod ya da kod yorumu" --> Z["Skill gerekmez"]
    B -- "Evet ya da kullanıcı<br/>'Türkçeleştir', 'düzelt', 'imla' dedi<br/>veya /turkce-usta yazdı" --> M["Kipi seç:<br/>yaz, düzelt, denetle, imla"]
    M --> S1["Adım 1 · Taslak<br/>okur, mecra, sicil, hitap"]
    S1 --> S2["Adım 2 · Örüntü taraması<br/>12 numaralı katalog<br/>ve isteğe bağlı denetle.py"]
    S2 --> S3["Adım 3 · Çeşitlendirme<br/>cümle türü, bağlayıcı,<br/>ek, ritim"]
    S3 --> S4["Adım 4 · Noktalama ve TDK"]
    S4 --> L{"Olgu kilidi:<br/>her olgu, sayı ve<br/>atıf yerinde mi?"}
    L -- "Hayır" --> S3
    L -- "Evet" --> R["Bir kez sesli okur gibi oku"]
    R --> O["Çıktı: moda göre yalnız metin<br/>ya da bulgu listesi"]
```

- Skill'in açıklaması, uzun ya da başkasına gidecek Türkçe metinde istenmese de kullanılmasını söyler.
- Düzeltmede 1. adımın taslağı kaynak metindir.
- 2. adımın bulguları ipucudur, hüküm değildir.

<details>
<summary><b>Değişmez üç kural ve varsayılan yazı tercihleri</b></summary>

Yaratıcılık serbesttir. Şu üçü serbest değildir, çünkü bozulduklarında metin yanlış olur:

| Değişmez | Anlamı |
|---|---|
| TDK yazım ve dil bilgisi | Ek uyumu, özne-yüklem uyumu, anlatım bozukluğu, yazım ve noktalama |
| Olgu kilidi | Olgu, sayı, atıf, kesinlik derecesi (*muhtemelen*, *kesinlikle*) ve neden-sonuç sırası kaynaktaki gibi kalır |
| Kullanıcının talimatı ve sesi | Verilen sınıra uyulur; kullanıcının cümle boyu, hitabı ve kelime düzeyi benimsenir |

Kullanıcı kendi tercihini vermediyse geçerli olan varsayılanlar:

- Yüklem varsayılan olarak sondadır; devrik cümle vurgu ya da ses için bilinçli seçilir.
- Kısa ve net cümle ağırlıklıdır, ama boylar karışıktır. Edilgen çatı ve *-mektedir* yığılmaz.
- Çeviri kokan kalıp, boş giriş ve özet kapanış yoktur. Asıl istek başa gelir.
- Akademik metin, sunum, klinik metin ve resmî yazışmada emoji kullanılmaz.

</details>

### Komşu cümleye bakmak

Tekdüzelik tek bir cümlede görünmez; cümleler yan yana gelince ortaya çıkar. Bu yüzden skill her cümleye önceki ve sonraki cümleyle birlikte bakar. `denetle.py` betiği aynı mantığı sayılarla uygular:

| Neye bakar | Ne zaman bildirir | Bulgu adı |
|---|---|---|
| Üst üste gelen cümle başları | Üç cümle aynı kelimeyle açılıyorsa | `cümle-açılışı` |
| Cümle boyları | En az altı cümlede boylar birbirine çok yakınsa (değişkenlik %30'un altında) | `tekdüze-boy` |
| Aynı bağlayıcının sıklığı | Bağlayıcı, metin uzunluğuna göre bulunan eşikten çok geçiyorsa | `geçiş-tekrarı` |
| Paragraf açılışları | Üç paragraf art arda geçiş sözüyle (*ancak*, *ayrıca*, *öte yandan*...) başlıyorsa | `paragraf-geçişi` |
| Aynı sözcüğün gövdesi | Üç cümlelik bir pencerede aynı gövdeden üç kullanım varsa | `içerik-tekrarı` |
| Yüklem eki | En az iki cümlede ve cümlelerin en az yarısında *-maktadır* ya da *-mektedir* varsa (akademik, resmî, kurumsal ve teknik sicilde en az üç cümlede) | `makta-yığılması` |
| Zarf-fiil zinciri | Bir cümlede üç *-arak* ya da *-erek* varsa | `ulaç-yığılması` |

Gövde bulma, her kelimeden hâl, iyelik ve çokluk ekini en çok birer kez soyar; fiilde kip ekini ayrı dener. Yani *sistem*, *sistemin* ve *sistemi* aynı gövdeden sayılır. Özel adlar ve *ve*, *ile*, *için* gibi durak sözcükler hesaba girmez.

<details open>
<summary><b>Gerçek çalıştırma: cümle başları, boy ve bağlayıcı</b></summary>

Metin (altı cümle, tek paragraf):

> Kütüphane yeni salonu açtı. Kütüphane çocuklar için okuma saatleri düzenliyor. Kütüphane hafta sonu da hizmet veriyor. Ancak salon henüz tam dolmadı. Ancak okuma saatlerine katılım artıyor. Ancak hafta sonu mesaisi ek personel gerektiriyor.

```text
blog | 33 kelime | 6 cümle | 4 bulgu
1:1 [Ç] tekdüze-boy  6 cümlenin boyu birbirine çok yakın (ortalama 6 kelime, değişkenlik %17). Kısa ve uzun cümleyi karıştır.
1:80 [Ü] cümle-açılışı  Üç cümle aynı kelimeyle açılıyor. Bilinçli tekrarsa koru. → "Kütüphane"
1:191 [Ü] cümle-açılışı  Üç cümle aynı kelimeyle açılıyor. Bilinçli tekrarsa koru. → "Ancak"
1:191 [Ü] geçiş-tekrarı  «ancak» 3 kez kullanılmış. İlişkinin türünü adlandıran başka bir bağlayıcı, ek ya da cümle türü dene.
```

Aynı bilgiler, çeşitlendirilmiş hâliyle (bu hâl elle yazıldı; betik denetiminden geçirildi):

> Kütüphane yeni salonunu açtı. Salon henüz tam dolmadı; buna karşılık çocuklar için düzenlenen okuma saatlerine katılım artıyor. Hafta sonu da hizmet veren kütüphane, ne var ki bu mesai için ek personel istiyor.

```text
blog | 32 kelime | 3 cümle | 0 bulgu
```

Neler değişti? Bilgiler korundu; ama üç yalın cümle tek ritimde ilerlemek yerine kısa, uzun, uzun diye açıldı. *Ancak* üç kez tekrarlanmak yerine *buna karşılık* ve *ne var ki* oldu; ilkini bir noktalı virgül taşıyor.

</details>

<details>
<summary><b>Gerçek çalıştırma: aynı gövdenin tekrarı</b></summary>

> Yeni sistem hızlı çalışıyor. Sistemin kurulumu da kolay. Kurulum sistemi bozmuyor.

```text
blog | 11 kelime | 3 cümle | 1 bulgu
1:66 [Ü] içerik-tekrarı  Üç cümlede «sistem» gövdesine yakın 3 kullanım var. Terim veya bilinçli tekrarsa koru. → "sistemi"
```

Bir terim gerçekten terimse, yani metin boyunca aynı kalması gereken bir sözcükse bulgu görmezden gelinir. Değilse şöyle toparlanır:

> Yeni sistem hızlı çalışıyor, kurulumu da kolay. Üstelik kurulum, mevcut düzene zarar vermiyor.

```text
blog | 13 kelime | 2 cümle | 0 bulgu
```

</details>

### Cümle ve bağlaç envanteri

Skill'in elindeki malzeme iki büyük başvuru dosyasında durur. İkisi de TDK Yazım Kılavuzu ve dil bilgisi kaynaklarına dayanır; kaynaklar dosyaların sonunda listelidir.

```mermaid
mindmap
  root((Cümle türleri))
    Yükleme göre
      Fiil cümlesi
      İsim cümlesi
    Dizilişe göre
      Kurallı
      Devrik
      Eksiltili
    Anlama göre
      Olumlu ve olumsuz
      Soru ve sözde soru
      Ünlem
      Emir, istek, şart, gereklilik
    Yapıya göre
      Basit
      Birleşik
      Sıralı
      Bağlı
      Karma
```

Bağlaçlar da ilişkinin türüne göre gruplanır: karşıtlık, neden, sonuç, ekleme, seçenek, koşul, zaman, açıklama, örnekleme ve vurgu. Karşıtlık için bile tek bir *ama* yoktur; *oysa*, *ne var ki*, *hâlbuki* ve *lakin* ayrı nüanslar taşır. Ayrıntılar [11-cumle-turleri.md](references/11-cumle-turleri.md) ve [03-baglaclar-ve-gecisler.md](references/03-baglaclar-ve-gecisler.md) dosyalarında.

### Başvuru dosyaları

Model yalnız işin gerektirdiği dosyayı açar; bütün klasörü bağlamına yüklemez.

```mermaid
flowchart LR
    SK["SKILL.md<br/>4 adımlı akış"]
    SK --> P["Örüntü taraması"]
    SK --> V["Çeşitlendirme"]
    SK --> T["Noktalama ve TDK"]
    SK --> X["Bağlam"]
    P --> R12["12 YZ örüntü kataloğu"]
    P --> R08["08 Çeviri izleri<br/>ve olgu kilidi"]
    P --> R13["13 Dilden bağımsız<br/>ilkeler"]
    X --> R14["14 E-posta hitap<br/>ve kapanış"]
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

<details>
<summary><b>14 başvuru dosyası ve hangisinin ne zaman açıldığı</b></summary>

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
| [13-dil-bagimsiz-ilkeler.md](references/13-dil-bagimsiz-ilkeler.md) | Karar önce yapısı, kısa bildirim biçimi, sade dil sınamaları, okunabilirlik |
| [14-eposta-hitap-ve-kapanis.md](references/14-eposta-hitap-ve-kapanis.md) | E-posta, mesaj ya da dilekçede alıcıya göre hitap, sicil ve kapanış seçimi |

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

<a id="deney"></a>

## Deney sonuçları: gerçekten işe yarıyor mu?

Kısa cevap: **skill yapay zekâ izini belirgin biçimde azalttı ve genel tercihte küçük bir üstünlük sağladı; olgu sadakatinde ise küçük bir kayıp gördük.** Bu, tek koşulluk bir ön deneydir. Sonuçlar yön gösterir, kanıt değildir.

### Nasıl yapıldı?

```mermaid
flowchart LR
    G["8 yazı görevi<br/>sohbet, şiir, hikâye, blog,<br/>e-posta, dilekçe, düzeltme,<br/>seslendirme"] --> K["Skill kapalı<br/>yalnız görev"]
    G --> A["Skill açık<br/>SKILL.md ve 3 başvuru dosyası<br/>komuta gömülü"]
    K --> M["3 model yapılandırması<br/>(Codex CLI)"]
    A --> M
    M --> R["24 çift cevap<br/>A ve B rastgele sırada"]
    R --> Y["Kör yargıç<br/>hangisinin skill'li olduğunu bilmez"]
    R --> D["denetle.py<br/>otomatik sayım"]
```

- **Görevler:** sohbet yanıtı, şiir, kısa hikâye, blog yazısı, iş e-postası, resmî dilekçe, yapay kokan bir metni düzeltme (olgu kilidi sınaması) ve seslendirme metni. Metinleri [docs/deney/gorevler.json](docs/deney/gorevler.json) dosyasında bulabilirsiniz.
- **Modeller:** `gpt-6.3-astra` (düşük efor), `gpt-6.2-sol` (orta ve yüksek efor). Hepsi Codex CLI üzerinden, araçsız ve salt okuma kipinde çalıştı.
- **Yargıç:** Claude Sonnet 5.5. Test edilen modellerden farklı bir aile olduğu için seçildi. Çiftlerin A/B sırası rastgeleydi ve yargıç hangi adayın skill'li olduğunu bilmiyordu. Dört ölçütte karar verdi: doğallık, yapay zekâ izinin azlığı, talimata ve olgulara sadakat, genel tercih.
- **Ham veri:** bütün çıktılar, yargıç girdileri, yanıtları ve gizli anahtar [docs/deney](docs/deney) klasöründe.

### Kör yargıcın kararı (24 çift)

| Ölçüt | Skill açık kazandı | Skill kapalı kazandı | Eşit | İşaret testi p |
|---|---:|---:|---:|---:|
| Daha az yapay zekâ izi | **12** | 1 | 11 | 0,003 |
| Daha doğal | **15** | 6 | 3 | 0,08 |
| Genel tercih | **15** | 9 | 0 | 0,31 |
| Talimata ve olgulara daha sadık | 0 | **3** | 21 | 0,25 |

| Yapılandırma | Genel tercih: skill açık / kapalı |
|---|---|
| `gpt-6.3-astra`, düşük efor | **7** / 1 |
| `gpt-6.2-sol`, orta efor | **6** / 2 |
| `gpt-6.2-sol`, yüksek efor | 2 / **6** |

**Nasıl okunmalı?**
- **Yapay zekâ izi** tek anlamlı sonuç. Yargıcın 13 kesin kararından 12'si skill'li metin lehine, 11 çift de eşit çıktı. Yani fark, olduğu yerde net.
- **Doğallık** aynı yönde ama sınırda (p = 0,08).
- **Genel tercih** skill'li metinden yana ama tutarsız: yüksek eforlu `gpt-6.2-sol` yapılandırmasında skill kaybetti. Bu yüzden "her modelde daha iyi" demiyoruz.
- **Sadakat** tek ölçüt ki skill geride. Üç çiftin ikisi düzeltme görevinde (Örnek 3), biri bir dilekçenin adres yerleşiminde. Skill'in olgu kilidi bu kaymayı yasaklıyor; model yine de tam uymadı.

### Otomatik ölçüm (`denetle.py`)

| Yapılandırma | Skill kapalı | Skill açık |
|---|---:|---:|
| `gpt-6.3-astra`, düşük efor | 0,65 | 0,33 |
| `gpt-6.2-sol`, orta efor | 0,64 | 1,61 |
| `gpt-6.2-sol`, yüksek efor | 1,15 | 1,01 |

Değerler 100 kelimeye düşen bulgu sayısıdır (düşük iyi). Üç yapılandırmanın ikisinde düştü, birinde yükseldi: tek koşuda tutarlı bir yön göstermiyor. Betik kısa, düzenli biçimlerde de (şiir dizeleri, e-posta, dilekçe) uyarı verebildiği için bu sayıları tek başına hüküm saymıyoruz. Beş olgunun hepsi bütün düzeltme çıktılarında yerindeydi, fazladan sayı çıkmadı.

### Sınırlar

- **Tek koşu.** Her yapılandırma ve koşul için bir kez çalıştırıldı. 24 çift birbirinden bağımsız değil (aynı görevler, aynı modeller). İşaret testi yalnız bilgi amaçlı.
- **Temiz bir "skill yok" tabanı kurulamadı.** Deney Codex CLI'da çalıştı ve Codex, yazarın kişisel `AGENTS.md` dosyasını da yükledi. Bu dosyada kısa bir Türkçe yazı kuralı özeti var. Yani "kapalı" koşul çıplak bir model değil, kısa kural özetli bir modeldir. Bu, farkı olduğundan küçük gösteriyor olabilir. Kişisel talimatsız ortamda deneyi yineleyen biri farklı sonuç alabilir.
- **Yargıç tek model.** Claude Sonnet 5.5, yazarın genel talimat dosyasını da görüyordu; tercihleri bu yüzden bir ölçüde yazarın zevkine kaymış olabilir.
- **"Skill açık" koşulu gerçek kullanımın bir yakınlaştırması.** SKILL.md ve üç başvuru dosyası komuta gömüldü. Gerçek bir ajan başvuru dosyalarını gerektikçe açar, 2. adımdaki `denetle.py` taramasını da çalıştırabilir; salt okuma kipindeki modellerde bu mümkün değildi.
- **Yalnız GPT modelleri denendi.** Claude (Haiku, Sonnet) koşusu için komut satırı oturumu açık değildi; Gemini ve Antigravity ajanlarını otomatik çağırmak platform şartlarıyla uyuşmuyor. Üstelik Codex'in kullanım sınırı dolduğu için ek tekrarlar yarıda kaldı.

Bu sınırlar yüzünden en doğru okuma şu: skill'in yararı yapay zekâ izinin azalmasında görünüyor, olgu kilidinin ise modelin dikkatine bırakılmaması gerekiyor. Düzeltme görevlerinde çıktıyı kaynakla yan yana okuyun.

### Kendiniz yineleyin

```bash
cd docs/deney
python hazirla.py                              # görevleri ve iki komut metnini üretir (uretilen/)
bash kos_codex.sh sol-medium gpt-6.2-sol medium   # iki koşulu çalıştırır, ham/ klasörüne yazar
python analiz.py ham sonuc.json                # denetle.py ile ölçer
python yargic_hazirla.py                       # körleştirilmiş yargıç girdilerini ve gizli anahtarı üretir
python yargic_say.py                           # yargıç yanıtlarını (yargic/yanit-*.json) sayar
```

Yargıç adımı elle yapılır: `yargic/<ad>.md` dosyasını bir modele verin, JSON yanıtını `yargic/yanit-<ad>.json` olarak kaydedin.

<a id="elle-yazilmis-ornekler"></a>

## Elle yazılmış başvuru örnekleri

Bunlar skill için yazılmış başvuru örnekleridir, model çıktısı değildir ([09-sicil-ve-ornekler.md](references/09-sicil-ve-ornekler.md) dosyasından). Her "sonra" metni, "önce" metnindeki olguları, koşulları ve atıfları korur.

<details>
<summary><b>Aşırı zenginleştirilmiş iş mesajı</b> (sorun nadir bağlaç değil)</summary>

| Önce | Sonra |
|---|---|
| Dosyayı gönderecektik, lakin imza tamamlanmadı. Bugün iletemiyoruz, zira imza eksik. İmza tamamlanınca dosyayı iletme nezaketini gösterebilir misiniz? | Dosyayı gönderecektik ama imza eksik olduğu için bugün gönderemiyoruz. İmza tamamlanınca dosyayı gönderir misiniz? |

**Ne değişti?** Sorun *lakin* ya da *zira* kelimesinin kendisi değil: Aynı gerekçe iki kez söyleniyor, rica da yapmacık bir kalıba bürünüyor.

</details>

<details>
<summary><b>Teknik ve ürün anlatımı</b> (boş giriş, şişirilmiş önem, özet kapanış)</summary>

**Önce**

> Günümüzün hızla değişen dijital dünyasında, veritabanı önbelleklemesi sistem performansı açısından kritik bir önem taşımaktadır. Bu bağlamda Redis, düşük gecikmeli yanıtlar sunarak kullanıcı deneyimini üst seviyeye çıkarmada kilit bir rol oynamaktadır. Ayrıca API’ya gelen gereksiz yükü azaltmaktadır. Sonuç olarak, doğru yapılandırılmış bir önbellek katmanı sadece hızı artırmakla kalmaz, aynı zamanda sunucu maliyetlerini de düşürmektedir.

**Sonra**

> Veri tabanı önbelleği sistem performansı için kritik. Redis, düşük gecikmeli yanıtlarla kullanıcı deneyimini iyileştirmede önemli rol oynar ve API’ye binen gereksiz yükü azaltır. Önbellek doğru yapılandırıldığında sistem hızlanır, sunucu maliyetleri düşer.

**Ne değişti?** Giriş ve geçiş dolgusu kalktı. Düşük gecikme, gereksiz yük ve doğru yapılandırma koşulu korundu; sorgu oranı ya da sayfa açılış süresi uydurulmadı.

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

**Ne değişti?** İlk satır haberi veriyor. Son tarih ve ayrıntıların yeri aynı; ücret, kontenjan ya da saat hakkında yeni bilgi eklenmedi.

</details>

Diğer örnekler (uzun sıfat-fiil öbeği, duygu ve geçmiş zaman, dilekçede talep, akademik öz) [09-sicil-ve-ornekler.md §5](references/09-sicil-ve-ornekler.md#5-önce-ve-sonra) bölümünde.

<a id="denetle"></a>

## `denetle.py` denetim betiği

Skill'in, kod çalıştırabildiğinde 2. adımda kullandığı ön tarama. Python 3 ve yalnız standart kütüphane yeter; ağ erişimi ve dış paket gerekmez.

```bash
python -B scripts/denetle.py metin.md --sicil blog
python -B scripts/denetle.py senaryo.txt --sicil seslendirme --json
cat metin.txt | python -B scripts/denetle.py - --sicil sohbet
```

```mermaid
flowchart LR
    I["UTF-8 dosya<br/>ya da standart girdi"] --> S["Paragraf, başlık<br/>ve cümlelere ayır<br/>(kod, tablo, bağlantı hedefi<br/>ve alıntı atlanır)"]
    S --> C1["Yazım<br/>kesme, sayı, saat,<br/>birleşik fiil"]
    S --> C2["Çizgi, bağlayıcı<br/>tekrarı, paragraf<br/>geçişleri"]
    S --> C3["Cümle denetimleri<br/>kalıp, açılış, kapanış,<br/>-arak, -mektedir,<br/>tek tip boy, seslendirme"]
    S --> C4["İçerik kelimesi<br/>tekrarı"]
    C1 --> R["Bulgular sıralanır<br/>K, Ç, Ü"]
    C2 --> R
    C3 --> R
    C4 --> R
    R --> O["Metin rapor ya da --json<br/>çıkış kodu 0, 1 ya da 2"]
```

| Seçenek ya da çıktı | Değerler |
|---|---|
| `--sicil` (eşi `--register`) | `sohbet` (varsayılan), `blog`, `teknik`, `kurumsal`, `resmi`, `akademik`, `edebi`, `ux`, `seslendirme`, `sosyal` |
| `--json` | Metin yerine makinenin okuyacağı rapor |
| Bulgu türleri | `K` kesin yazım hatası · `Ç` çeviri ya da YZ izi · `Ü` üslup önerisi |
| Çıkış kodları | `0` kesin hata yok · `1` kesin yazım hatası var · `2` girdi ya da komut hatası |

Betik kataloğun bir kısmını kapsar, tamamını değil. Yazarlık ya da olgu doğruluğu hakkında karar vermez; bulgu bir ipucudur.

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

Her satır `satır:sütun [tür] bulgu-kimliği  mesaj → "eşleşen metin"` düzenindedir.

</details>

<details>
<summary><b>JSON çıktısının alanları</b></summary>

`--json` ile rapor tek bir nesne olarak gelir:

| Alan | Anlamı |
|---|---|
| `sicil` | Kullanılan sicil |
| `kelime_sayisi`, `cumle_sayisi` | Kelime ve cümle sayısı |
| `bulgu_sayisi` | Bulgu sayısı |
| `bulgular[]` | Her bulgu: `kimlik`, `tur` (`K`, `Ç` ya da `Ü`), `satir`, `sutun`, `mesaj`, `ornek` (eşleşen metin) |

</details>

<details>
<summary><b>Testler</b></summary>

Testler depo kökünden çalışır (21 test):

```bash
python -I testler/denetle_test.py
```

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

Her satır bir örüntüyü ve yerine geçecek zengin seçeneği tarif eder; "şu kelimeyi kullanma" türünden yasak eklenmez. Uzun yasak listeleri modeli adı geçen kelimeye çekebilir (dosya bunun için sınırlı kanıt gösteriyor).

**Paketlerin yenilenmesi.** Skill dosyaları değişince `python -I scripts/paket_uret.py` komutu `dist/` klasörüne iki zip ve `SHA256SUMS.txt` üretir. Yayında üçü de sürüme eklenir.

## Sürüm geçmişi: neydi, ne oldu?

```mermaid
timeline
    title Türkçe Usta'nın yolu
    section 3.0 (1 Aralık 2026)
        Yeniden tasarım : Bağlaç sıklığına göre bütçe ve işaretli kelimeler : Seslendirme ve söz varlığı başvuruları
    section 4.0 (13 Aralık 2026)
        Kısıt yerine malzeme : Bütçe kalktı, her bağlayıcı serbest : Cümle türleri, noktalama ve YZ örüntü kataloğu : Kısa dört adımlı akış
    section 4.1 (13 Aralık 2026)
        Dilden bağımsız ilkeler : Karar önce yapısı ve okunabilirlik : Yönlendirici ifadeler gözlem diline çevrildi
    section 4.2 (14 Aralık 2026)
        Yapay zekâya kurdurma ve paketler : KURULUM.md ve web paketi : Gerçek deney ve yeniden yazılan README
```

<details>
<summary><b>3.0 ile 4.0 arasında ne değişti?</b></summary>

| Alan | 3.0.0 | 4.0.0 |
|---|---|---|
| Yaklaşım | Nadir bağlaçlara bütçe (metin başına 1-2) | Sayı sınırı yok; yalnız aynı bağlayıcının yakın tekrarı bildirilir |
| `SKILL.md` | Uzun kural metni | Kısa, dört adımlı akış; ayrıntı başvuru dosyalarında |
| Devreye girme | Claude Code'da elle | Uzun ya da başkasına gidecek Türkçe metinde kendiliğinden; `/turkce-usta` yine çalışır |
| Başvuru dosyaları | 9 dosya | 12 dosya (sonra 13): yeni `10-noktalama`, `11-cumle-turleri`, `12-yz-oruntuleri` |
| `denetle.py` | `işaretli-bütçe`, `işaretli-tekrar` | Bunlar kalktı; yeni kalıp ve kapanış desenleri, tek tip cümle boyu denetimi |
| Güncelleme | Yok | Yeni YZ örüntüsü eklemek için yerleşik yöntem |

Tam liste: [CHANGELOG.md](CHANGELOG.md).

</details>

## SSS

<details>
<summary><b>Bir metni yapay zekânın yazıp yazmadığını tespit eder mi?</b></summary>

Hayır. Ne skill ne de `denetle.py` yazarlık hakkında karar verir. Katalog, Türkçeyi tekdüze ya da çeviri kokulu gösteren örüntüleri listeler; birini bulmak düzeltme ipucudur, bir şeyin kanıtı değildir.

</details>

<details>
<summary><b>Metnimi "zenginleştirmek" için olgu, kaynak ya da sayı ekler mi?</b></summary>

Hayır. Olgu kilidi kaynaktaki her olguyu, sayıyı, atfı ve kesinlik derecesini korur, yeni bilgi eklemez. Somut veri işe yarayacaksa `[somut veri: ...]` yer tutucusu bırakır.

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

Yalnız isteğe bağlı `denetle.py` ön taraması için. Skill'in kendisi düz metindir, kod çalıştıramayan uygulamalarda da çalışır; o durumda 2. adım yalnız katalogla yapılır.

</details>

<details>
<summary><b>Hangi paketi indireyim: ajan mı, web mi?</b></summary>

Komut satırında çalışan bir ajanınız varsa ajan paketini, tarayıcıdan yükleme yapan bir uygulamanız varsa (claude.ai, ChatGPT, Gemini web) web paketini indirin. İçerik aynıdır; web paketinde yalnız `SKILL.md` açıklaması kısa tutulmuştur.

</details>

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

<details>
<summary><b>Skill metninizle ne yapar?</b></summary>

Skill düz metin ve tek bir çevrim dışı Python betiğinden oluşur. Ağ isteği yapmaz, veri toplamaz. Metninizin nereden geçtiği yalnız kullandığınız uygulamaya bağlıdır.

</details>

## İlişkili projeler

Katalog kaynaklarında anılan diğer Türkçe uyarlamalar:

- [yucezerey/turkish-anti-ai-skill](https://github.com/yucezerey/turkish-anti-ai-skill)
- [bushrabeg/turkce-humanizer](https://github.com/bushrabeg/turkce-humanizer)

## Lisans

[MIT](LICENSE) · Hazırlayan: [yigityildiz0](https://github.com/yigityildiz0)
