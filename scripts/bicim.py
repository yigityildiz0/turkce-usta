"""Kök sözlüğü ve ek dizilimiyle "bu biçim Türkçede kurulabilir mi" sorusunu yanıtlar.

Dilbilimsel ayrıştırma değildir: Amaç hızlı ve az yanlış alarmlı bir evet/hayır yanıtı ile
yazım önerisidir. Sözlük `sozluk/kokler.txt` dosyasıdır (bkz. sozluk_uret.py).

Ek kalıbı: A a/e, I ı/i/u/ü, D d/t, C c/ç, sondaki K k/ğ; (y) (n) (s) (ş) ünlüden sonra
kaynaştırma, (I) ünsüzden sonra ünlü; baştaki ! ünsüzden, ^ ünlüden, % r ve l'den sonra gelir.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

SOZLUK = Path(__file__).resolve().parent / "sozluk" / "kokler.txt"
UNLU = frozenset("aeıioöuü")
SERT = frozenset("çfhkpsşt")
_SAPKA = str.maketrans("âîû", "aiu")
_YUMUSAK = {"p": "b", "ç": "c", "t": "d", "k": "ğ"}
_DAR = {"a": "ı", "ı": "ı", "e": "i", "i": "i", "o": "u", "u": "u", "ö": "ü", "ü": "ü"}
_INCE = {"a": "e", "o": "ö", "u": "ü", "ı": "i"}


def _ekler(metin):
    """«kalıp:durum» çiftlerinden geçiş listesi kurar."""
    return [tuple(p.split(":")) for p in metin.split()]


_KOSAC = _ekler("(y)Im:SON1 sIn:SON1 (y)Iz:SON1 sInIz:SON1 DIr:DIR (y)DI:K2 (y)mIş:EV (y)sA:K2 (y)ken:SON")
_KOSAC_TAM = _KOSAC + _ekler("lAr:LAR")
_HAL = _ekler("(y)A:HAL (y)I:HAL (n)In:GEN DA:LOC DAn:ABL (y)lA:HAL CA:CA")
_HAL3 = _ekler("nA:HAL nI:HAL nIn:GEN ndA:LOC ndAn:ABL (y)lA:HAL ncA:CA")
_IYELIK = _ekler("(I)m:IY (I)n:IY (I)mIz:IY (I)nIz:IY")
_YAPIM = _ekler(
    "lIK:AD+ CI:AD+ CIK:AD+ lI:AD+ sIz:AD+ (I)ncI:AD+ (ş)Ar:AD+ DAş:AD+ (I)msI:AD+ sAl:AD+ "
    "!sI:SON cAğIz:AD+ CAsInA:SON (y)lAyIn:SON lArcA:CA lA:F+ lAn:F+ lAş:F+"
)
# Fiil çekimi. Geniş zaman eki köke göre seçildiği için ayrıca eklenir.
_ZAMAN = _ekler(
    "(y)AcAK:AD DI:K2 mIş:AD (y)An:AD DIK:AD (y)AsI:AD mAlI:YUK mAktA:YUK sA:SART "
    "(y)AyIm:SON (y)AlIm:SON (y)AsIn:SON (y)AsInIz:SON (y)A:ISTEK sIn:SON sInlAr:SON (y)In:SON (y)InIz:SON "
    "(y)Ip:SON (y)ArAk:SON (y)IncA:INCA DIkçA:SON (y)AlI:SON mAdAn:SON mAksIzIn:SON mAk:MASTAR "
    "mA:AD (y)Iş:AD (y)IcI:AD"
)
_OLUMLU = _ZAMAN + _ekler(
    "!Iyor:YUK mA:OLMZ mIyor:YUK (y)AmA:OLMZ (y)AmIyor:YUK "
    "(y)Abil:FI (y)Iver:FI (y)Adur:FI (y)Akal:FI (y)Agel:FI (y)Ayaz:FI (y)AmAdAn:SON (y)AmAksIzIn:SON"
)
_CATI = _ekler("DIr:FI+ ^t:FI+ %t:FI+ !Il:FI+ (I)n:FI+ (I)ş:FI+")
_CATI_KOK = _ekler("!Ir:FI+ !Ar:FI+ !It:FI+")  # yalnız kök fiile: geçir-, çıkar-, korkut-

# durum: (bitebilir mi, geçişler)
_DURUM = {
    "AD": (True, _ekler("lAr:COK (s)I:IY3 lArI:IY3") + _IYELIK + _HAL + _KOSAC + _YAPIM),
    "COK": (True, _ekler("I:IY3 cA:CA") + _IYELIK + _HAL + _KOSAC),
    "IY": (True, _HAL + _KOSAC_TAM),
    "IY3": (True, _HAL3 + _KOSAC_TAM),
    "KI": (True, _ekler("lAr:COK") + _HAL3 + _KOSAC),
    "HAL": (True, _KOSAC_TAM),
    "GEN": (True, _KOSAC_TAM + _ekler("ki:KI cA:SON")),
    "LOC": (True, _KOSAC_TAM + _ekler("ki:KI")),
    "ABL": (True, _KOSAC_TAM + _ekler("lIK:AD+ lI:AD+ lAş:F+")),
    "CA": (True, _KOSAC_TAM + _ekler("sInA:SON")),
    "YUK": (True, _KOSAC_TAM + _ekler("CAsInA:SON")),
    "SON": (True, []),
    "SON1": (True, _ekler("DIr:DIR")),
    "DIR": (True, _ekler("lAr:SON")),
    "K2": (True, _ekler("m:K2S n:K2S k:K2S nIz:K2S lAr:K2S (y)sA:K2 (y)DI:K2 (y)mIş:EV")),
    "K2S": (True, _ekler("(y)sA:K2 (y)DI:K2")),
    "EV": (True, _ekler("(y)Im:SON1 sIn:SON1 (y)Iz:SON1 sInIz:SON1 lAr:LAR DIr:DIR (y)sA:K2 CAsInA:SON")),
    "LAR": (True, _ekler("(y)DI:K2 (y)mIş:EV (y)sA:K2 DIr:SON (y)ken:SON")),
    "SART": (True, _ekler("m:K2S n:K2S k:K2S nIz:K2S lAr:LAR (y)DI:K2 (y)mIş:EV nA:SON nIzA:SON")),
    "ISTEK": (True, _ekler("(y)DI:K2 (y)mIş:EV lIm:SON")),
    "INCA": (True, _ekler("(y)A:SON")),
    "MASTAR": (True, _ekler("DA:LOC DAn:ABL lA:HAL lIK:AD+ sIzIn:SON") + _KOSAC),
    "OLMZ": (True, _ZAMAN + _ekler("z:AD m:YUK (y)Iz:YUK mAzlIK:AD (y)Abil:FI (y)Iver:FI")),
    "YOR": (False, _ekler("yor:YUK")),
}
_FIIL_DURUM = frozenset({"F", "Fr", "FA", "FI", "FI+", "F+"})


@lru_cache(maxsize=None)
def _gercekle(kalip, unlu, unluden, sert, son):
    """Kalıbı bağlama göre yüzey biçimlerine açar: ((yüzey, yeni ünlü, sonraki ek koşulu), ...)."""
    if kalip[0] == "!":
        if unluden:
            return ()
        kalip = kalip[1:]
    elif kalip[0] == "^":
        if not unluden:
            return ()
        kalip = kalip[1:]
    elif kalip[0] == "%":
        if son not in "rl":
            return ()
        kalip = kalip[1:]
    cikti = []
    i, n = 0, len(kalip)
    while i < n:
        c = kalip[i]
        if c == "(":
            ic = kalip[i + 1]
            i += 3
            if ic in "IA":
                if unluden:
                    continue
                c = ic
            elif unluden:
                cikti.append(ic)
                unluden, sert = False, ic in SERT
                continue
            else:
                continue
        else:
            i += 1
        if c == "A":
            c = "a" if unlu in "aıou" else "e"
        elif c == "I":
            c = _DAR[unlu]
        elif c == "D":
            c = "t" if sert else "d"
        elif c == "C":
            c = "ç" if sert else "c"
        elif c == "K":
            bas = "".join(cikti)
            return ((bas + "k", unlu, "C"), (bas + "ğ", unlu, "V"))
        cikti.append(c)
        unluden = c in UNLU
        sert = c in SERT
        if unluden:
            unlu = c
    return (("".join(cikti), unlu, ""),)


def _son_unlu(soz):
    for c in reversed(soz):
        if c in UNLU:
            return c
    return ""


class Sozluk:
    def __init__(self, yol=SOZLUK):
        self.kok = {}      # yüzey gövde -> [(durum, uyum ünlüsü, sonraki ek koşulu)]
        self.ozel = {}     # özel adlar, aynı yapı
        self.sik = set()
        self.standart_disi = set()
        standart = set()
        satirlar = Path(yol).read_text("utf-8").split("\n")
        # «ağız» gibi eşadlılarda ünlüsü düşmeyen giriş, «ağızı» yanlışını geçirmesin.
        duser = {s.partition(" ")[0] for s in satirlar if "d" in s.partition(" ")[2].partition("=")[0]}
        for satir in satirlar:
            if not satir:
                continue
            soz, _, bayrak = satir.partition(" ")
            bayrak, _, asil = bayrak.partition("=")
            hedef = self.kok
            if soz[0].isupper():
                hedef = self.ozel
                soz = soz.translate(str.maketrans("Iİ", "ıi")).lower()
            soz = soz.translate(_SAPKA)
            if "1" in bayrak:
                self.sik.add(soz)
            if "s" in bayrak:
                self.standart_disi.add(soz)
            else:
                standart.add(soz)
            if "d" not in bayrak and soz in duser and not soz.endswith(("mak", "mek")):
                continue
            if len(soz) == 2 and soz[0] not in UNLU and soz[1] in UNLU and soz not in ("su", "ne", "bu", "şu"):
                bayrak += "x"  # be, ge, he: harf ve ünlem adları yapım eki almaz
            if soz.endswith(("mak", "mek")) and len(soz) > 4 and "m" not in bayrak and hedef is self.kok:
                self._fiil(soz[:-3], bayrak)
            else:
                self._ad(hedef, soz, bayrak, asil.translate(_SAPKA))
        self.standart_disi -= standart
        self._ozel_durumlar()

    def _ekle(self, hedef, yuzey, durum, unlu, kosul=""):
        giris = (durum, unlu, kosul)
        liste = hedef.get(yuzey)
        if liste is None:
            hedef[yuzey] = [giris]
        elif giris not in liste:
            liste.append(giris)

    def _ad(self, hedef, soz, bayrak="", asil="", durum="AD"):
        unlu = _son_unlu(soz)
        if not unlu or "x" in bayrak:
            self._ekle(hedef, soz, "SON", unlu or "e")
            return
        if "h" in bayrak:
            unlu = _INCE.get(unlu, unlu)
        if "c" in bayrak:  # ayakkabı, zeytinyağı: iyelik ekini kendinde taşır
            self._ekle(hedef, soz, "IY3", unlu)
            if asil and asil != soz:
                self._ad(hedef, asil)
        yumusar = (soz[-1] in _YUMUSAK and "n" not in bayrak and hedef is self.kok
                   and ("v" in bayrak or ("h" not in bayrak and (
                       soz.endswith("nk") or sum(c in UNLU for c in soz) > 1))))
        yumusak = "g" if soz.endswith("nk") else _YUMUSAK.get(soz[-1], soz[-1])
        if "k" in bayrak:
            self._ekle(hedef, soz, durum, unlu, "C")
            son = yumusak if yumusar else soz[-1]
            self._ekle(hedef, soz[:-1] + son + son, durum, unlu, "V")  # hak → hakkı, zıt → zıddı
        elif "d" in bayrak and len(soz) > 2 and soz[-2] in UNLU:
            self._ekle(hedef, soz, durum, unlu, "C")
            self._ekle(hedef, soz[:-2] + (yumusak if yumusar else soz[-1]), durum, unlu, "V")
        elif yumusar:
            self._ekle(hedef, soz, durum, unlu, "C")
            self._ekle(hedef, soz[:-1] + yumusak, durum, unlu, "V")
        else:
            self._ekle(hedef, soz, durum, unlu)
            if soz.endswith("og") and sum(c in UNLU for c in soz) > 1:  # katalog → kataloğu
                self._ekle(hedef, soz[:-1] + "ğ", durum, unlu, "V")

    def _fiil(self, govde, bayrak):
        unlu = _son_unlu(govde)
        if not unlu:
            return
        if govde[-1] in UNLU:
            durum = "Fr"
        elif "i" in bayrak or ("a" not in bayrak and sum(c in UNLU for c in govde) > 1):
            durum = "FI"
        else:
            durum = "FA"
        if "v" in bayrak and govde[-1] in _YUMUSAK:
            self._ekle(self.kok, govde, durum, unlu, "C")
            self._ekle(self.kok, govde[:-1] + _YUMUSAK[govde[-1]], durum, unlu, "V")
        else:
            self._ekle(self.kok, govde, durum, unlu)
        if "d" in bayrak and len(govde) > 2 and govde[-2] in UNLU:
            self._ekle(self.kok, govde[:-2] + govde[-1], durum, unlu, "V")
        if govde[-1] in UNLU:  # -yor önünde daralma: başla-yor değil başlıyor
            dar = govde
            if govde[-1] in "ae":
                dar = govde[:-1] + _DAR[_son_unlu(govde[:-1]) or govde[-1]]
            self._ekle(self.kok, dar, "YOR", _son_unlu(dar))
        if govde in ("de", "ye"):
            self._ekle(self.kok, govde[0] + "i", "Fr", "i", "Y")

    def _ozel_durumlar(self):
        k = self.kok
        for soz in "o bu şu kendi hepsi birisi birbiri bazısı çoğu kimisi öbürü diğeri hiçbiri birçoğu".split():
            unlu = _son_unlu(soz)
            self._ekle(k, soz, "IY3", unlu)
            self._ekle(k, soz, "AD", unlu)
        for soz in "camii sanayii bayii mevkii müdafii terfii".split():  # tamlanan eki kaynaştırmasız
            self._ekle(k, soz, "IY3", "i")
        for soz in "bunlar şunlar onlar birbir".split():
            self._ekle(k, soz, "AD", _son_unlu(soz))
        for soz in "nesile şehire".split():  # nesilden nesile, şehirden şehire
            self._ekle(k, soz, "SON", "e")
        self._ekle(k, "dahaki", "KI", "i")
        for soz in "bana sana".split():
            self._ekle(k, soz, "HAL", "a")
        for soz in "benim bizim".split():
            self._ekle(k, soz, "GEN", "i")
        for soz in "bura ora şura nere içer dışar".split():
            self._ekle(k, soz, "AD", _son_unlu(soz))
        for soz, unlu in (("suy", "u"), ("ney", "e")):
            self._ekle(k, soz, "AD", unlu, "V")
        for soz in "mı mi mu mü".split():
            self._ekle(k, soz, "YUK", soz[-1])
        for soz in ("idi idim idin idik idiniz idiler ise isem isen isek iseniz iseler "
                    "imiş imişim imişsin imişler iken").split():
            self._ekle(k, soz, "SON", "i")
        for soz in "dün bugün öbür gün".split():
            self._ekle(k, soz + "kü", "KI", "ü")
        for soz in "yarın şimdi sabah akşam gece önce sonra evvel demin geçen kadar zaman yıl ay hafta ileri an".split():
            self._ekle(k, soz + "ki", "KI", "i")

    def terim_ekle(self, soz):
        """Kullanıcının kendi sözlüğünden bir gövde."""
        soz = soz.translate(str.maketrans("Iİ", "ıi")).lower().translate(_SAPKA)
        if soz.endswith(("mak", "mek")) and len(soz) > 4:
            self._fiil(soz[:-3], "")
        elif soz:
            self._ad(self.kok, soz)
            self._ad(self.kok, soz, "n")
        self.gecerli.cache_clear()

    # ------------------------------------------------------------------ çözümleme

    def _coz(self, soz, i, durum, unlu, kosul, derinlik, bellek):
        anahtar = (i, durum, unlu, kosul, derinlik)
        sonuc = bellek.get(anahtar)
        if sonuc is not None:
            return sonuc
        bellek[anahtar] = False
        fiil = durum in _FIIL_DURUM
        if fiil:
            gecisler = _OLUMLU + _CATI if derinlik < 5 else _OLUMLU
            aor = {"F": "!Ir", "FI": "!Ir", "FI+": "!Ir", "F+": "!Ir", "FA": "!Ar", "Fr": "^r"}[durum]
            gecisler = gecisler + [(aor, "AD")]
            if aor != "^r":
                gecisler.append(("^r", "AD"))
            if durum in ("FA", "FI", "Fr") and derinlik == 0:
                gecisler += _CATI_KOK
            biter = True
        else:
            biter, gecisler = _DURUM[durum]
        if i == len(soz):
            sonuc = biter and kosul not in ("V", "Y")
        else:
            sonuc = False
            son = soz[i - 1]
            unluden, sert, sirada = son in UNLU, son in SERT, soz[i]
            for kalip, hedef in gecisler:
                for yuzey, yeni_unlu, yeni_kosul in _gercekle(kalip, unlu, unluden, sert, son):
                    if not yuzey or not soz.startswith(yuzey, i):
                        continue
                    if kosul and ((kosul == "V" and sirada not in UNLU) or (kosul == "C" and sirada in UNLU)
                                  or (kosul == "Y" and sirada != "y")):
                        continue
                    d = derinlik
                    if hedef[-1] == "+":
                        if d >= 6:
                            continue
                        d += 1
                        hedef_adi = "AD" if hedef == "AD+" else hedef
                    else:
                        hedef_adi = hedef
                    if self._coz(soz, i + len(yuzey), hedef_adi, yeni_unlu, yeni_kosul, d, bellek):
                        sonuc = True
                        break
                if sonuc:
                    break
        bellek[anahtar] = sonuc
        return sonuc

    def _ara(self, soz, sozlukler, durumlar=None):
        bellek = {}
        for i in range(len(soz), 0, -1):
            govde = soz[:i]
            for sozluk in sozlukler:
                for durum, unlu, kosul in sozluk.get(govde, ()):
                    if durumlar is not None and durum not in durumlar:
                        continue
                    if self._coz(soz, i, durum, unlu, kosul, 0, bellek):
                        return govde
        return None

    @lru_cache(maxsize=60000)
    def gecerli(self, soz, ozel=False):
        """Küçük harfli sözcüğün çözümlenen gövdesini, çözümlenemezse None döndürür."""
        soz = soz.translate(_SAPKA)
        if soz.endswith(("lararası", "lerarası")) and self._ara(soz[:-4], (self.kok,)):
            return soz[:-4]  # kıtalararası, milletlerarası
        return self._ara(soz, (self.kok, self.ozel) if ozel else (self.kok,))

    def ek_uyar(self, govde, ek):
        """Verilen ad gövdesine bu ek dizisi ünlü ve ünsüz uyumuyla eklenebilir mi."""
        return self._coz(govde + ek, len(govde), "AD", _son_unlu(govde), "", 0, {})

    def ad_govdesi_mi(self, soz):
        return any(d not in _FIIL_DURUM for d, _, _ in self.kok.get(soz.translate(_SAPKA), ()))

    def fiil_kok_mu(self, soz):
        """Yalın fiil gövdesi mi (emir kipi: gel, yaz)."""
        return any(d in _FIIL_DURUM for d, _, _ in self.kok.get(soz.translate(_SAPKA), ()))

    def fiil_mi(self, soz):
        return self._ara(soz.translate(_SAPKA), (self.kok,), ("Fr", "FA", "FI", "YOR")) is not None


# ---------------------------------------------------------------------- öneriler

_ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"
_KARISAN = {frozenset(p) for p in ("gğ", "ıi", "oö", "uü", "sş", "cç")}
_ASCII = {"c": "ç", "g": "ğ", "i": "ı", "o": "ö", "s": "ş", "u": "ü"}
UYUM_CEVIR = str.maketrans("aeıiouöü", "eaiıöüou")  # a↔e, ı↔i, o↔ö, u↔ü
_SIRALAR = ("qwertyuıopğü", "asdfghjklşi", "zxcvbnmöç")
_KOMSU = {
    frozenset((a, b)) for sira in _SIRALAR for a, b in zip(sira, sira[1:])
}


def _adaylar(soz):
    """Bir düzenleme uzaklığındaki biçimler ve ağırlıkları."""
    adaylar = {}

    def ekle(aday, bedel):
        if aday != soz and bedel < adaylar.get(aday, 9):
            adaylar[aday] = bedel

    n = len(soz)
    for i in range(n + 1):
        bas, kalan = soz[:i], soz[i:]
        if kalan:
            c = kalan[0]
            ikiz = c in (bas[-1:], kalan[1:2])
            ekle(bas + kalan[1:], 0.45 if ikiz else 0.6 if c in "yhğ" else 0.9)
            for d in _ALFABE:
                if d != c:
                    cift = frozenset((c, d))
                    ekle(bas + d + kalan[1:], 0.3 if cift in _KARISAN else 0.7 if cift in _KOMSU else 1.0)
            if len(kalan) > 1:
                ekle(bas + kalan[1] + c + kalan[2:], 0.55)
        for d in _ALFABE:
            ikiz = d in (bas[-1:], kalan[:1])
            ekle(bas + d + kalan, 0.4 if ikiz else 0.6 if d in "yhğ" else 0.9)
    # Türkçe harfsiz yazılmış sözcük (cocuk, sovalye): birden çok harf birlikte yanlış olabilir.
    yerler = [i for i, c in enumerate(soz) if c in _ASCII]
    if 1 < len(yerler) <= 6:
        for maske in range(1, 1 << len(yerler)):
            harfler = list(soz)
            for j, i in enumerate(yerler):
                if maske >> j & 1:
                    harfler[i] = _ASCII[harfler[i]]
            ekle("".join(harfler), 0.45)
    # Ek baştan sona yanlış uyumla yazılmış (okullerde): gövdeden sonrasını birlikte çevir.
    for i in range(2, n - 1):
        ekle(soz[:i] + soz[i:].translate(UYUM_CEVIR), 0.5)
    return adaylar


def oner(sozluk, soz, en_cok=3, ozel=False):
    """En olası yazımlar: [(bedel, biçim)], en iyisi başta."""
    bulunan = []
    for aday, bedel in _adaylar(soz).items():
        govde = sozluk.gecerli(aday, ozel)
        if govde and govde not in sozluk.standart_disi:
            # Kısa gövdeye uzun ek zinciri takılmış aday, sözlükteki uzun gövdeden zayıftır.
            ceza = 0.02 * (len(aday) - len(govde)) - (0.15 if govde in sozluk.sik else 0)
            bulunan.append((bedel + ceza, bedel, aday))
    for i in range(2, len(soz) - 1):
        sol, sag = soz[:i], soz[i:]
        if sozluk.gecerli(sag) and sol in sozluk.kok and sol in sozluk.sik:
            bulunan.append((0.75, 0.8, f"{sol} {sag}"))
    bulunan.sort()
    return [(bedel, aday) for _, bedel, aday in bulunan[:en_cok]]
