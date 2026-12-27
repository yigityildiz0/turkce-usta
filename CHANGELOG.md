# Değişiklik günlüğü

## 5.2.0 (2026-12-27)

### Değişti
- Çelişen kurallar tek karara bağlandı: *ama* ve *fakat* önünde virgül, cümle başı bağlayıcıdan sonra virgül, sıralı cümlede noktalı virgül, düğmede hitap, isteğin metindeki yeri.
- Devrik cümle artık çeşitlendirmenin ilk çaresi değil: yapay zekâ metinlerinde insan metinlerinden çok daha sık görülüyor (01 §2). Yalnız vurgu ya da ses gerektirdiğinde seçilir.
- Çıkış yolu ve okura etki, yalnız kaynakta varsa yazılır; olgu kilidiyle çelişen iki kural yumuşatıldı.
- Deyim için sayı sınırı kaldırıldı.
- Açıklamaya *Türkçeleştir*, *doğallaştır*, *yapay durmasın* ve *imla* istekleri geri eklendi.

### Düzeltildi
- *ancak* ve *ile* için eksik sözlük bilgisi, *çünküye* eki, *öge*, *dil bilgisi* ve *çevrim içi* yazımları, bir sayım hatası ve kendi kuralına uymayan örnekler.
- Beceriyi geliştirene yazılmış notlar talimat olmaktan çıkarıldı.
- Denetim etiketlerine betiğin zaten ürettiği **Y** (olası yazım hatası) eklendi.

## 5.1.2 (2026-12-26)

### Değişti
- `SKILL.md` açıklama alanı Opus/Sonnet 5.6 bağlam verimliliği için tek satırda (191 karakter) sadeleştirildi.

## 5.1.1 (2026-12-22)

### Düzeltildi
- 5.1.0 "Bende yarın toplantıya geleceğim" cümlesindeki ayrı yazım hatasını kaçırıyordu: *toplantı* sözcüğünü yer bildiren *toplanmak* fiili sanıyordu.

## 5.1.0 (2026-12-22)

### Değişti
- `scripts/denetle.py` yazım denetimi artık sabit sözcük listesiyle sınırlı değil: kök sözlüğü ve ek dizilimi bilen çözümleyiciyle ekli biçimleri de görüyor. Eski liste ve kurallar korunuyor.
- Çıktının ilk satırı neyin tarandığını söylüyor; bulgu yoksa bunun temiz metin demek olmadığı yazılıyor. `--json` alanları aynen kaldı; `sozluk`, `taranan`, `listelenmeyen`, `not`, `duzeltme`, `oneriler` ve `adet` eklendi.

