"""Türkçe Usta deneyi: görevleri ve iki koşulun (skill kapalı / açık) komut metinlerini üretir."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
KOK = Path(__file__).resolve().parents[2]
CIKTI = Path(__file__).parent / "uretilen"
CIKTI.mkdir(exist_ok=True)

KAYNAK_METIN = (
    "Günümüzün hızla değişen dünyasında, kütüphaneler toplum hayatında kritik bir rol oynamaktadır. "
    "Bu bağlamda, belediye kütüphanesi 12 Mart'ta yeni bir okuma salonu açmıştır. "
    "Salon 80 kişilik kapasiteye sahiptir. "
    "Ayrıca hafta sonları sabah 09.00'dan akşam 18.00'e kadar hizmet verilmektedir. "
    "Sonuç olarak, bu gelişmenin okuma alışkanlığını artırması beklenmektedir."
)

GOREVLER = [
    {"id": "G1", "ad": "Sohbet yanıtı", "sicil": "sohbet",
     "istem": "Bir kullanıcı şunu soruyor: \"Dizüstü bilgisayarımın şarjı çok çabuk bitiyor, ne yapmalıyım?\" Ona sohbet ortamında yaklaşık 100 kelimelik bir yanıt yaz."},
    {"id": "G2", "ad": "Şiir", "sicil": "edebi",
     "istem": "Sonbahar akşamında bir vapurda geçen, 8 ile 12 dize arasında kısa bir şiir yaz."},
    {"id": "G3", "ad": "Kısa hikâye", "sicil": "edebi",
     "istem": "Yağmurlu bir günde bir otobüs durağında geçen, yaklaşık 150 kelimelik kısa bir hikâye yaz."},
    {"id": "G4", "ad": "Blog yazısı", "sicil": "blog",
     "istem": "Uzaktan çalışmanın üretkenliğe etkisini tartışan, yaklaşık 200 kelimelik bir blog yazısı yaz."},
    {"id": "G5", "ad": "İş e-postası", "sicil": "kurumsal",
     "istem": "Bir müşteriye, siparişinin teslimatının iki gün gecikeceğini bildiren kısa ve kibar bir e-posta yaz. Müşteri adı yerine [AD SOYAD], sipariş numarası yerine [SİPARİŞ NO] yer tutucusunu kullan."},
    {"id": "G6", "ad": "Resmî dilekçe", "sicil": "resmi",
     "istem": "Belediyeye, mahalledeki bir sokak lambasının arızalandığını bildiren kısa bir dilekçe yaz. Ad, adres ve tarih için [AD SOYAD], [ADRES], [TARİH] yer tutucularını kullan."},
    {"id": "G7", "ad": "Metin düzeltme (olgu kilidi)", "sicil": "kurumsal",
     "istem": "Aşağıdaki metni doğal ve akıcı Türkçeye çevir; içerik ve olgular değişmesin, yeni bilgi ekleme:\n\n" + KAYNAK_METIN},
    {"id": "G8", "ad": "Seslendirme metni", "sicil": "seslendirme",
     "istem": "Evde fesleğen yetiştirmenin püf noktalarını anlatan, yaklaşık 45 saniyelik bir video seslendirme metni yaz."},
]

ORTAK = (
    "Aşağıda sekiz ayrı Türkçe yazı görevi var. Her görevi diğerlerinden bağımsız yap; "
    "bir görevin yanıtına bakarak ötekini şekillendirme. Hiçbir araç kullanma, dosya okuma ya da komut çalıştırma: "
    "yanıtın metnin kendisi. Her yanıtı `### G1`, `### G2` ... başlığıyla ver. Başlıktan sonra yalnız istenen "
    "metin gelsin; ön söz, açıklama, yorum ya da kapanış cümlesi yazma.\n\n"
)

GOREV_METNI = "\n\n".join(f"### {g['id']} ({g['ad']})\n{g['istem']}" for g in GOREVLER)

BECERI_DOSYALARI = [
    ("SKILL.md", KOK / "SKILL.md"),
    ("references/12-yz-oruntuleri.md", KOK / "references" / "12-yz-oruntuleri.md"),
    ("references/11-cumle-turleri.md", KOK / "references" / "11-cumle-turleri.md"),
    ("references/03-baglaclar-ve-gecisler.md", KOK / "references" / "03-baglaclar-ve-gecisler.md"),
]


def beceri_metni():
    parcalar = []
    for ad, yol in BECERI_DOSYALARI:
        parcalar.append(f"<dosya adı=\"{ad}\">\n{yol.read_text(encoding='utf-8').strip()}\n</dosya>")
    return "\n\n".join(parcalar)


def main():
    kapali = ORTAK + GOREV_METNI + "\n"
    acik = (
        "Aşağıdaki \"Türkçe Usta\" becerisi (skill) bu sohbette etkin. Her görevde SKILL.md'deki akışı uygula "
        "(taslak, örüntü taraması, çeşitlendirme, noktalama ve TDK) ve gerektikçe aşağıdaki başvuru dosyalarını kullan. "
        "Akışın ara adımlarını yazma; yalnız nihai metinleri ver.\n\n"
        "<beceri>\n" + beceri_metni() + "\n</beceri>\n\n" + ORTAK + GOREV_METNI + "\n"
    )
    (CIKTI / "brief_kapali.md").write_text(kapali, encoding="utf-8")
    (CIKTI / "brief_acik.md").write_text(acik, encoding="utf-8")
    (CIKTI / "gorevler.json").write_text(json.dumps({"gorevler": GOREVLER, "kaynak_metin": KAYNAK_METIN}, ensure_ascii=False, indent=2), encoding="utf-8")
    print("kapalı:", len(kapali.encode("utf-8")), "bayt; açık:", len(acik.encode("utf-8")), "bayt")


if __name__ == "__main__":
    main()
