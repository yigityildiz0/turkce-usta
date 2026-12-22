#!/usr/bin/env python3
"""Türkçe metni çevrim dışı tarar ve bulguları özgün konumlarıyla bildirir.

Çıkış kodu 0 kesin hata bulunmadığını, 1 kesin yazım hatası bulunduğunu,
2 ise CLI veya girdi hatasını gösterir. Satır ve sütun numaraları 1'den
başlar. Sütunlar özgün Unicode karakterlerine göre sayılır.

Markdown'da kod, tablo, bağlantı hedefi ve aynen alıntı korunur. Başlıklar
yazım denetimine girer. Cümle sınırı, kök ve özel ad tanıma yaklaşık
çalışır. Üslup bulguları editörlük önerisidir. Betik yazarlık veya olgu
sadakati hakkında karar vermez.
"""

from __future__ import annotations

import argparse
from bisect import bisect_right
from collections import defaultdict
import json
from pathlib import Path
import re
import sys
import unicodedata


SICILLER = (
    "sohbet", "blog", "teknik", "kurumsal", "resmi",
    "akademik", "edebi", "ux", "seslendirme", "sosyal",
)

_HARF = r"[^\W\d_]"
_SAYI = r"\b\d+(?:[.,:/]\d+)*(?!\w)"
_KELIME = re.compile(rf"{_HARF}+(?:['’ʼ]{_HARF}+)?|{_SAYI}")
_BUYUK = "A-ZÇĞİÖŞÜÂÎÛ"
_DONUSUM = str.maketrans("Iİ’‘ʼ", "ıi'''")
_MASK = "\0"


def _tr_kucult(metin: str) -> str:
    return metin.translate(_DONUSUM).lower()


class Metin:
    """NFC biçimindeki her karakteri özgün metindeki aralığıyla eşler."""

    def __init__(self, asil: str):
        self.asil = asil
        self.konumlar = []
        self.satir_baslari = []
        satirlar = []
        offset = 0
        for ham in asil.splitlines(keepends=True):
            self.satir_baslari.append(offset)
            satir = ham.splitlines()[0]
            if unicodedata.is_normalized("NFC", satir):
                satirlar.append(satir)
                self.konumlar.extend((i, i + 1) for i in range(offset, offset + len(satir)))
            else:
                bas = 0
                for son in range(1, len(satir) + 1):
                    if son == len(satir) or not unicodedata.combining(satir[son]):
                        parca = unicodedata.normalize("NFC", satir[bas:son])
                        satirlar.append(parca)
                        self.konumlar.extend([(offset + bas, offset + son)] * len(parca))
                        bas = son
            satirlar.append("\n")
            self.konumlar.append((offset + len(satir), offset + len(ham)))
            offset += len(ham)
        self.duz = "".join(satirlar)

    def bulgu(self, kimlik, tur, mesaj, bas, son):
        ilk = self.konumlar[bas][0]
        son = self.konumlar[son - 1][1]
        satir = bisect_right(self.satir_baslari, ilk)
        return {
            "kimlik": kimlik,
            "tur": tur,
            "satir": satir,
            "sutun": ilk - self.satir_baslari[satir - 1] + 1,
            "mesaj": mesaj,
            "ornek": self.asil[ilk:son],
        }


_CIT = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
_BASLIK = re.compile(r"^ {0,3}#{1,6}(?:[ \t]+|$)")
_ALT_BASLIK = re.compile(r"^ {0,3}(?:=+|-+)[ \t]*$")
_AYRAC = re.compile(r"^ {0,3}(?:(?:\*[ \t]*){3,}|(?:-[ \t]*){3,}|(?:_[ \t]*){3,})$")
_LISTE = re.compile(r"^ {0,3}(?:[-+*]|\d{1,9}[.)])[ \t]+(?:\[[ xX]\][ \t]+)?")
_TABLO_AYRAC = re.compile(r"^\s*\|?\s*:?-{3,}:?(?:\s*\|\s*:?-{3,}:?)*\s*\|?\s*$")
_SATIR_ICI = (
    re.compile(r"(?<!`)(`+)(?!`)[^\n]*?(?<!`)\1(?!`)"),
    re.compile(r"<!--[\s\S]*?-->"),
    re.compile(r"(?<=\])\((?:[^()\n\0]|\([^()\n\0]*\))*\)|(?<=\])\[[^\]\n]*\]"),
    re.compile(r"<(?:https?://|mailto:)[^>\n]+>"),
    re.compile(r"(?:https?://|www\.)[^\s<>\0]+(?<![.,!?;:)\"”\]])"),
    re.compile(r"\b[\w.+-]+@[\w.-]+\.[^\W\d_]+\b"),
    re.compile(r'“[^”\0]*”|«[^»\0]*»|"(?:\\[^\n]|[^"\\\n\0])*"'),
)


def _satir_izleri(satirlar):
    """Her satırın Markdown türünü ve varsa içerik başlangıcını verir."""
    yaml_son = None
    if satirlar and satirlar[0].strip() == "---":
        yaml_son = next(
            (i for i, s in enumerate(satirlar[1:], 1) if s.strip() in {"---", "..."}),
            None,
        )

    izler = []
    cit = ""
    tabloda = False
    for i, satir in enumerate(satirlar):
        if yaml_son is not None and i <= yaml_son:
            izler.append(("atla", 0))
            continue
        aday = _CIT.match(satir)
        if cit:
            if aday and aday[1].startswith(cit) and not aday[2].strip():
                cit = ""
            izler.append(("atla", 0))
            continue
        if aday and (aday[1][0] == "~" or "`" not in aday[2]):
            cit = aday[1]
            izler.append(("atla", 0))
            continue
        if not satir.strip() or re.match(r"^(?: {4}| {0,3}\t| {0,3}>| {0,3}\[[^\]]+\]:)", satir):
            tabloda = False
            izler.append(("atla", 0))
            continue
        sonraki = satirlar[i + 1] if i + 1 < len(satirlar) else ""
        if "|" in satir and (tabloda or satir.lstrip().startswith("|") or _TABLO_AYRAC.fullmatch(sonraki)):
            tabloda = True
            izler.append(("atla", 0))
            continue
        tabloda = False
        baslik = _BASLIK.match(satir)
        liste = _LISTE.match(satir)
        if baslik:
            izler.append(("başlık", baslik.end()))
        elif _AYRAC.fullmatch(satir) or _ALT_BASLIK.fullmatch(satir):
            izler.append(("atla", 0))
        elif liste:
            izler.append(("liste", liste.end()))
        elif _ALT_BASLIK.fullmatch(sonraki):
            izler.append(("başlık", 0))
        else:
            izler.append(("düz", 0))
    return izler


