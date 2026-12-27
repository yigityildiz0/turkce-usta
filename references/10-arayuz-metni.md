# Arayüz metni

Düğme, hata iletisi, boş durum, bildirim, onay penceresi ya da ayar açıklaması yazarken bu dosyayı aç. Mağaza ve ürün sayfası metni ayrı bir iştir, onun yeri [15 §2](15-tur-notlari.md#2-ürün-tanıtımı).

## 1. Dört karar

1. **Hitap.** *Sen* ya da *siz*, ürün boyunca aynı kalır. Var olan ekranlara bak, karıştırma.
2. **Düğme biçimi.** Uygulama *siz* dese de bütün düğmeler yalın emirdir: *Kaydet*, *Dosyayı sil*, *Ayarlara dön*. *Kaydetmek için tıklayın* düğme metni değildir.
3. **Terim.** Bir özelliğin tek adı olur. Menüde *klasör*, iletide *dizin* yazma.
4. **Yer.** Türkçe metin İngilizceden uzun olabilir. Sığmıyorsa kısaltma üretme, cümleyi yeniden kur.

## 2. Öge öge

| Öge | Ne yazılır | Önce → sonra |
|---|---|---|
| Düğme | Eylemin adı, 1-3 kelime | *İşlemi Onaylamak İçin Tıklayınız* → *Siparişi onayla* |
| Onay penceresi | Ne olacağı soruda, düğmede aynı fiil ve nesnesi | *Emin misiniz? Evet / Hayır* → *3 dosya silinsin mi? Dosyaları sil / Vazgeç* |
| Onay açıklaması | Başlıkta olmayan tek bilgi, en düz sözle | *3 dosya silinsin mi? 3 dosyanız silinecek ve sildiğiniz dosyalar eski yerine dönmeyecek.* → *3 dosya silinsin mi? Bu işlemi geri alamazsınız.* |
| Hata | Başlıkta ne olduğu, altında kısa cümlelerle neden ve ne yapılabileceği. Suçlama yok | *Geçersiz giriş gerçekleştirildi.* → *Parola yanlış. Yeniden deneyin.* · *Form kaydedilemedi.* → ***Form kaydedilemedi.** Bitiş tarihi boş. Tarihi girip yeniden deneyin.* |
| Nedeni bilinmeyen hata | Bilinmediğini gizleme | *Beklenmeyen bir hata meydana gelmiştir.* → *Dosya yüklenemedi, nedenini bulamadık. Birazdan yeniden deneyin.* |
| Boş durum | Kısa başlık, ilk adıma çağıran bir cümle, tek düğme | *Görüntülenecek veri bulunmamaktadır.* → ***Henüz notunuz yok.** İlk notunuzu ekleyin, burada görünsün. [Not ekle]* |
| İlerleme ve durum | Kısa edilgen doğaldır | *Yükleme işlemi gerçekleştiriliyor* → *Yükleniyor* |
| Başarı | Sonuç, kutlama değil. Kısa bildirim noktasız olabilir | *Harika! İşleminiz başarıyla tamamlandı!* → *Kaydedildi* |
| Ayar açıklaması | Açılınca ne değişeceği | *Bu özellik bildirimlerin yönetilmesini sağlar.* → *Bu ayar açıkken yalnız adınız geçtiğinde bildirim gelir.* |
| Bildirim | Kim, ne yaptı | *Yeni bir etkinlik gerçekleşti.* → *Ece dosyaya yorum yazdı.* |

**Yer tutucular.** `{ad}`, `{sayı}` yerine gelen değer eki bozar. Eki değişkenden kaçır: *{dosya}'yı sil* → *{dosya} dosyasını sil*. Sayıdan sonra çokluk eki gelmez: *{n} dosyalar* → *{n} dosya*. Ayrı yazılan söz eki bozmaz, araya dolgu girmesin: *{ad} adlı kişi için* → *{ad} için*.

**Zaman sözü hangi fiile ait?** Cümlede iki fiil varsa zaman sözü önüne geldiği fiile bağlanır. *Toplantı sırasında yazdığınız notu Ece sildi* derken toplantıda olan yazmak mı, silmek mi? → *Yazdığınız notu Ece toplantı sırasında sildi.*

**Fiilin gerçek nesnesi.** Kullanıcı neyi değiştiriyorsa onu yaz: *Üyeliğinizi ödeyin* → *Üyelik ücretini ödeyin*.

**Bir olay, bir ad.** Onayda *Toplantıyı iptal et* dediysen bildirimde de *Toplantı iptal edildi* yaz.

**Özür ve lütfen.** *Üzgünüz* yalnız gerçek kayıpta (veri, para, zaman) yazılır. *Lütfen* her adıma eklenmez, kullanıcıyı beklettiğin ya da işi ona yıktığın yere yakışır.

**Teslim.** Metni ekranda duracağı gibi ver. Başlık, açıklama ve düğmeler ayrı satırda dursun, istenmedikçe *Başlık:*, *Açıklama:* diye etiketleme.

## 3. Kaynaklar

[Microsoft Türkçe yerelleştirme stil kılavuzu](https://learn.microsoft.com/en-us/globalization/reference/microsoft-style-guides): kısa ve doğal ileti, etken çatı önceliği, durum iletisinde edilgen, *-yapılamadı* kalıbı, yer tutuculu iletide yerine ne geleceğini denetleme, *üzgünüz*ün ciddi sorunlara saklanması. Düğme, boş durum ve onay penceresi önerileri **gözlem**dir.
