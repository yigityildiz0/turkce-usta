#!/usr/bin/env python3
"""Zemberek-NLP sözlüklerini denetleyicinin tek dosyalık kök sözlüğüne indirir.

Kullanım: python -I scripts/sozluk_uret.py <tr-klasörü>

<tr-klasörü>, Zemberek-NLP deposundaki `morphology/src/main/resources/tr/` klasörünün kopyasıdır
(https://github.com/ahmetaa/zemberek-nlp, Apache-2.0). Gerekli dosyalar: master-dictionary.dict,
non-tdk.dict, proper.dict, informal.dict. first-10K varsa sık kökler işaretlenir.
tdk-obsolete.dict kaynakta "kullanmayın" notu taşıdığı için alınmaz.

Çıktı satırı `kök[ bayraklar]` biçimindedir. Mastarla biten ad olmayan sözcük fiildir,
büyük harfle başlayan sözcük özel addır. Bayraklar:
  v yumuşar, n yumuşamaz, d orta hece ünlüsü düşer, h uyuma girmez (saat-i), k ünsüz ikizleşir,
  c iyelikli birleşik (ardından `=kök` gelir), i geniş zaman -Ir, a geniş zaman -Ar, x ek almaz,
  s standart dışı sayılan yazım, 1 sık kullanılan kök, m mastar biçimli ad (yemek, ekmek)
"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HEDEF = Path(__file__).resolve().parent / "sozluk" / "kokler.txt"
DOSYALAR = ("master-dictionary.dict", "non-tdk.dict", "proper.dict", "informal.dict")
BAYRAK = {
    "Voicing": "v", "NoVoicing": "n", "LastVowelDrop": "d", "InverseHarmony": "h", "Doubling": "k",
    "CompoundP3sg": "c", "Aorist_I": "i", "Aorist_A": "a", "NoSuffix": "x", "Informal": "s",
}
_HARFLER = re.compile(r"[a-zçğıöşüâîûA-ZÇĞİÖŞÜÂÎÛ]+")


def kucult(metin):
    return metin.translate(str.maketrans("Iİ", "ıi")).lower()


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    kaynak = Path(sys.argv[1])
    sik = set()
    onbin = kaynak / "first-10K"
    if onbin.exists():
        sik = {kucult(s.strip()) for s in onbin.read_text("utf-8").splitlines()[:6000]}
    satirlar = {}
    for dosya in DOSYALAR:
        for ham in (kaynak / dosya).read_text("utf-8-sig").splitlines():
            satir = ham.strip()
            if not satir or satir.startswith("#"):
                continue
            soz, _, ozellik = satir.partition("[")
            soz = soz.strip()
            if not _HARFLER.fullmatch(soz):
                continue
            alanlar = dict(
                (a.partition(":")[0].strip(), a.partition(":")[2].strip())
                for a in ozellik.rstrip("] ").split(";") if ":" in a
            )
            tur = alanlar.get("P", "")
            if "Punc" in tur or "Dup" in tur:
                continue
            ozn = [a.strip() for a in alanlar.get("A", "").split(",")]
            bayrak = {BAYRAK[a] for a in ozn if a in BAYRAK}
            if dosya == "informal.dict":
                bayrak.add("s")
            if dosya == "proper.dict" or "Prop" in tur or "Abbrv" in tur:
                soz = soz[0].replace("i", "İ").upper() + soz[1:]
            kok = kucult(soz)
            if kok.endswith(("mak", "mek")) and len(kok) > 4 and tur.startswith("Noun"):
                bayrak.add("m")
            if kok in sik or (kok.endswith(("mak", "mek")) and kok[:-3] in sik):
                bayrak.add("1")
            ek = ""
            if "c" in bayrak and alanlar.get("Roots"):
                ek = "=" + kucult(alanlar["Roots"].replace("-", ""))
            anahtar = (soz, "".join(sorted(bayrak - {"1"})) + ek)
            satirlar[anahtar] = satirlar.get(anahtar, False) or "1" in bayrak
    cikti = []
    for (soz, bayrak), siklik in sorted(satirlar.items()):
        bas, ayrac, kok = bayrak.partition("=")
        tam = bas + ("1" if siklik else "") + ayrac + kok
        cikti.append(f"{soz} {tam}" if tam else soz)
    HEDEF.parent.mkdir(exist_ok=True)
    HEDEF.write_bytes(("\n".join(cikti) + "\n").encode("utf-8"))
    print(f"{HEDEF.name}: {len(cikti)} satır, {HEDEF.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