def _bolgeler(duz: str):
    satirlar = duz.split("\n")[:-1]
    izler = _satir_izleri(satirlar)
    maskeli = []
    baslar = []
    offset = 0
    for satir, (tur, bas) in zip(satirlar, izler):
        baslar.append(offset)
        maskeli.append((_MASK * len(satir) if tur == "atla" else _MASK * bas + satir[bas:]) + "\n")
        offset += len(satir) + 1
    govde = "".join(maskeli)
    for desen in _SATIR_ICI:
        govde = desen.sub(lambda m: re.sub(r"[^\n]", _MASK, m[0]), govde)

    paragraflar = []
    basliklar = []
    bas = son = None
    for i, (tur, sira) in enumerate(izler):
        ilk = baslar[i] + sira
        bitis = baslar[i] + len(satirlar[i])
        gorunen = govde[ilk:bitis].strip(_MASK + " \t")
        if tur != "düz" or not gorunen:
            if bas is not None:
                paragraflar.append((bas, son))
                bas = son = None
        if gorunen and tur == "başlık":
            basliklar.append((ilk, bitis))
        elif gorunen and tur in {"liste", "düz"}:
            if bas is None:
                bas = ilk
            son = bitis
    if bas is not None:
        paragraflar.append((bas, son))
    return govde, paragraflar, basliklar


_CUMLE_SONU = re.compile(r"""[.!?…]+[”"’')\]]*(?=\s|\0|$)""")
_UNVAN_KISALTMASI = r"(?:prof|doç|dr|av|sn|yrd|no)\."
_DIGER_KISALTMA = r"(?:vb|vd|bk|bkz|örn|çev|haz|sf|s)\."
_NOKTALI_KISALTMA = re.compile(rf"\b(?:{_UNVAN_KISALTMASI}|{_DIGER_KISALTMA})")


def _cumleler(govde, paragraflar):
    """Tek kelimeli cümleleri ve noktasız son cümleyi de sayar."""
    for offset, son in paragraflar:
        parca = govde[offset:son]
        bas = 0
        for isaret in _CUMLE_SONU.finditer(parca):
            if isaret[0] == ".":
                sol = parca[bas:isaret.end()]
                kalan = parca[isaret.end():].lstrip()
                if kalan:
                    kucuk_sol = _tr_kucult(sol)
                    if re.search(rf"\b{_UNVAN_KISALTMASI}$", kucuk_sol):
                        continue
                    if re.search(rf"(?:\b[{_BUYUK}]\.){{2,}}$", sol):
                        continue
                    if kalan[0].islower() and re.search(rf"(?:\b{_DIGER_KISALTMA}|\b\d+\.)$", kucuk_sol):
                        continue
            ilk = _KELIME.search(parca, bas, isaret.end())
            if ilk:
                yield offset + ilk.start(), offset + isaret.end()
            bas = isaret.end()
        ilk = _KELIME.search(parca, bas)
        if ilk:
            yield offset + ilk.start(), son


# [TDK, bazı kelime ve ekler](https://yazim.tdk.gov.tr/content/03-bazi-kelime-ve-eklerin-yazilisi.html)
# [TDK, birleşik kelimeler](https://yazim.tdk.gov.tr/content/06-birlesik-kelimelerin-yazilisi.html)
# [TDK, ses uyumları](https://yazim.tdk.gov.tr/content/02-sesler-ve-ses-uyumlari.html)
# [Güncel Türkçe Sözlük](https://sozluk.gov.tr/)
_YAZIM = {
    "herkez": "herkes", "yanlız": "yalnız", "yalnış": "yanlış",
    "herşey": "her şey", "birşey": "bir şey", "hiçbirşey": "hiçbir şey",
    "herşeyi": "her şeyi", "birşeyi": "bir şeyi", "birşeyler": "bir şeyler",
    "şuan": "şu an", "şuanda": "şu anda", "şuanki": "şu anki",
    "pekçok": "pek çok", "birsürü": "bir sürü",
    "bir kaç": "birkaç", "yanısıra": "yanı sıra", "peşisıra": "peşi sıra",
    "haftasonu": "hafta sonu", "yurtiçi": "yurt içi", "yurtdışı": "yurt dışı",
    "veritabanı": "veri tabanı", "altyazı": "alt yazı", "önsöz": "ön söz",
    "doğalgaz": "doğal gaz", "kuruyemiş": "kuru yemiş",
    "çevrimiçi": "çevrim içi", "çevrimdışı": "çevrim dışı",
    "günbatımı": "gün batımı", "gümbatımı": "gün batımı",
    "hâli hazırda": "hâlihazırda", "hali hazırda": "hâlihazırda",
    "halihazırda": "hâlihazırda", "döküman": "doküman", "stajer": "stajyer",
    "eksoz": "egzoz", "ahçı": "aşçı", "kılavuz": "kılavuz",
    "klavuz": "kılavuz", "şarz": "şarj", "süpriz": "sürpriz",
    "şöför": "şoför", "insiyatif": "inisiyatif", "orjinal": "orijinal",
    "traş": "tıraş", "tesbit": "tespit", "tehtid": "tehdit",
    "espiri": "espri", "restorant": "restoran", "vejeteryan": "vejetaryen",
    "hukuğu": "hukuku", "evrağı": "evrakı", "başlıyacak": "başlayacak",
    "gelmiyen": "gelmeyen", "demiyen": "demeyen", "yemiyen": "yemeyen",
    "ombaşı": "onbaşı", "bimbaşı": "binbaşı", "sombahar": "sonbahar",
    "kağıt": "kâğıt", "rüzgar": "rüzgâr", "dükkan": "dükkân", "hikaye": "hikâye",
    "mahkum": "mahkûm", "lâzım": "lazım", "lâyık": "layık",
    "omuz omza": "omuz omuza", "burun burna": "burun buruna",
    "nesilden nesle": "nesilden nesile", "tabiki": "tabii ki",
    "demekki": "demek ki", "bilmemki": "bilmem ki", "iyiki": "iyi ki",
    "gidip te": "gidip de", "gelip te": "gelip de",
    "no'lu": "No.lu", "nolu": "No.lu",
    "geldinmi": "geldin mi", "gittinmi": "gittin mi", "yaptınmı": "yaptın mı",
    "olurmu": "olur mu", "görecekmisin": "görecek misin",
}
# Yer tutucu, ürün tanımlayıcısı ve uzun çizgili birleşikleri kökten eşleme.
_BIRLESIKLER = (
    (r"\b(?:vaad|vaat)\s+et(?:mek|ti\w*|miş\w*|me\w*|ecek\w|iyor\w*|tiğ\w*)\b", "vadetmek"),
    (r"\bgasp\s+et(?:mek|ti\w*|miş\w*|me\w*|ecek\w*|iyor\w*|tiğ\w*)\b", "gasbetmek"),
    (r"\b(?:terket|farket|arzet|haket)(?:mek|ti\w*|miş\w*|me\w*|ecek\w*|iyor\w*|tiğ\w*)\b",
     "terk etmek, fark etmek, arz etmek veya hak etmek"),
    (r"\bvaz\s+geç(?:mek|ti\w*|miş\w*|me\w*|ecek\w*|iyor\w*|tiğ\w*)\b", "vazgeçmek"),
)
_YAZIM_DESENI = re.compile(
    r"(?<![\w'@#/-])(?:"
    + "|".join(re.escape(k).replace(r"\ ", r"\s+") for k in sorted(_YAZIM, key=len, reverse=True))
    + r")(?![\w'@#/-])"
)
_HIC_BIR = re.compile(r"\bhiç\s+bir\b")
_SORU = re.compile(r"\b(?:m[ıiuü](?:s[ıiuü]n[ıiuü]z|s[ıiuü]n|y[ıiuü]m|y[ıiuü]z|yd[ıiuü])?)\b|\?")
_SAYMA = re.compile(r"\s+(?:bardak|fincan|tane|tek|dilim|gün|hafta|ay|yıl|saat|dakika|kere|kez|defa|çift|\d+)\b")

