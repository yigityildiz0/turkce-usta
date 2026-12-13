"""Depo kökünden çalıştırmak için python -I testler/denetle_test.py."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


BETIK = Path(__file__).resolve().parents[1] / "scripts" / "denetle.py"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("denetle", BETIK)
denetle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(denetle)


class DenetleTesti(unittest.TestCase):
    def bulgular(self, metin, kimlik=None, sicil="sohbet"):
        sonuc = denetle.analyze_text(metin, sicil)["bulgular"]
        return [b for b in sonuc if kimlik is None or b["kimlik"] == kimlik]

    def var_yok(self, kimlik, pozitif, negatif, sicil="sohbet"):
        with self.subTest(kimlik=kimlik, durum="pozitif"):
            self.assertTrue(self.bulgular(pozitif, kimlik, sicil))
        with self.subTest(kimlik=kimlik, durum="negatif"):
            self.assertFalse(self.bulgular(negatif, kimlik, sicil))

    def test_sik_yazim_hatalari(self):
        ciftler = [
            ("Herşey yerli yerinde.", "Her şey yerli yerinde."),
            ("Birşey duydum.", "Bir şey duydum."),
            ("Şuan yoldayım.", "Şu an yoldayım."),
            ("Şuanda evdeyim.", "Şu anda evdeyim."),
            ("Pekçok kişi geldi.", "Pek çok kişi geldi."),
            ("Birsürü iş çıktı.", "Bir sürü iş çıktı."),
            ("Yanlız kaldı.", "Yalnız kaldı."),
            ("Herkez duydu.", "Herkes duydu."),
            ("Gümbatımı kızıldı.", "Gün batımı kızıldı."),
            ("Günbatımı kızıldı.", "Gün batımı kızıldı."),
            ("Hâli hazırda listede.", "Hâlihazırda listede."),
            ("Hukuğu biliyor.", "Hukuku biliyor."),
            ("Evrağı bekliyor.", "Evrakı bekliyor."),
            ("Omuz omza durduk.", "Omuz omuza durduk."),
            ("Demekki unutmuş.", "Demek ki unutmuş."),
            ("Gelip te görmedi.", "Gelip de görmedi."),
            ("Geldinmi?", "Geldin mi?"),
        ]
        for yanlis, dogru in ciftler:
            with self.subTest(metin=yanlis):
                self.assertEqual(len(self.bulgular(yanlis, "yazım")), 1)
                self.assertFalse(self.bulgular(dogru, "yazım"))

    def test_hic_bir_ve_yada_baglama_bagli(self):
        self.var_yok("hiçbir", "Hiç bir sorun çıkmadı.", "Hiç birinci olmadım.")
        self.assertFalse(self.bulgular("Hiç bir bardak su içtin mi?", "hiçbir"))
        self.assertFalse(self.bulgular("Hiç bir şey düşürdün mü?", "hiçbir"))
        self.var_yok("ya-da", "Şöyle yada böyle döner.", "Şöyle ya da böyle döner.")
        self.var_yok("ya-da-bağlamı", "Çay yada kahve ister misin?", "Yada taşı hakkında konuştuk.")
        for metin in ("Yada inanırlardı.", "O eski yada döndü.", "Yağmur için yada taşına başvurdular.",
                      "Bu kitabı Yada aldı.", "Çay ya da kahve?"):
            with self.subTest(metin=metin):
                self.assertFalse(self.bulgular(metin, "ya-da"))
                self.assertFalse(self.bulgular(metin, "ya-da-bağlamı"))

    def test_birlesik_fiiller_ve_dogru_homograflar(self):
        self.var_yok("birleşik-fiil", "Bunu vaad etti.", "Bunu vadetti.")
        self.var_yok("birleşik-fiil", "Yetkiyi gasp etmek.", "Yetkiyi gasbetmek.")
        self.var_yok("birleşik-fiil", "Farketmedi.", "Fark etmedi.")
        dogru = (
            "Son tekrardan sonra çıktı. Bunu yakinen biliyor. Hâkim olman gerek. "
            "Sanığın müdafii geldi. Burada sen müdafisin. Hata sayesinde açığı bulduk. "
            "Çiğ böreği fırına sürdü. Durumu dikkate aldığında karar verdi. "
            "WhatsApp’ta gönder. Sürüm 2.0 yayımlandı. Mutlu cumalar. "
            "Liste uzun; ancak yalnız iki kalem eksik."
        )
        self.assertEqual(self.bulgular(dogru), [])

    def test_ascii_nfc_ve_kivrik_kesme_ile_ozgun_konum(self):
        metin = "İlk satır.\r\n  S\u0327UAN TDK’YA gidiyoruz.\r\nHMK'nun maddesi."
        sonuc = self.bulgular(metin)
        self.assertEqual(
            [(b["satir"], b["sutun"], b["ornek"], b["tur"]) for b in sonuc],
            [(2, 3, "S\u0327UAN", "K"), (2, 9, "TDK’YA", "K"), (3, 1, "HMK'nun", "K")],
        )

    def test_kurum_ve_kisaltmalar(self):
        self.var_yok("kurum-kesmesi", "Türk Dil Kurumu’na yazdı.", "Türk Dil Kurumuna yazdı.")
        self.var_yok("kurum-kesmesi", "Danışma Kurulu'ndan geldi.", "Danışma Kurulundan geldi.")
        self.var_yok("avrupa-birliği-kesmesi", "Avrupa Birliğine katıldı.", "Avrupa Birliği’ne katıldı.")
        self.var_yok("kısaltma-eki", "TBMM’ne yazdı.", "TBMM’ye yazdı.")
        self.var_yok("kısaltma-eki", "THY’nın duyurusu.", "THY’nin duyurusu.")
        self.var_yok("kısaltma-eki", "kg’den ve cm’i.", "kg’dan ve cm’yi.")
        self.var_yok("teknik-ek", "API’ya yazdı.", "API’ye bağlandı. API’a istek attı.")
        self.var_yok("teknik-ek", "GitHub’ta aradı.", "GitHub’da aradı.")
        self.assertFalse(self.bulgular("Medeni Kanun’a baktı. No.lu belgeyi buldu. m²ye çevirdi."))

    def test_sayi_bicimleri(self):
        self.var_yok("sıra-sayısı", "2.’nci ve 5.'inci", "2’nci ve 5'inci")
        self.assertFalse(self.bulgular("2. sırada.", "sıra-sayısı"))
        self.var_yok("yüzde-yazımı", "% 25 ve %12.50", "%25 ve %12,50")
        self.assertFalse(self.bulgular("%2.500, %2.500.000 ve %2.500,75", "yüzde-yazımı"))
        self.var_yok("sayı-yazımı", "1,250.75 lira.", "1.250,75 lira.")
        self.var_yok("üç-nokta", "Geldi mi?...", "Geldi mi?.. Dur!..")

    def test_saat_surum_oran_ve_zaman_kodu(self):
        self.var_yok("saat-yazımı", "Saat 14:30 gibi gel.", "Saat 14.30 gibi gel.")
        self.assertFalse(self.bulgular("Oran 7:15. Kare 00:07:15. Saat: 14:30.", "saat-yazımı"))
        for hatali, dogru in [
            ("13.00’da", "13.00’te"), ("13.00’den", "13.00’ten"),
            ("14.30'ye", "14.30'a"), ("13.00’i", "13.00’ü"),
            ("14.30’ün", "14.30’un"), ("00.00’de", "00.00’da"),
        ]:
            with self.subTest(saat=hatali):
                self.var_yok("saat-eki", f"Saat {hatali}", f"Saat {dogru}")
        self.assertFalse(self.bulgular("Sürüm 13.00’da değişti.", "saat-eki"))
        self.assertFalse(self.bulgular("v13.00’da değişti.", "saat-eki"))

    def test_baslik_yayin_bicimi_ve_cizgi_islevi(self):
        bulgu = self.bulgular("# Diyorlar Ki", "başlık-büyük-harf")[0]
        self.assertEqual((bulgu["tur"], bulgu["ornek"]), ("Ü", "Ki"))
        for baslik in ("# Diyorlar ki", "# DİYORLAR Kİ", "# Bugün Ve yarın ne değişecek?"):
            self.assertFalse(self.bulgular(baslik, "başlık-büyük-harf"))
        cizgiler = self.bulgular("Kapı \u2014 tam önümüzdeydi. Aralık 2\u20134.", "çizgi")
        self.assertEqual([b["ornek"] for b in cizgiler], ["\u2014", "\u2013"])
        self.assertTrue(all(b["tur"] == "Ü" for b in cizgiler))
        self.assertFalse(self.bulgular("Aralık 2-4.\n\u2014 Geldin mi?", "çizgi"))
        self.assertFalse(self.bulgular("Anlatıcı \u2014 Geldin mi?", "çizgi", "edebi"))
        self.assertFalse(self.bulgular("Anlatıcı \u2014 (Oturur.) Geldin mi?", "çizgi"))
        self.assertFalse(self.bulgular("Kısa \u2014 ara söz.", "yazım"))

    def test_markdown_kodu_veriyi_ve_aynen_alintiyi_korur(self):
        metin = (
            "---\nörnek: herşey\n---\n"
            "# Başlık\n\n"
            "~~~~python\nşuan\n~~~\nherkez\n~~~~\n\n"
            "```text\nyanlız\n```\n\n"
            "    şuan\n\tbirşey\n\n"
            "> Herşey orada.\n\n"
            "Durum | Örnek\n--- | ---\nA | zamanaşımı, herşey\n"
            "B | zaman aşımı, şuan\n\n"
            'Kaynakta “herşey” ve "şuan" geçiyor.\n'
            "``herşey ` şuan`` [Pekçok](https://ornek.invalid/herşey(a)) "
            "[bağlantı][birşey]\n\n"
            "[birşey]: https://ornek.invalid/herkez\n"
        )
        bulgular = self.bulgular(metin)
        self.assertEqual([(b["kimlik"], b["ornek"]) for b in bulgular], [("yazım", "Pekçok")])
        self.assertFalse(self.bulgular("> Kanunda zamanaşımı yazıyor.\n\nSüre zaman aşımına uğradı."))

    def test_cumle_ve_kelime_sayimi_ayni_kapsamda(self):
        rapor = denetle.analyze_text("# Bu başlığı sayma\n\nAçtım. Bekledim. Kapattım.")
        self.assertEqual((rapor["cumle_sayisi"], rapor["kelime_sayisi"]), (3, 3))
        rapor = denetle.analyze_text(
            "Başlık\n=======\n\nUzman Dr. Ece geldi. Oran 7:15 çıktı. Tamam\n\n- Bekle.\n- Dinle."
        )
        self.assertEqual(rapor["cumle_sayisi"], 5)
        self.assertNotIn("atesman", rapor)
        self.assertNotIn("cov", rapor)
        self.assertEqual(denetle.analyze_text("")["cumle_sayisi"], 0)

    def test_isaretli_kelimede_sayi_siniri_yok_yalniz_tekrar(self):
        # v4: işaretli kelimeye bütçe yok; yalnız aynı bağlayıcının yakın tekrarı bildirilir.
        kisa = "İş bitti, lakin kapı açık. Döneriz, zira içeride ışık var. Hâlbuki erken."
        self.assertFalse(self.bulgular(kisa, "işaretli-bütçe"))
        self.assertFalse(self.bulgular(kisa, "geçiş-tekrarı"))
        self.var_yok("geçiş-tekrarı", "Hâlbuki geldim. Halbuki görmedin. Hâlbuki bekledim.",
                     "Hâlbuki geldim. Ama görmedin. Oysa bekledim.")
        self.var_yok("geçiş-tekrarı", "Ama geldim. Ama bekledim. Ama geç kaldım.", "Ama geldim. Ama bekledim.")
        self.var_yok("geçiş-tekrarı", "Nitekim geldim. Nitekim gördüm. Nitekim kaldım.", "Nitekim geldim. Sonra kaldım.")

    def test_v4_kalip_kapanis_ve_tekduze_boy(self):
        self.var_yok("kalıp", "Bu özellik kritik bir rol oynamaktadır.", "Bu özellik sırayı belirler.")
        self.var_yok("kalıp", "Veriyi etkili bir şekilde yönetir.", "Veriyi hızlı yönetir.")
        self.var_yok("kalıp", "Bu bağlamda karar verildi.", "Bu yüzden karar verildi.")
        self.var_yok("kalıp-kapanış", "Kılavuz hazır. Sonuç olarak her şey yolunda.", "Sonuç olarak başladık. Kılavuz hazır.")
        tekduze = " ".join(["Bugün sabah erken saatte kalkıp kahvaltımı yaptım."] * 6)
        karisik = ("Kalktım. Bugün sabah erken saatte kalkıp uzun uzun kahvaltı yaptım ve sonra işe gittim. "
                   "Yoruldum. Akşam eve dönünce kitap okudum. Uyudum. Sabah yine aynı saatte kalktım ve yürüdüm.")
        self.var_yok("tekdüze-boy", tekduze, karisik)

    def test_icerik_tekrari_cekimi_duraklari_ve_ozel_adlari_gorur(self):
        self.var_yok("içerik-tekrarı", "Kutuyu açtım. Bu kutunun kapağı çıktı. Masada kutular kaldı.",
                     "Kutuyu açtım. Kapağı çıktı. Masada kutular kaldı.")
        self.var_yok("içerik-tekrarı", "Bir kitap aldım. Eski kitabı bıraktım. İki kitabın kapağı yırtık.",
                     "Bir kitap aldım. Kutuyu açtım. Eve döndüm. Kitabı okudum.")
        self.assertFalse(self.bulgular("Bir kuş uçtu. Bir gemi geçti. Bir zil çaldı.", "içerik-tekrarı"))
        self.assertFalse(self.bulgular("Ankara büyüdü. Ankara’da yağmur yağdı. Yine Ankara yola çıktı.", "içerik-tekrarı"))
        self.assertFalse(self.bulgular("Deniz geldi. Deniz oturdu. Deniz gülümsedi.", "içerik-tekrarı"))
        self.var_yok("cümle-açılışı", "İşte geldi. İşte burada! İŞTE gidiyor.", "İşte geldi. Burada durdu. İşte gidiyor.")

    def test_paragraf_basinda_gecis_yigilmasi(self):
        self.var_yok(
            "paragraf-geçişi",
            "Ancak, su ısınmadı.\n\nAyrıca, kapak açık.\n\nÖte yandan musluk kapalı.",
            "Ancak iki kişi geldi.\n\nAyrıca kapı açık.\n\nÖte yandan pencere kapalı.",
        )
        self.assertFalse(self.bulgular("Ayrıca yedim.\nÖte yandan doydum.\nDolayısıyla kalktım.", "paragraf-geçişi"))

    def test_kalip_ve_yigilma_isaretleri(self):
        self.var_yok("kalıp-açılış", "Elbette! Durumu konuşalım.", "Toplantıyı konuşalım. Elbette geliriz.")
        self.var_yok("kalıp", "Önemle belirtmek gerekir ki kapı açık.", "Kapıyı kapatmak gerekir.")
        self.var_yok("kalıp-kapanış", "Kılavuz hazır. Umarım faydalı olmuştur.", "Kılavuz hazır. Umarım yarın ulaşır.")
        self.var_yok("ulaç-yığılması", "Düşünerek, gözleyerek ve tartışarak ilerledi.", "Tarağı alıp düşünerek dışarı çıktı.")
        self.var_yok("makta-yığılması", "Çalışmaktadır ve beklemektedir. Sürmektedir. Bitti.",
                     "Çalışmaktadır ve beklemektedir. Bitti. Dönecektir. Bitmiştir.")
        self.assertFalse(self.bulgular("Çalışmaktadır. Beklemektedir. Bitti.", "makta-yığılması", "akademik"))

    def test_seslendirme_esikleri_ve_sicil(self):
        kisa = " ".join(["Sakin"] + ["bir"] * 23 + ["bekle."])
        uzun = kisa.replace("bekle.", "süre bekle.")
        self.var_yok("ses-cümle-boyu", uzun, kisa, "seslendirme")
        self.var_yok("ses-sayı", "%12,5 arttı.", "Yüzde on iki virgül beş arttı.", "seslendirme")
        self.var_yok("ses-ayraç", "(Yağmur başlar.) Kapı açılır.", "Yağmur başlar. Kapı açılır.", "seslendirme")
        self.var_yok("ses-kısaltma", "TDK ve Dr. Ece duyurdu.", "DİKKAT! Doktor Ece duyurdu.", "seslendirme")
        self.assertEqual(
            [b["ornek"] for b in self.bulgular("T.C. ibaresi ve 12 kg.", "ses-kısaltma", "seslendirme")],
            ["T.C.", "kg"],
        )
        self.assertFalse(self.bulgular("[buraya bak](https://ornek.invalid/7) ve `12`.",
                                      "ses-sayı", "seslendirme"))
        self.assertFalse(any(
            b["kimlik"].startswith("ses-")
            for b in self.bulgular(uzun + " TDK (bir not) yayımladı. Sayı 12.", sicil="blog")
        ))


class KomutSatiriTesti(unittest.TestCase):
    def calistir(self, *args, veri=b""):
        return subprocess.run(
            [sys.executable, "-I", str(BETIK), *args], input=veri,
            capture_output=True, check=False, timeout=10,
        )

    def test_stdin_json_ve_sicil_takma_adi(self):
        veri = "\ufeffŞu an 12 kitap var.".encode("utf-8")
        asil = self.calistir("-", "--sicil", "seslendirme", "--json", veri=veri)
        eski = self.calistir("-", "--register", "seslendirme", "--json", veri=veri)
        self.assertEqual((asil.returncode, eski.returncode), (0, 0))
        self.assertEqual(asil.stdout, eski.stdout)
        rapor = json.loads(asil.stdout.decode("utf-8"))
        self.assertEqual(rapor["sicil"], "seslendirme")
        self.assertEqual(rapor["bulgular"][0]["ornek"], "12")

    def test_dosya_ve_insan_okur_cikti(self):
        with tempfile.TemporaryDirectory() as klasor:
            yol = Path(klasor) / "Türkçe metin.txt"
            yol.write_bytes("Dün geldik.\r\nHerşey hazır.".encode("utf-8"))
            sonuc = self.calistir(str(yol))
        self.assertEqual(sonuc.returncode, 1)
        self.assertIn('2:1 [K]', sonuc.stdout.decode("utf-8"))
        self.assertIn('"Herşey"', sonuc.stdout.decode("utf-8"))
        self.assertEqual(sonuc.stderr, b"")

    def test_islup_bulgusu_cikisi_basarisiz_kilmaz(self):
        sonuc = self.calistir("-", "--json", veri="Elbette! Bekliyorum.".encode("utf-8"))
        self.assertEqual(sonuc.returncode, 0)
        self.assertEqual(json.loads(sonuc.stdout)["bulgular"][0]["tur"], "Ç")

    def test_gecersiz_utf8_dosya_ile_stdin_icin_ayni(self):
        girdi = b"Bozuk \xff"
        stdin = self.calistir("-", "--json", veri=girdi)
        with tempfile.TemporaryDirectory() as klasor:
            yol = Path(klasor) / "Bozuk metin.txt"
            yol.write_bytes(girdi)
            dosya = self.calistir(str(yol), "--json")
        for sonuc in (stdin, dosya):
            self.assertEqual(sonuc.returncode, 2)
            self.assertEqual(sonuc.stdout, b"")
            self.assertIn("geçerli UTF-8 değil", sonuc.stderr.decode("utf-8"))
        self.assertEqual(stdin.stderr, dosya.stderr)

    def test_eksik_dosya_ve_sicil_hatasi(self):
        with tempfile.TemporaryDirectory() as klasor:
            sonuc = self.calistir(str(Path(klasor) / "Olmayan metin.txt"))
        self.assertEqual(sonuc.returncode, 2)
        self.assertIn("Girdi okunamadı", sonuc.stderr.decode("utf-8"))
        self.assertEqual(self.calistir("-", "--sicil", "bilinmeyen").returncode, 2)
        self.assertEqual(
            denetle.SICILLER,
            ("sohbet", "blog", "teknik", "kurumsal", "resmi", "akademik", "edebi", "ux", "seslendirme", "sosyal"),
        )


if __name__ == "__main__":
    unittest.main()
