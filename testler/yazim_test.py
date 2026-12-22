"""Sözlük ve ek çözümlemeye dayanan yazım denetiminin sınamaları."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from denetle_test import BETIK, denetle

# Elle derlenmiş hatalı biçimler: yaygın yanlış gövdeler farklı eklerle, ses olayı ve ek hataları,
# Türkçe harfsiz ya da yanlış harfli yazım, konuşma dili, bitişik yazım.
HATALI = """
herkezin herkezi herkeze herkezden herkezle yanlızca yanlızlık yanlızım yalnışlar yalnışlıkla yalnışım
orjinaller orjinallik dökümanlar dökümanı stajerler eksozdan klavuzu klavuzluk şarzım şarzı süprizler süprizim
şöförü şöförlerin insiyatifi traşlı tesbiti tesbitler tehtidi tehtitler espirili espiriler restorantta
vejeteryanlar proğramı proğramlama kontröller kontrölü müsadenle kiprikleri eşortmanlar mağzalar mağzada
ahçılar pantalonu kirbiti ünvanı entellektüeller kolleksiyonu antremanda ambülansı mütevaziliği deyilim
laboratuarda muhattabı itibariyle zerafetle sandöviçi klübe meyvalar fasülyeyi aliminyumdan asvaltta
dinazorlar sezeryanla poaçalar deynekle raslantıyla malesef mahçubum merabalar tiribünde eylenceli eyitimci
kağıdı rüzgarlı dükkancı hikayeler mahkumiyet
birşeyden birşeye birşeylerin herşeyde herşeyden herşeyin hiçbirşeyi hergün herzaman herbiri hiçkimsenin
sağolun hoşgeldiniz herhangibir
gelirmisin gidermisiniz bakarmısın varmı yokmu değilmi yapabilirmiyim geliyormusun biliyormuydun
gelicem gelicez gidicem gidicez yapıcam yapıcaz alıcam bakıcaz gezicez görücez olucak söylicem diycem yiycem
gelcem yapcaz artıyo geliyo gidiyom bilmiyo yapıyosun bakıyoz geliyodu veriyim geliyim gidiyim bakıyım
Ankaraya İstanbula İzmirde Bursadan Antalyanın Trabzonda Konyaya Eskişehirden Türkiyenin Almanyaya
Fransada İtalyanın Rusyadan Japonyada
kitapda sokakda ağaçda gitdim yapdık evlar kapıler okullerde arabaler kitapı ağaçı ağızı burunum oğulum
şehirin fikiri isimi başlayor bekliyorlarr gelecekim yapacakız evimze kalemlrr sürecinide renginide
sponsorluğunuda Proğramcılar mağzasını orjinalinide
calışıyorum ogretmen ögrenci degisik yagmur cocuklar guzel gunaydın tesekkurler universite dusunuyorum
sımdi agac yanlıs bılgisayar maydonoz sovalye muhtemelen_değil kirpiyi_değil
merhba tşekkür geliyrum yapıyrum öğrtemen bilgisyar telfonu arkdaşım yemke kahvlatı toplantya hastnede
gideceim yapacam gelmiycem yapamicam
""".split()
HATALI = [s for s in HATALI if "_" not in s]

# İş tarifindeki kaçanların tümü ve cümlesi.
KACANLAR = (
    ("Bugün herkezin görüşü alındı.", "herkezin"), ("Dün birşeyden söz etti.", "birşeyden"),
    ("Proğramcılar geldi.", "Proğramcılar"), ("Metni kontröl ettik.", "kontröl"),
    ("Dosyanın orjinalinide sakla.", "orjinalinide"), ("Müsadenizle çıkıyorum.", "Müsadenizle"),
    ("Sana haber veriyim.", "veriyim"), ("Sipariş sürecinide inceledik.", "sürecinide"),
    ("Kiprik fiyatları düştü.", "Kiprik"), ("Bu eşortman yeni.", "eşortman"),
    ("Satışlar artıyo.", "artıyo"), ("Yarın görüşürüz, sende gel.", "sende"),
    ("Akşam gelirmisin?", "gelirmisin"), ("Ankaraya gittik.", "Ankaraya"),
    ("Yarın gidicez.", "gidicez"), ("Türkiyenin nüfusu arttı.", "Türkiyenin"),
    ("Onun mağzasını gördüm.", "mağzasını"), ("Her yeri gezicez.", "gezicez"),
)

DOGRU = (
    "Anahtar bende kaldı.", "Sende var mı?", "Bizde böyle yaparız.", "Sizde kalabilir miyiz?",
    "Bende bekleyeceğim dedi.", "Okuldaki saatler rolü değiştirdi.", "Hâlâ Türkiye'deki evdeyim.",
    "İstanbullu olduğumuzu söyledik.", "Ankaralı arkadaşım geldi.", "Onunkiler bizimkilerden büyükmüş.",
    "Gelemeyecekmişsiniz diye duyduk.", "Kitabın rengini beğendiğimizi söyleyemeyebilirim.",
    "HERKES BURADAYDI.", "Toplantı 3'te, 1990'larda ve 5 km ötede.", "Harika 🎉 görünüyor.",
    "Yazılımcılar ara yüzdeki düğmeleri yeniden adlandırdılar.", "Camii ziyaret edip sanayii gezdik.",
    "Sende emanet, iyi bakarsın.", "Bizde çay demlendi, gel.", "Şu ankilerin hepsini yeni aldık.",
    "Bende kalan kitabı yarın getiririm.", "Bende olan notları sana yollarım.",
    "Sende emanet duran anahtarı getirirsin.",
    "Kıtalararası uçuşlarda dikkatli olunmalı.", "Ne var ne yoksa anlatıverdi.",
)


class SozlukTesti(unittest.TestCase):
    def yazim(self, metin, sicil="sohbet"):
        return [b for b in denetle.analyze_text(metin, sicil)["bulgular"] if b["tur"] in "KY"]

    def test_yakalama_orani(self):
        self.assertGreaterEqual(len(HATALI), 150)
        kacan = [s for s in HATALI if not self.yazim(f"Dün {s} konusunu konuştuk.")]
        self.assertGreaterEqual(1 - len(kacan) / len(HATALI), 0.92, kacan)

    def test_is_tarifindeki_kacanlar(self):
        for metin, ornek in KACANLAR:
            with self.subTest(metin=metin):
                self.assertIn(ornek, [b["ornek"] for b in self.yazim(metin)])

    def test_incelemede_kacan_metin(self):
        metin = ("Bende yarın toplantıya gelicem. Herşeyde haklısın ama biraz yavaş "
                 "konuşsan iyi olur. Yarın görüşürüz, sende gel.")
        kesin = [b["ornek"] for b in self.yazim(metin) if b["tur"] == "K"]
        self.assertEqual(sorted(kesin), ["Bende", "Herşeyde", "gelicem", "sende"])

    def test_dogru_cumlelerde_sessiz(self):
        for metin in DOGRU:
            with self.subTest(metin=metin):
                self.assertEqual([b["ornek"] for b in self.yazim(metin)], [])

    def test_zamire_bitisik_de_yer_bildirebiliyorsa_kesin_sayilmaz(self):
        for metin, tur in (("Bende bir sorun görmüyorum.", "Y"), ("Bende bir tuhaflık hissediyorum.", "Y"),
                           ("Bende yarın gelirim.", "K"), ("Bende toplantıya geleceğim.", "K"),
                           ("Bende durumu anlattım.", "K"), ("Bende seni seviyorum.", "K")):
            with self.subTest(metin=metin):
                self.assertEqual([b["tur"] for b in self.yazim(metin)], [tur])

    def test_gecerli_bicimle_cakisan_soru_eki_olasi_hatadir(self):
        for metin in ("İşin bittimi?", "Hava iyimi?", "Bu doğrumu?", "Yaptınızmı?"):
            with self.subTest(metin=metin):
                self.assertEqual([b["kimlik"] for b in self.yazim(metin)], ["soru-eki"])
        for metin in ("Nasıl anlatırım derdimi?", "Kitabımı gördün mü?", "Doğrumu buldum.", "Kim bozdu iyimi?"):
            with self.subTest(metin=metin):
                self.assertEqual(self.yazim(metin), [])

    def test_nfd_ve_tire(self):
        self.assertEqual([b["tur"] for b in self.yazim("Metni kontro\u0308l ettik.")], ["K"])
        self.assertEqual(self.yazim("Kitaplar rafa dizil-\nmişti."), [])

    def test_edebi_ve_konusma_cizgisi_konusma_dilini_hata_saymaz(self):
        self.assertEqual(denetle.analyze_text("Yarın gelicem.", "edebi")["bulgular"][0]["tur"], "Ü")
        self.assertEqual(denetle.analyze_text("\u2014 Yarın gelicem.")["bulgular"][0]["tur"], "Ü")

    def test_y_cikis_kodunu_degistirmez_ve_yineleme_sayilir(self):
        rapor = denetle.analyze_text("Bir ogretmen geldi, öbür ogretmen gitti.")
        y = [b for b in rapor["bulgular"] if b["tur"] == "Y"]
        self.assertEqual((len(y), y[0]["adet"], y[0]["oneriler"][0]), (1, 2, "öğretmen"))
        sonuc = subprocess.run([sys.executable, "-I", str(BETIK), "-"], input="Bir ogretmen geldi.".encode("utf-8"),
                               capture_output=True, timeout=20)
        self.assertEqual(sonuc.returncode, 0)

    def test_yabanci_metin_tek_ozet(self):
        metin = " ".join(f"zv{a}{b}art" for a in "bcdfgklm" for b in "bcdfgklm")
        self.assertEqual([b["kimlik"] for b in self.yazim(metin)], ["sözlük-dışı-çok"])

    def test_duzelt_bicimi_korur(self):
        girdi = ("# Yalnış Başlık\r\n\r\nHERKEZ `herkez` kodunu ve “herkez” sözünü gördü.\r\n"
                 "```\r\nherkez\r\n```\r\nYarın gelicem, gelirmisin? Ankaraya gidicez.\r\n")
        beklenen = ("# Yanlış Başlık\r\n\r\nHERKES `herkez` kodunu ve “herkez” sözünü gördü.\r\n"
                    "```\r\nherkez\r\n```\r\nYarın geleceğim, gelir misin? Ankara’ya gideceğiz.\r\n")
        with tempfile.TemporaryDirectory() as klasor:
            yol = Path(klasor) / "metin.md"
            yol.write_bytes(girdi.encode("utf-8"))
            sonuc = subprocess.run([sys.executable, "-I", str(BETIK), str(yol), "--duzelt"],
                                   capture_output=True, timeout=20)
            self.assertEqual(yol.read_bytes(), girdi.encode("utf-8"))
        self.assertEqual(sonuc.stdout.decode("utf-8"), beklenen)

    def test_kullanici_sozlugu(self):
        metin = "Yeni zortlamayı denedik."
        self.assertTrue(denetle.analyze_text("Yeni kubernet kümesi.")["sozluk"])
        with tempfile.TemporaryDirectory() as klasor:
            yol = Path(klasor) / "terimler.txt"
            yol.write_text("zortlama\n", encoding="utf-8")
            for ek, beklenen in (((), True), (("--sozluk", str(yol)), False)):
                sonuc = subprocess.run([sys.executable, "-I", str(BETIK), "-", *ek], input=metin.encode("utf-8"),
                                       capture_output=True, timeout=20)
                self.assertEqual("[Y]" in sonuc.stdout.decode("utf-8"), beklenen)

    def test_sozluk_yoksa_eski_duzey(self):
        eski, denetle._BICIM = denetle._BICIM, (None, None)
        try:
            rapor = denetle.analyze_text("Herşey hazır, gelicem.")
        finally:
            denetle._BICIM = eski
        self.assertFalse(rapor["sozluk"])
        self.assertIn("bulunamadı", rapor["taranan"])
        self.assertEqual([b["ornek"] for b in rapor["bulgular"]], ["Herşey"])


if __name__ == "__main__":
    unittest.main()