# Yada taşı tarihî bir terimdir. Yad adının çekimi de aynı yazılabilir.
# [TDK, tarihî kullanım](https://tdk.gov.tr/wp-content/uploads/2016/12/1-%20Atilla%20BA%C4%9ECI%20_%20T%C3%BCrk%20K%C3%BClt%C3%BCr%C3%BCnde%20Kurdun%20Kutsiyetinin%20%C5%9Eaman%20Mitlerindeki%20Yeri.pdf#page=5)
# [GTS, yad](https://sozluk.gov.tr/kelime/yad)
_YADA = re.compile(r"\b yada \b".replace(" ", ""))
_YADA_KALIP = re.compile(r"\b(?:şöyle\s+yada\s+böyle|öyle\s+yada\s+böyle|az\s+yada\s+çok|er\s+yada\s+geç)\b")
_YADA_SONRA = re.compile(r"^\s+(?:taş\w*|inana\w*|inanı\w*|inanm\w*|başvur\w*|deni\w*|döne\w*|dönü\w*|dönd\w*)\b")
_YADA_ONCE = re.compile(r"\b(?:bir|bu|şu|o|eski|yabancı)\s+$")

# [TDK, sayılar](https://yazim.tdk.gov.tr/content/04-sayilarin-yazilisi.html)
# [TDK, kısaltmalar](https://yazim.tdk.gov.tr/content/11-kisaltmalar.html)
# [TDK, noktalama ve kesme](https://yazim.tdk.gov.tr/content/09-noktalama-isaretleri.html)
_SAAT = r"(?:[01]?\d|2[0-3])"
_DAKIKA = r"[0-5]\d"
_SAAT_EKI = re.compile(rf"(?<![\w.,:])({_SAAT})\.({_DAKIKA})'({_HARF}+)\b")
_SAAT_IKI_NOKTA = re.compile(rf"\bsaat[ \t]+({_SAAT}):({_DAKIKA})(?![\d.:])")
_SURUM = re.compile(r"\b(?:sürüm(?:ü)?|versiyon(?:u)?|yama(?:sı)?|zaman kodu)\s*$")
_YUZDE = re.compile(r"[%‰][ \t]*\d+(?:[.,]\d+)*")
_YUZDE_BICIMI = re.compile(r"[%‰](?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d+)?")
_SIRA = re.compile(r"(?<!\w)\d+\s*\.\s*'[ıiuü]?nc[ıiuü]\b")
_KURUM = re.compile(r"\b(?:türk\s+dil\s+kurumu|türkiye\s+büyük\s+millet\s+meclisi|danışma\s+kurulu)'(?:n[ıiuü]n|n[aeıiuü]|nd[ae]n?|yl[ae])\b")
_AB_KESME = re.compile(r"\bavrupa\s+birliği(n(?:[aeıiuü]|[ıiuü]n|d[ae]n?))\b")
_KISALTMA_OKUNUSU = {
    "TDK": "ke", "TBMM": "me", "THY": "ye", "SSK": "ke",
    "HMK": "ke", "CMK": "ke", "TMK": "ke", "TCK": "ke",
    "kg": "kilogram", "cm": "santimetre", "mm": "milimetre",
}
_KISALTMA_ADLARI = {_tr_kucult(ad): ad for ad in _KISALTMA_OKUNUSU}
_KISALTMA_EKI = re.compile(
    r"\b(" + "|".join(_KISALTMA_ADLARI) + rf")'({_HARF}+)\b"
)
# [TDK, büyük harfler](https://yazim.tdk.gov.tr/content/05-buyuk-harflerin-kullanildigi-yerler.html)
_TARIH = re.compile(
    r"(?<![\w.,])\d{1,2}\s+(ocak|şubat|mart|nisan|mayıs|haziran|temmuz|ağustos|eylül|ekim|kasım|aralık)\s+[12]\d{3}"
    r"(?:\s+(pazartesi|salı|çarşamba|perşembe|cuma|cumartesi|pazar)(?!\s+gün(?:ler|k))\b)?"
)
# Yalnız ilk harfi büyük adlar. Kısaltma (ABD'li) ve sayı (2000'li) kesmeyi korur.
_YAPIM_KESMESI = re.compile(
    r"\b(?:[A-ZÇĞİÖŞÜ][a-zçğıöşüâîû]+['’]l(?:[ıiuü]|[ae]r)(?:\b|(?=[ıiuündklt]))"
    r"|(?:Türk|İngiliz|Alman|Fransız|Rus|Arap|İspanyol|İtalyan|Japon|Çin|Kürt|Fars|Yunan)[çc][ea]['’])[a-zçğıöşü]*"
)
_VE_VIRGULU = re.compile(r",\s+ve\b")
# Noktalı virgül iç virgüllü öbekleri ayırır; tek başına duran bağ sözünü ayırmaz.
_BAG_NOKTALI = re.compile(r"\b(?:bu\s+(?:nedenle|sebeple|yüzden|bağlamda|doğrultuda)|buna\s+göre|dolayısıyla|ayrıca|örneğin)\s*;")
_TEKNIK_EK = re.compile(r"\b(?:ap[ıi]['’](?:ya|yı|da)|url['’](?:ı|da)|g[ıi]thub['’](?:ta|de)|cache['’](?:yi|de|a)|queue['’](?:yi|de))\b")
_EKLER = (
    frozenset("a e ya ye na ne".split()),
    frozenset("ı i u ü yı yi yu yü nı ni nu nü".split()),
    frozenset("ın in un ün nın nin nun nün".split()),
    frozenset("da de ta te".split()),
    frozenset("dan den tan ten".split()),
    frozenset("la le yla yle".split()),
)
_BIRLER = "sıfır bir iki üç dört beş altı yedi sekiz dokuz".split()
_ONLAR = "sıfır on yirmi otuz kırk elli".split()


