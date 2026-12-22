# 5.0 ile 4.3'ün kör karşılaştırması

## Yöntem

- **Görev:** Her kümede sekiz iş var: e-posta, blog, arayüz metni, ürün tanıtımı, akademik paragraf, seslendirme, dilekçe, İngilizceden çeviri. Görevdeki kişi ve kurumlar kurmacadır. Verilen olgular `gorevler-*.json` içinde sayılıdır; yazan model bu listeyi ve `tuzak` alanını görmedi.
- **Üretim:** L ve N'de Claude Opus ve Claude Sonnet her görevi iki sürümle ikişer kez yazdı. Küme başına 8 × 2 × 2 = 32 çift eder. P'de yalnız Claude Sonnet 5.6 birer kez yazdı, 6 çift.
- **Yargı:** Yargıç `yargic-istem.txt` ile çalıştı, sürüm adlarını görmedi. Her çifti iki kez okudu, ikincisinde A ile B yer değiştirdi. İki okumada karar değiştiyse çift eşit sayıldı. Yargıç modeli: Claude Opus 5.6 (L ve N; metinleri yazan modellerle aynı aile), GPT-6.2 Sol (P; başka aile).
- **Kabul ölçütü:** Tercihte önde olmak, olgu puanında geri kalmamak, uydurma sayısını artırmamak.

## Sonuç

| Küme | 5.0 adayı | 4.3 | Eşit | Toplam puan (aday / 4.3) | Uydurma işareti (aday / 4.3) |
|---|---:|---:|---:|---:|---:|
| L | 16 | 10 | 6 | 92,3 / 91,6 | 0 / 0 |
| N | 16 | 11 | 5 | 92,0 / 90,7 | 1 / 0 |
| P (yayımlanan 5.0, 6 görev) | 4 | 1 | 1 | 93,3 / 88,2 | 2 / 4 |

Aday, N kümesindeki uydurma yüzünden kabul ölçütünü geçemedi. Şu kurallar düzeltildi:

| Kusur | Nedeni | Düzeltme |
|---|---|---|
| Ürün metninde verilmemiş kullanım yeri ve öneri | *Bu söz yanlış çıkabilir mi?* sınaması öneriyi serbest bırakıyordu, çünkü öneri yanlışlanamaz. Ürün rehberi de *neyi nereye koyacak?* diye soruyordu | Soru *Bunu bana kim söyledi?* oldu, kullanım yeri ve öneri olgu sayıldı |
| İki anlama gelen hata cümlesi, dağınık düğme dili | Rehber zaman sözünün yerine bakmıyordu, örneğinde nesnesiz düğme vardı | Zaman sözü ait olduğu fiilin önüne alınıyor, onay düğmesi fiil ve nesneyle yazılıyor |
| Samimi çevirinin kuruması | *Pekiştirme çeviriye girmez* kuralı tonu da siliyordu | Ton da çevriliyor, yeni bilgi yine girmiyor |

P kümesi bu düzeltmeden sonra yazıldı: iki ürün metni, iki arayüz metni, iki samimi metin düzenlemesi. Yani 5.0'ın en zayıf olduğu işleri ölçer, bütün türleri değil.

P'nin yargıcından verilmemiş her sözü ayrıca listelemesi istendi, bu yüzden uydurma işareti L ve N ile karşılaştırılamaz. 5.0'ın işaretlenen iki metni arayüz metnidir; yargıç *O uygulamayı kapatıp yeniden deneyin* gibi yönlendirmeleri verilmemiş saydı. Ürün metinlerinde 5.0'a işaret konmadı, 4.3'ün iki ürün metni de işaretlendi. 5.0 samimi mesaj düzenlemesinde (P6) kaybetti.

## Sınırlar

- L ve N birlikte 32'ye 21'dir. İki yanlı işaret testinde p = 0,17 çıkar; üstünlük rastlantı da olabilir. Aynı görev dört kez yazıldığından çiftler bağımsız değildir, gerçek belirsizlik daha büyüktür.
- L ve N'yi yayımlanan sürüm değil, ondan önceki aday yazdı. İkisini de metinleri yazan aileden bir model yargıladı.
- P yalnız altı görev ve tek koşudur; yön gösterir, kanıt sayılmaz.
- Yazan iki model aynı ailedendir. İnsan okur yoktur, yargıç da yapay zekâdır.
- Puan, yargıcın beğenisini ölçer. Metnin gerçek bir okurda işe yarayıp yaramadığını göstermez.
- Daha önceki iki 5.0 taslağı aynı düzenekte elendi: biri 11'e 19 geride kaldı, öteki iki kümede 13'e 11 ve 11'e 12 ile berabere sayıldı.

## Dosyalar

| Dosya | İçerik |
|---|---|
| `gorevler-L.json`, `gorevler-N.json`, `gorevler-P.json` | İstem, verilen olgular, beklenen tuzak |
| `metinler.json` | Üç kümede iki sürümün yazdığı bütün metinler |
| `sonuc.json` | Çift çift karar, iki okumanın puanı ve gerekçesi |
| `yargic-istem.txt` | Yargıca verilen istem |