### Eklendi
- `scripts/bicim.py` (ek çözümleyici ve yazım önerisi), `scripts/sozluk/` (kök sözlüğü, Zemberek-NLP'den, Apache-2.0), `scripts/sozluk_uret.py`.
- Yeni kesin kurallar: yanlış gövde ve her eki, *her şey / bir şey* ailesi, bitişik soru eki, konuşma dili gelecek ve şimdiki zaman, zamire bitişik *de*, il ve ülke adında eksik kesme.
- `Y` düzeyi: olası yazım hatası; çıkış kodunu değiştirmez.
- `--duzelt` ve `--sozluk` seçenekleri.
- `testler/yazim_test.py`.

## 5.0.0 (2026-12-22)

### Değişti
- Olgu kilidi: Eklenen her söz için soru artık *Bunu bana kim söyledi?* Verilmemiş kullanım yeri, öneri, uyarı ve yarar da ek olgu sayılır.
- `SKILL.md` taslak adımı türe göre rehber açtırır: e-posta ve dilekçe, arayüz, çeviri, blog, ürün, akademik metin, seslendirme.
- `14-eposta-hitap-ve-kapanis.md` genişledi: isteğin yeri, dilekçenin sırası ve tam örnekler.
- `12-yz-oruntuleri.md` yeni satırlar aldı: kendi sorup kendi yanıtlama, haberi duyuran cümle, ders veren kapanış, boş sınırlılık duyurusu, dolgu güvence, noktalı virgülle bağlama.
- Virgülsüz iki cümle arasında noktalı virgül önerilmiyor, örnekler buna göre düzeltildi.
- `10-noktalama.md`, `07-tdk-yazim-ve-noktalama.md` ile birleşti.

### Eklendi
- `references/10-arayuz-metni.md`: düğme, onay penceresi, hata, boş durum, bildirim, ayar açıklaması, yer tutucu.
- `references/15-tur-notlari.md`: blog, ürün tanıtımı, akademik paragraf ve seslendirme için kuru ve akan örnekler.
- `references/16-ceviri.md`: Türkçeye çeviride takılan ve akan karşılıklar.
- `scripts/denetle.py`: söylem açılışı, noktalı virgül, *-arak* yoğunluğu, kalıp fiil, kalın etiket, eşit paragraf, haberi duyuran cümle ve art arda soru-cevap denetimi. Yazımda tarihteki küçük ay ve gün adını, yapım ekindeki kesmeyi, *no'lu* yazımını yakalıyor.
- `docs/deney/5.0/`: 4.3 ile kör karşılaştırmanın görevleri, metinleri, yargıç kararları ve sınırları.
- `GUNCELLEME.md`: kurulu beceriyi güncelleme yolu.

### Düzeltildi
- `09` içindeki hatalı tarih örneği.

## 4.3.0 (2026-12-14)

### Eklendi
- `references/14-eposta-hitap-ve-kapanis.md`: alıcıya göre hitap, sicil ve kapanış seçimi. Alıcı sınıflama soruları, karar tablosu (arkadaş, samimi ve resmî hoca, idari birim, devlet dairesi ve dilekçe, yurt dışı akademisyen, DM), kapanış formülleri ve nüansları (Saygılarımla, Arz ederim, Rica ederim, Bilgilerinize sunarım, İyi dileklerimle, Sevgiler), hitap ve imza kuralları. Resmî kapanış hiyerarşisi Resmî Yazışmalarda Uygulanacak Usul ve Esaslar Hakkında Yönetmelik'in ikincil özetlerine dayanır; madde numaraları teyit edilmedi.

### Değişti
- `SKILL.md` taslak adımı, e-posta, mesaj ya da dilekçede önce bu tabloyu açar.

## 4.2.0 (2026-12-14)

### Eklendi
- `KURULUM.md`: yapay zekâ ajanına verilen kurulum talimatı. Kullanıcı depo bağlantısını ajana verip "kur" dediğinde ajan platformu belirler, paketi indirir, SHA-256 özetini doğrular ve doğru klasöre açar.
- `scripts/paket_uret.py`: iki paket ve özet dosyası üretir. `turkce-usta.zip` komut satırı ajanları içindir. `turkce-usta-web.zip` claude.ai, ChatGPT ve Gemini (web) içindir; tek farkı `SKILL.md` açıklamasının 163 karaktere kısaltılmasıdır. Özetler `SHA256SUMS.txt` dosyasındadır.
- `docs/deney/`: yapay zekâ ajanlarıyla yapılan "skill kapalı ve açık" deneyinin görevleri, ham çıktıları, ölçüm betiği ve sonuç tablosu.

### Değişti
- `README.md` baştan, yalnız Türkçe yazıldı: kısa bir bakış ve şema, yönlendirme tablosu, platform platform kurulum (claude.ai, ChatGPT, Gemini web ve komut satırı ajanları), yapay zekâya kurdurma istemi, çalışma mantığı, gerçek `denetle.py` çıktıları ve sorun giderme. İngilizce sürüm ve `README.tr.md` kaldırıldı.
- `SKILL.md` içindeki `compatibility` alanı DeepSeek Harness, Qwen Code ve Kimi Code'u da kapsar. Bu üç araç belgeye göre destekleniyor, burada denenmedi.

### Kaldırıldı
- `docs/once-sonra.png` (kavram resmi). Yerini gerçek çalıştırma çıktıları aldı.

## 4.1.1 (2026-12-13)

- Kalan yönlendirici ifadeler gözlem diline çevrildi. Sicil tablosunda "Kaçınılacaklar" yerine "Bu sicilde metni bozan (gözlem)" yazıyor. Cümle başı *ve* ile ünlem cümlesi notları yasak değil, kullanım gözlemidir.

## 4.1.0 (2026-12-13)

### Eklendi
- `references/13-dil-bagimsiz-ilkeler.md`: Türkçede de geçerli, dilden bağımsız yazı ilkeleri. Karar önce gelen yapı, kısa bildirim biçimi, tek okumada anlaşılırlık denetimi (ipucu olarak Ateşman 1997 okunabilirlik formülü), ek yapay zekâ izleri (kimsenin açmadığı itirazı yanıtlamak, metnin kendini anlatması, boşluğu tahminle doldurmak, kaçamak ifade yığını) ve yöntem ayarları (düzeltmeden sonra yeniden tarama, sesi taşıyan ayrıntıyı koruma).

## 4.0.0 (2026-12-13)

### Değişti
- Yaklaşım "kısıt değil malzeme" oldu. *Lakin*, *zira*, *hâlbuki* dâhil her bağlayıcı serbesttir. İşaretli kelime bütçesi `SKILL.md` ile 02, 04, 07, 08 ve 09 numaralı başvuru dosyalarından çıkarıldı.
- `SKILL.md` dört adımlı kısa bir akış olarak yeniden yazıldı: taslak, örüntü taraması, çeşitlendirme, noktalama ve TDK. Değişmez üç kural: TDK dil bilgisi ve yazımı, olgu kilidi, kullanıcının talimatı ve sesi.
- Skill artık uzun ya da başkasına gidecek Türkçe metinde kendiliğinden devreye girer (`disable-model-invocation` kaldırıldı). `/turkce-usta` ile elle çağırma sürüyor.
- `references/03-baglaclar-ve-gecisler.md`, ilişkiye göre gruplanmış, nüans ve noktalama notlu bir bağlayıcı envanteri olarak yeniden yazıldı.
- `scripts/denetle.py`: `işaretli-bütçe` ve `işaretli-tekrar` kaldırıldı. `geçiş-tekrarı` artık yaygın ve seyrek bağlayıcıyı aynı biçimde ele alır, yalnız aynı bağlayıcının yakın tekrarını bildirir.

### Eklendi
- `references/10-noktalama.md` (TDK noktalaması), `references/11-cumle-turleri.md` (cümle türleri), `references/12-yz-oruntuleri.md` (kanıt etiketli ve güncelleme yöntemli, yaşayan Türkçe yapay zekâ örüntüleri kataloğu).
- `scripts/denetle.py`: yeni kalıp örüntüleri (*bu bağlamda*, *söz konusu*, *rol oynamak*, *önem taşımak*, *etkili bir şekilde* ve başkaları), yeni kapanış örüntüleri (*sonuç olarak*, *özetle*) ve tek tip cümle boyu denetimi (`tekdüze-boy`).
- Akış, başvuru haritası ve güncelleme döngüsü için Mermaid şemaları.
- `testler/denetle_test.py` içine v4 denetim davranışının testleri.

### Taşındı
- v2.2.0 değerlendirme verisi `testler/*.json` klasöründen `docs/v3-degerlendirme-arsivi/` klasörüne.

## 3.0.0 (2026-12-01)

- Yeniden tasarım: bağlayıcı sıklık bantları ve işaretli kelimeler için bütçe, söz varlığı (04) ve seslendirme (06) için yeni başvuru dosyaları, TDK kaynaklarına karşı doğruluk gözden geçirmesi, yeni `denetle.py` denetimleri.