def _uygun_ek(okunus, ek):
    son_unlu = next(harf for harf in reversed(okunus) if harf in "aeıioöuü")
    genis = "a" if son_unlu in "aıou" else "e"
    dar = dict(zip("aıe iouöü".replace(" ", ""), "ııiiuuüü"))[son_unlu]
    kaynastirma = "y" if okunus[-1] in "aeıioöuü" else ""
    tamlayan = "n" if kaynastirma else ""
    dis = "t" if okunus[-1] in "fstkçşhp" else "d"
    bicimler = (
        kaynastirma + genis, kaynastirma + dar, tamlayan + dar + "n",
        dis + genis, dis + genis + "n", kaynastirma + "l" + genis,
    )
    return next((bicim for grup, bicim in zip(_EKLER, bicimler) if ek in grup), ek)


def _yazim_bulgulari(parca, offset, ekle):
    kucuk = _tr_kucult(parca)

    def bildir(kimlik, m, mesaj, tur="K"):
        ekle(kimlik, tur, mesaj, offset + m.start(), offset + m.end())

    for m in _YAZIM_DESENI.finditer(kucuk):
        anahtar = " ".join(m[0].split())
        if anahtar != _YAZIM[anahtar]:
            bildir("yazım", m, f"Standart yazım «{_YAZIM[anahtar]}».")
    for desen, bicim in _BIRLESIKLER:
        for m in re.finditer(desen, kucuk):
            bildir("birleşik-fiil", m, f"Fiilin yazımını «{bicim}» örneğine göre düzelt.")
    for m in _KURUM.finditer(kucuk):
        bildir("kurum-kesmesi", m, "Bu kurum adına gelen eki kesmesiz yaz.")
    for m in _AB_KESME.finditer(kucuk):
        bildir("avrupa-birliği-kesmesi", m, f"Bu adda eki kesmeyle ayır. Örnek «Avrupa Birliği’{m[1]}».")
    for m in _KISALTMA_EKI.finditer(kucuk):
        ad = _KISALTMA_ADLARI[m[1]]
        if parca[m.start(1):m.end(1)] != ad:
            continue
        ek = _uygun_ek(_KISALTMA_OKUNUSU[ad], m[2])
        if m[2] != ek:
            bildir("kısaltma-eki", m, f"Okunuşa uygun biçim «{ad}’{ek}».")
    for m in _TARIH.finditer(kucuk):
        for ad in (1, 2):
            if m[ad] and parca[m.start(ad)].islower():
                bildir("tarih-büyük-harf", m, "Belirli tarihte ay ve gün adı büyük harfle başlar. Örnek «29 Ekim 1923 Pazartesi».")
                break
    for m in _YAPIM_KESMESI.finditer(parca):
        bildir("yapım-eki-kesmesi", m, "Yapım eki, çokluk eki ve bunlardan sonraki ekler kesmeyle ayrılmaz. Örnek «Ankaralı», «Türkçenin».")
    for m in _VE_VIRGULU.finditer(kucuk):
        bildir("ve-virgülü", m, "«Ve» önüne virgül konmaz. Virgül bir ara sözü kapatıyorsa koru.", "Ü")
    for m in _BAG_NOKTALI.finditer(kucuk):
        bildir("bağ-noktalı-virgülü", m, "Bağ sözünden sonra noktalı virgül konmaz. Cümle sürüyorsa işaretsiz yaz, liste geliyorsa iki nokta kullan.")
    for m in _TEKNIK_EK.finditer(kucuk):
        bildir("teknik-ek", m, "Terimin bu metindeki okunuşuna göre eki denetle.", "Ü")
    for m in _SIRA.finditer(kucuk):
        bildir("sıra-sayısı", m, "Sıra sayısında nokta ile kesmeli eki birlikte kullanma.")
    for m in _YUZDE.finditer(kucuk):
        if not _YUZDE_BICIMI.fullmatch(m[0]):
            bildir("yüzde-yazımı", m, "İşareti bitişik, ondalık ayırıcıyı virgül ve binlik ayırıcıyı nokta yaz.")
    for m in re.finditer(r"\b\d{1,3}(?:,\d{3})+\.\d+\b", kucuk):
        if m.start() == 0 or kucuk[m.start() - 1] not in "%‰":
            bildir("sayı-yazımı", m, "Türkçe düz yazıda binlik ayırıcı nokta, ondalık ayırıcı virgüldür.")
    for m in _SAAT_IKI_NOKTA.finditer(kucuk):
        bildir("saat-yazımı", m, f"Düz yazıda saat ve dakikayı noktayla ayır. Örnek «{m[1]}.{m[2]}».")
    for m in _SAAT_EKI.finditer(kucuk):
        once = kucuk[max(0, m.start() - 40):m.start()]
        if _SURUM.search(once):
            continue
        sayi = int(m[2]) or int(m[1])
        son_soz = _BIRLER[sayi % 10] if sayi % 10 else _ONLAR[sayi // 10]
        beklenen = _uygun_ek(son_soz, m[3])
        if beklenen != m[3]:
            bildir("saat-eki", m, f"Saatin okunuşuna uygun biçim «{m[1]}.{m[2]}’{beklenen}».")
    for m in re.finditer(r"[!?](?:\.{3,}|…)", kucuk):
        bildir("üç-nokta", m, "Soru veya ünlemden sonra iki nokta yaz. Örnek «?..» ve «!..».")


_BASLIK_SOZLERI = frozenset("ve ile ya veya yahut ki da de mı mi mu mü".split())


def _baslik_bulgusu(parca, offset, ekle):
    kelimeler = list(_KELIME.finditer(parca))
    if not kelimeler or parca.isupper():
        return
    if any(m[0][0].islower() and _tr_kucult(m[0]) not in _BASLIK_SOZLERI for m in kelimeler):
        return
    for m in kelimeler[1:]:
        if m[0][0].isupper() and _tr_kucult(m[0]) in _BASLIK_SOZLERI:
            ekle("başlık-büyük-harf", "Ü", "Bu başlık bir özel adsa bağlacın veya soru ekinin küçük yazımını denetle.",
                 offset + m.start(), offset + m.end())


_SAHNE_KONUSANI = rf"[{_BUYUK}]{_HARF}*(?:[ \t]+[{_BUYUK}]{_HARF}*){{0,3}}(?:[ \t]*[|:])?"


def _cizgi_bulgulari(govde, sicil, ekle):
    for m in re.finditer(r"[\u2013\u2014]", govde):
        bas = govde.rfind("\n", 0, m.start()) + 1
        son = govde.find("\n", m.end())
        once = govde[bas:m.start()].strip(" \t" + _MASK)
        sonra = govde[m.end():son]
        konusma = m[0] == "\u2014" and sonra[:1].isspace() and sonra.strip()
        if konusma and (not once or (
            re.fullmatch(_SAHNE_KONUSANI, once)
            and (sicil == "edebi" or sonra.lstrip().startswith("(") or once.endswith(("|", ":")))
        )):
            continue
        ekle("çizgi", "Ü", "Bu çizginin işlevine uygun kısa çizgi, noktalama veya durak seç.",
             m.start(), m.end())


# Sayı sınırı yok: yalnız aynı bağlayıcının yakın tekrarı (tekdüzelik) bildirilir.
# Yazım birliği için eş biçimler tek ada indirilir.
_ESBICIM = {"lâkin": "lakin", "halbuki": "hâlbuki"}
_BAGLAC_DESENI = re.compile(
    r"\b(?:ama|fakat|ancak|çünkü|ayrıca|üstelik|dolayısıyla|bu\s+yüzden|bu\s+nedenle|"
    r"oysa|lakin|lâkin|zira|hâlbuki|halbuki|gelgelelim|mamafih|binaenaleyh|velhasıl|"
    r"keza|kaldı\s+ki|nitekim|meğerse|şöyle\s+dursun|bununla\s+birlikte|öte\s+yandan)\b"
)
_GECIS = re.compile(r"^[\s*_]*(?:(?:ancak|bununla\s+birlikte)(?=,)|ayrıca\b|öte\s+yandan\b|dolayısıyla\b)")


def _baglac_bulgulari(govde, paragraflar, kelime_sayisi, ekle):
    tekrarlar = defaultdict(list)
    for bas, son in paragraflar:
        for m in _BAGLAC_DESENI.finditer(_tr_kucult(govde[bas:son])):
            yazim = " ".join(m[0].split())
            tekrarlar[_ESBICIM.get(yazim, yazim)].append((bas + m.start(), bas + m.end()))

    esik = max(2, (kelime_sayisi + 149) // 150)
    for ad, konumlar in tekrarlar.items():
        if len(konumlar) > esik:
            ekle("geçiş-tekrarı", "Ü", f"«{ad}» {len(konumlar)} kez kullanılmış. Bağ gerekmiyorsa sil ya da eke yükle. "
                 "Gerekliyse tekrar kalabilir (references/03, 11).", *konumlar[esik])

    ardarda = 0
    for bas, son in paragraflar:
        m = _GECIS.match(_tr_kucult(govde[bas:son]))
        ardarda = ardarda + 1 if m else 0
        if ardarda == 3:
            ilk = bas + len(m[0]) - len(m[0].lstrip(" \t\n*_"))
            ekle("paragraf-geçişi", "Ü", "Üç paragraf art arda geçiş sözüyle açılıyor. Geçişlerin işlevini gözden geçir.",
                 ilk, bas + m.end())


_DURAK = frozenset(
    ("ve veya yahut ya da de ki ama ancak fakat oysa ile bir bu şu o ben sen biz siz onlar "
     "benim senin onun bizim sizin onların bunun şunun bunu şunu onu bunlar şunlar "
     "buna şuna ona bunları onları şöyle böyle kadar gibi için göre üzere daha çok az "
     "en ne mi mı mu mü her tüm bütün bazı birkaç birçok hem bile ise diye iken "
     "sonra önce yine ayrıca çünkü nitekim tarafından olarak var yok değil "
     "ancak rağmen dolayı dolayıyla dolayısıyla yandan burada orada").split()
)

# Hâl, iyelik ve çokluk en çok birer kez soyulur. Fiilde ayrı bir kip denemesi
# yapılır. Bir gövdeyi seçmek için metinde birden fazla çekim aranır.
_AD_EKLERI = (
    tuple("ndan nden dan den tan ten nda nde da de ta te nın nin nun nün ın in un ün "
          "ya ye na ne yı yi yu yü nı ni nu nü a e ı i u ü".split()),
    tuple("ımız imiz umuz ümüz ınız iniz unuz ünüz ım im um üm ın in un ün "
          "sı si su sü ı i u ü".split()),
    ("lar", "ler"),
)
_KIP = re.compile(
    r"(?:[ıiuü]?yor(?:du|dı|muş|muştu|sun|uz|um|lar)?|"
    r"[dt][ıiuü](?:m|n|k|nız|niz|nuz|nüz|lar|ler)?|"
    r"m[ıiuü]ş(?:ım|im|um|üm|sın|sin|sun|sün|lar|ler)?|"
    r"(?:y)?(?:acak|ecek)(?:siniz|sınız|ler|lar)?|"
    r"(?:y)?(?:acağ|eceğ)(?:ım|im|ız|iz))$"
)
_YUMUSAMA = {"b": "p", "c": "ç", "d": "t", "ğ": "k"}


def _kok_adaylari(soz):
    adaylar = {soz}
    for ekler in _AD_EKLERI:
        adaylar |= {
            aday[:-len(ek)]
            for aday in adaylar for ek in ekler
            if aday.endswith(ek) and len(aday) - len(ek) >= 2
        }
    m = _KIP.search(soz)
    if m and m.start() >= 2:
        adaylar.add(soz[:m.start()])
    return {
        aday for aday in adaylar
        if aday not in _DURAK and (aday == soz or any(c in "aeıioöuüâîû" for c in aday))
    }


def _kok_bulgulari(kelimeler, ekle):
    """Kelimeler cümle başına bir liste olarak gelir."""
    bicimler = set()
    ozel = set()
    bas_sayac = defaultdict(int)  # cümle başında büyük harfle gelen biçimler
    for cumle in kelimeler:
        for i, (_, ozgun, kucuk) in enumerate(cumle):
            if not ozgun[0].isalpha():
                continue
            if "'" in kucuk:
                ozel.add(kucuk.split("'")[0])
            elif i > 0 and ozgun[0].isupper() and not ozgun.isupper():
                ozel.add(kucuk)
            elif i == 0 and ozgun[0].isupper() and not ozgun.isupper():
                bas_sayac[kucuk] += 1
            elif not ozgun[0].isupper() and kucuk not in _DURAK:
                bicimler.add(kucuk)
    # Cümle başındaki büyük harfli biçim metinde küçük harfle hiç geçmiyor ve en az iki kez
    # cümle başında duruyorsa olası özel addır (Deniz geldi. Deniz oturdu.). Yoksa sıradan kelime sayılır.
    for soz, adet in bas_sayac.items():
        if soz in _DURAK:
            continue
        if adet >= 2 and soz not in bicimler:
            ozel.add(soz)
        else:
            bicimler.add(soz)

    destek = defaultdict(set)
    adaylar = {}
    for soz in sorted(bicimler - ozel):
        adaylar[soz] = _kok_adaylari(soz)
        # Belgeli yalın biçim varsa kitabı/kitap gibi çiftleri birleştir.
        for aday in tuple(adaylar[soz] - {soz}):
            sert = aday[:-1] + _YUMUSAMA.get(aday[-1], aday[-1])
            if sert in bicimler and sert not in ozel:
                adaylar[soz].add(sert)
        for aday in adaylar[soz] - ozel:
            destek[aday].add(soz)

    kokler = {
        soz: max(
            adaylar[soz] - ozel,
            key=lambda aday: (len(destek[aday]), aday in bicimler, len(aday), aday),
        )
        for soz in adaylar
    }
    etkin = set()
    for i in range(2, len(kelimeler)):
        pencere = defaultdict(list)
        for cumle in kelimeler[i - 2:i + 1]:
            for j, (m, ozgun, kucuk) in enumerate(cumle):
                if kucuk in kokler and not ozgun.isupper() and (j == 0 or not ozgun[0].isupper()):
                    pencere[kokler[kucuk]].append(m)
        esigi_asan = {kok for kok, eslesmeler in pencere.items() if len(eslesmeler) >= 3}
        for kok in sorted(esigi_asan - etkin):
            eslesmeler = pencere[kok]
            m = eslesmeler[-1]
            ekle("içerik-tekrarı", "Ü",
                 f"Üç cümlede «{kok}» gövdesine yakın {len(eslesmeler)} kullanım var. Terim veya bilinçli tekrarsa koru.",
                 m.start(), m.end())
        etkin = esigi_asan


# Bunlar olası editörlük bulgularıdır. Yapının kendisi tek başına kanıt sayılmaz.
# [Türkçe tartışmacı metin araştırması](https://doi.org/10.47777/cankujhss.1957142)
_ACILIS = re.compile(r"^(?:elbette!|(?:harika|çok güzel|müthiş)\s+bir soru\b|günümüzün hızla değişen dünyasında\b|"
                     r"günümüz(?:de|ün)?\b[^.!?…\0]{0,90}\b(?:önem\w*|dijital\w*|vazgeçilmez\w*|hızla)\b)")
# Katalog: references/12-yz-oruntuleri.md (S1-S9, Y7, Y11). Yeni örüntü önce oraya, sonra buraya.
_KALIP = re.compile(r"\b(?:önemle belirtmek gerekir ki|şunu belirtmek gerekir ki|unutmamak gerekir ki|"
                    r"(?:sadece|yalnız(?:ca)?)\b[^.!?…\0]{1,70}\bdeğil,\s*aynı zamanda|"
                    r"sadece\b[^.!?…\0]{1,70}\bkalma(?:z|yıp|makta)\w*,?\s*aynı zamanda|"
                    r"\w+(?:makla|mekle)\s+(?:d[ae]\s+)?kalm\w+|sır\s+değil\b|"
                    r"unutulmamalıdır ki|geniş bir yelpaze\w*|sorunsuz bir deneyim\w*|bir üst seviyeye taşı\w*|"
                    r"potansiyel\w*\s+(?:açığa|ortaya)\s+çıkar\w*|"
                    r"bu bağlamda|söz konusu|göz önünde (?:bulundurulduğunda|bulundurulmalı\w*|tutulmalı\w*)|"
                    r"(?:kritik|önemli|büyük|hayati|kilit)\s+(?:bir\s+)?rol\s+oyna\w*|"
                    r"(?:büyük|kritik|hayati)\s+(?:bir\s+)?önem\s+taşı\w*|"
                    r"(?:etkili|etkin|verimli)\s+bir\s+şekilde)\b")
_KAPANIS = re.compile(r"^(?:umarım\s+(?:bu bilgiler\s+)?(?:faydalı|yardımcı)\s+olmuştur\b|başka bir sorunuz olursa\b|"
                      r"bir\s+dahaki\s+sefere\b|bana\s+kalan\b|"
                      r"sonuç olarak\b|özetle\b|özetlemek gerekirse\b|sonuç itibarıyla\b|"
                      r"tüm bunlar\s+(?:göz önüne|ışığında)\b)")
# Haberi vermeden önce geleceğini duyuran cümle: references/12-yz-oruntuleri.md, Y10.
_HABER = re.compile(r"^gelelim\b|\bişin\s+(?:tuhaf|ilginç|garip|güzel|kötü|asıl|zor)\w*(?:\s+(?:yan|taraf|kısm)\w*)?"
                    r"(?:\s+(?:da|de|ise))?\s+(?:şu|burada|var)\b|^asıl\s+(?:mesele|soru|sorun|fark)\s+(?:şu|burada)\b|"
                    r"\bbilmeniz\s+gereken\s+(?:\w+\s+)?(?:şey|nokta|konu)\b")
_MAKTA = re.compile(rf"\b{_HARF}+(?:maktadır|mektedir)(?:lar|ler)?\b")
_ULAC = re.compile(rf"\b{_HARF}{{3,}}(?:yarak|yerek|arak|erek)\b")
# Metin geneli yoğunluklar. Tek kullanım hiçbir zaman bildirilmez.
# Oranlar: Kocagül 2026, https://doi.org/10.47777/cankujhss.1957142
#          Bergin ve Atasoy 2026, https://doi.org/10.5281/zenodo.21986509
# shortcut: eşikler küçük bir denetim derleminde seçildi, geniş derlemde kalibre edilmedi.
_SOYLEM = re.compile(
    r"^(?:öncelikle|ayrıca|bunun\s+yanı\s+sıra|bununla\s+birlikte|buna\s+ek\s+olarak|dolayısıyla|öte\s+yandan|"
    r"sonuç\s+olarak|bu\s+bağlamda|bu\s+doğrultuda|bu\s+nedenle|bu\s+sayede|böylelikle|özetle|son\s+olarak)\b"
)
_KALIP_FIIL = re.compile(
    r"\b(?:rol\s+oyna\w*|(?:olanak|imkân|imkan)\s+(?:sağla|tanı|sun)\w*|katkı(?:da\s+bulun|\s+sağla)\w*|"
    r"zemin\s+hazırla\w*|teşvik\s+et\w*|teşvik\s+ed\w*|yol\s+aç(?!ık)\w*|ışık\s+tut\w*|altını\s+çiz\w*|"
    r"vurgula\w*|sahiptir|sahip\s+ol\w*|aynı\s+zamanda|bunun\s+yanı\s+sıra)\b"
)
_NOKTALI_VIRGUL = re.compile(r"(?<=[\w”\"')]);(?=\s)")
_KALIN_ETIKET = re.compile(r"^[\0 \t]*\*\*[^*\n\0]{1,48}(?::\*\*|\*\*[ \t]*:)", re.M)
_ZAMIR = frozenset("ben biz sen siz".split())


def _yapi_bulgulari(govde, paragraflar, cumleler, kelimeler, sicil, ekle):
    """Cümleyi değil metnin iskeletini tarar."""
    n = len(cumleler)
    kelime_sayisi = sum(map(len, kelimeler))
    soylem, zamir, noktali, ulac = [], [], [], []
    for (bas, son), sozler in zip(cumleler, kelimeler):
        cumle = govde[bas:son]
        kucuk = _tr_kucult(cumle)
        m = _SOYLEM.match(kucuk)
        if m:
            soylem.append((bas, bas + m.end()))
        if sozler[0][2] in _ZAMIR:
            zamir.append((sozler[0][0].start(), sozler[0][0].end()))
        ulac.extend((bas + m.start(), bas + m.end()) for m in _ULAC.finditer(kucuk))
        parcalar = _NOKTALI_VIRGUL.split(cumle)
        if m:  # «Ayrıca, ...» girişindeki virgül cümlenin iç virgülü sayılmaz.
            parcalar[0] = parcalar[0][m.end():].lstrip(" ,")
        for m, sol, sag in zip(_NOKTALI_VIRGUL.finditer(cumle), parcalar, parcalar[1:]):
            if "," not in sol and "," not in sag:
                noktali.append((bas + m.start(), bas + m.end()))

    if len(soylem) >= 3 and len(soylem) * 5 >= n:
        ekle("söylem-açılışı", "Ç", f"{n} cümlenin {len(soylem)} tanesi bir geçiş sözüyle açılıyor. "
             "Bağ sıradan anlaşılıyorsa sil ya da «de» ile, ekle kur.", *soylem[2])
    if len(noktali) >= 2 and len(noktali) * 12 >= n:
        ekle("noktalı-virgül", "Ç", f"Virgülsüz cümleleri bağlayan {len(noktali)} noktalı virgül var. "
             "Nokta, virgül ya da ek yeter.", *noktali[1])
    if len(ulac) >= 4 and len(ulac) * 3 >= n:
        ekle("ulaç-yoğunluğu", "Ç", f"{n} cümlede {len(ulac)} kez «-arak» var. «-ıp» ya da ayrı cümle dene.", *ulac[3])
    if len(zamir) >= 3 and len(zamir) * 10 >= n * 3 and sicil != "edebi":
        ekle("özne-zamiri", "Ü", f"{len(zamir)} cümle zamirle açılıyor. Kişi ekten belliyse zamiri düşür.", *zamir[2])

    # Y9: soru, hemen ardından en çok beş kelimelik cevap. Tek kullanım bildirilmez.
    sorucevap = [
        a for a, b, sozler in zip(cumleler, cumleler[1:], kelimeler[1:])
        if govde[a[1] - 1] == "?" and govde[b[1] - 1] != "?" and len(sozler) <= 5 and "\n\n" not in govde[a[1]:b[0]]
    ]
    if len(sorucevap) >= 2:
        ekle("soru-cevap", "Ü", f"{len(sorucevap)} soru hemen ardından cevaplanıyor. Cevabı düz cümleyle yaz.", *sorucevap[1])

    kalip = []
    for bas, son in paragraflar:
        kalip.extend((bas + m.start(), bas + m.end()) for m in _KALIP_FIIL.finditer(_tr_kucult(govde[bas:son])))
    if len(kalip) >= 3 and len(kalip) * 80 >= kelime_sayisi:
        ekle("kalıp-fiil", "Ç", f"{kelime_sayisi} kelimede {len(kalip)} kalıp fiil ya da bağ var "
             "(rol oynamak, olanak sağlamak, aynı zamanda...). Asıl fiili yaz.", *kalip[2])

    etiket = list(_KALIN_ETIKET.finditer(govde))
    if len(etiket) >= 3:
        ilk = govde.index("*", etiket[2].start())
        ekle("kalın-etiket", "Ç", f"{len(etiket)} satır kalın etiketle açılıyor. Düz yazı ya da yalın liste yeter mi?",
             ilk, etiket[2].end())

    boylar = []
    for bas, son in paragraflar:
        icindeki = [len(s) for (b, _), s in zip(cumleler, kelimeler) if bas <= b < son]
        if len(icindeki) >= 2 and sum(icindeki) >= 20:
            boylar.append(((bas, son), sum(icindeki)))
    if len(boylar) >= 4:
        sayilar = [b for _, b in boylar]
        ort = sum(sayilar) / len(sayilar)
        sapma = (sum((b - ort) ** 2 for b in sayilar) / len(sayilar)) ** 0.5
        if sapma / ort < 0.15:
            bas = boylar[0][0][0]
            ilk = _KELIME.search(govde, bas)
            ekle("paragraf-dengesi", "Ü", f"{len(boylar)} paragrafın boyu neredeyse aynı (ortalama {ort:.0f} kelime). "
                 "Paragrafı konu değişince böl.", ilk.start(), ilk.end())


_SES_KISALTMASI = re.compile(
    rf"\b(?:[A-ZÇĞİÖŞÜ]\.){{2,}}|\b(?:AB|ABD|AI|API|BM|CPU|CSV|HTML|HTTP|JSON|"
    rf"PDF|SQL|SMS|SSK|TBMM|TCK|TDK|THY|TL|TRT|TV|URL|USB|UX|YZ|kg|km|cm|"
    rf"mm|mg|vb|vd|bkz)\b|\b[BCÇDFGĞHJKLMNPRSŞTVYZ]{{2,8}}\b"
)


def _cumle_bulgulari(govde, cumleler, kelimeler, sicil, ekle):
    onceki_acilis = ""
    ardarda = 0
    makta = []
    for i, ((bas, son), sozler) in enumerate(zip(cumleler, kelimeler)):
        cumle = govde[bas:son]
        kucuk = _tr_kucult(cumle)
        ilk, _, acilis = sozler[0]
        ardarda = ardarda + 1 if acilis == onceki_acilis else 1
        onceki_acilis = acilis
        if ardarda == 3:
            ekle("cümle-açılışı", "Ü", "Üç cümle aynı kelimeyle açılıyor. Bilinçli tekrarsa koru.",
                 ilk.start(), ilk.end())

        for m in _HIC_BIR.finditer(kucuk):
            if not _SORU.search(kucuk) and not _SAYMA.match(kucuk, m.end()):
                ekle("hiçbir", "K", "Belirsizlik bildiren «hiçbir» bitişik yazılır.", bas + m.start(), bas + m.end())
        for m in _YADA.finditer(kucuk):
            if _YADA_KALIP.search(kucuk) and any(
                a.start() <= m.start() < a.end() for a in _YADA_KALIP.finditer(kucuk)
            ):
                ekle("ya-da", "K", "Seçenek bildiren bağlacı «ya da» biçiminde ayrı yaz.",
                     bas + m.start(), bas + m.end())
                continue
            once, sonra = kucuk[:m.start()], kucuk[m.end():]
            if (cumle[m.start():m.end()].islower() and _KELIME.search(once)
                    and re.match(rf"\s+{_HARF}", sonra)
                    and not _YADA_ONCE.search(once) and not _YADA_SONRA.match(sonra)):
                ekle("ya-da-bağlamı", "Ü", "Bu söz seçenek bildiriyorsa «ya da» biçiminde ayrı yaz.",
                     bas + m.start(), bas + m.end())

        adaylar = [(m, "kalıp") for m in _KALIP.finditer(kucuk)]
        if i == 0:
            adaylar.extend((m, "kalıp-açılış") for m in _ACILIS.finditer(kucuk))
        if i == len(cumleler) - 1:
            adaylar.extend((m, "kalıp-kapanış") for m in _KAPANIS.finditer(kucuk))
        for m in _HABER.finditer(kucuk):
            ekle("haber-cümlesi", "Ç", "Haberi duyuran sözü at, haberin kendisini yaz.", bas + m.start(), bas + m.end())
        for m, kimlik in adaylar:
            ekle(kimlik, "Ç", "Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru.",
                 bas + m.start(), bas + m.end())

        ulaclar = list(_ULAC.finditer(kucuk))
        if len(ulaclar) >= 3:
            m = ulaclar[2]
            ekle("ulaç-yığılması", "Ç", "Bir cümlede birkaç ulaç peş peşe gelmiş. Eylemlerin bağını ve ritmi denetle.",
                 bas + m.start(), bas + m.end())
        m = _MAKTA.search(kucuk)
        if m:
            makta.append((bas + m.start(), bas + m.end()))

        if sicil == "seslendirme":
            if len(sozler) > 25:
                ekle("ses-cümle-boyu", "Ü", f"Cümle {len(sozler)} kelime. Sesli provada anlam öbeklerine göre durakları denetle.",
                     bas, son)
            # Cümle aralığı ilk kelimeden başlar. Başındaki ayraç ayrıca taranır.
            for m in re.finditer(_SAYI, cumle):
                ekle("ses-sayı", "Ü", "Okuma kopyasında sayının sesletimini açık yaz.",
                     bas + m.start(), bas + m.end())
            kisaltmalar = {
                (m.start(), m.end()) for m in _SES_KISALTMASI.finditer(cumle)
            }
            for m in _NOKTALI_KISALTMA.finditer(kucuk):
                kisaltmalar = {aralik for aralik in kisaltmalar if aralik[0] != m.start()}
                kisaltmalar.add(m.span())
            for a, b in sorted(kisaltmalar):
                ekle("ses-kısaltma", "Ü", "Kısaltmanın nasıl okunacağını okuma kopyasında belirt.", bas + a, bas + b)

    # Y3: tek tip cümle boyu. shortcut: eşik kalibre değil, kullanıcının kendi metinleriyle ayarlanabilir.
    boylar = [len(s) for s in kelimeler]
    if len(boylar) >= 6:
        ort = sum(boylar) / len(boylar)
        sapma = (sum((b - ort) ** 2 for b in boylar) / len(boylar)) ** 0.5
        if ort and sapma / ort < 0.3:
            ekle("tekdüze-boy", "Ç", f"{len(boylar)} cümlenin boyu birbirine çok yakın (ortalama {ort:.0f} kelime, "
                 f"değişkenlik %{100 * sapma / ort:.0f}). Kısa ve uzun cümleyi karıştır.", *cumleler[0])

    alt_sinir = 3 if sicil in {"akademik", "resmi", "kurumsal", "teknik"} else 2
    if len(makta) >= alt_sinir and len(makta) * 2 >= len(cumleler):
        ekle("makta-yığılması", "Ü", f"{len(cumleler)} cümlenin {len(makta)} tanesinde «-maktadır» veya «-mektedir» var.",
             *makta[alt_sinir - 1])


def analyze_text(text: str, register: str = "sohbet") -> dict:
    """Yazım ve üslup bulgularını JSON ile uyumlu bir sözlükte döndürür."""
    if register not in SICILLER:
        raise ValueError(f"Bilinmeyen sicil «{register}».")
    metin = Metin(text)
    govde, paragraflar, basliklar = _bolgeler(metin.duz)
    cumleler = list(_cumleler(govde, paragraflar))
    kelimeler = [
        [(m, m[0], _tr_kucult(m[0])) for m in _KELIME.finditer(govde, bas, son)]
        for bas, son in cumleler
    ]
    kelime_sayisi = sum(map(len, kelimeler))
    bulgular = []

    def ekle(kimlik, tur, mesaj, bas, son):
        bulgular.append(metin.bulgu(kimlik, tur, mesaj, bas, son))

    for bas, son in paragraflar + basliklar:
        _yazim_bulgulari(govde[bas:son], bas, ekle)
    for bas, son in basliklar:
        _baslik_bulgusu(govde[bas:son], bas, ekle)
    if register == "seslendirme":
        for bas, son in paragraflar:
            for m in re.finditer(r"\([^()\0\n]*\)", govde[bas:son]):
                ekle("ses-ayraç", "Ü", "Ayraç içindeki bilgiyi ses metnine kat veya okuma kopyasında ayrı göster.",
                     bas + m.start(), bas + m.end())

    _cizgi_bulgulari(govde, register, ekle)
    _baglac_bulgulari(govde, paragraflar, kelime_sayisi, ekle)
    _cumle_bulgulari(govde, cumleler, kelimeler, register, ekle)
    _yapi_bulgulari(govde, paragraflar, cumleler, kelimeler, register, ekle)
    _kok_bulgulari(kelimeler, ekle)

    # Önce kesin hatalar, her düzeyde kaynak sırası.
    sira = {"K": 0, "Ç": 1, "Ü": 2}
    bulgular.sort(key=lambda b: (sira[b["tur"]], b["satir"], b["sutun"], b["kimlik"]))
    return {
        "sicil": register,
        "kelime_sayisi": kelime_sayisi,
        "cumle_sayisi": len(cumleler),
        "bulgu_sayisi": len(bulgular),
        "bulgular": bulgular,
    }


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Türkçe yazım ve üslup ön denetimi.")
    parser.add_argument("dosya", help="UTF-8 metin dosyası veya standart girdi için -")
    parser.add_argument("--sicil", "--register", choices=SICILLER, default="sohbet")
    parser.add_argument("--json", action="store_true", help="Raporu JSON olarak yaz")
    args = parser.parse_args()

    try:
        veri = sys.stdin.buffer.read() if args.dosya == "-" else Path(args.dosya).read_bytes()
        metin = veri.decode("utf-8-sig")
    except UnicodeDecodeError:
        print("Girdi geçerli UTF-8 değil.", file=sys.stderr)
        return 2
    except OSError as hata:
        print(f"Girdi okunamadı. {hata}", file=sys.stderr)
        return 2

    rapor = analyze_text(metin, args.sicil)
    if args.json:
        print(json.dumps(rapor, ensure_ascii=False, indent=2))
    else:
        print(f"{rapor['sicil']} | {rapor['kelime_sayisi']} kelime | "
              f"{rapor['cumle_sayisi']} cümle | {rapor['bulgu_sayisi']} bulgu")
        for b in rapor["bulgular"]:
            print(f"{b['satir']}:{b['sutun']} [{b['tur']}] {b['kimlik']}  "
                  f"{b['mesaj']} → {json.dumps(b['ornek'], ensure_ascii=False)}")
    return int(any(b["tur"] == "K" for b in rapor["bulgular"]))


if __name__ == "__main__":
    raise SystemExit(main())
