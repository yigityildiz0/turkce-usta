"""Yayın paketlerini üretir: ajan paketi ve web paketi.

Kullanım: python -I scripts/paket_uret.py [--cikis dist]

Üretilenler (hepsinde tek üst klasör `turkce-usta/` vardır):
  turkce-usta.zip       Claude Code, Codex, Antigravity, Gemini CLI ve klasör okuyan öteki ajanlar
  turkce-usta-web.zip   claude.ai, ChatGPT ve Gemini (web): SKILL.md açıklaması 200 karakteri aşmaz
  SHA256SUMS.txt        iki dosyanın özetleri
"""
import argparse
import hashlib
import re
import sys
import zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
KOK = Path(__file__).resolve().parent.parent
DAHIL = [
    "SKILL.md", "LICENSE", "GUNCELLEME.md", "scripts/denetle.py", "scripts/bicim.py",
    "scripts/sozluk/kokler.txt", "scripts/sozluk/LISANS",
]
WEB_ACIKLAMA = (
    "Türkçe metni doğal ve TDK'ye uygun yazar ya da düzeltir. E-posta, makale, dilekçe, sunum ve "
    "seslendirme gibi uzun ya da başkasına gidecek Türkçe metinlerde kullan."
)


def dosyalar():
    liste = list(DAHIL) + sorted(f"references/{p.name}" for p in (KOK / "references").glob("*.md"))
    return liste


def web_skill(metin):
    if len(WEB_ACIKLAMA) > 200:
        raise SystemExit("Web açıklaması 200 karakteri aşıyor.")
    yeni, adet = re.subn(r'(?m)^description:.*$', 'description: "' + WEB_ACIKLAMA.replace('"', '\\"') + '"', metin, count=1)
    if adet != 1:
        raise SystemExit("SKILL.md içinde description satırı bulunamadı.")
    return yeni


def zip_yaz(yol, web):
    with zipfile.ZipFile(yol, "w", zipfile.ZIP_DEFLATED) as z:
        for goreli in dosyalar():
            veri = (KOK / goreli).read_bytes()
            if web and goreli == "SKILL.md":
                veri = web_skill(veri.decode("utf-8")).encode("utf-8")
            bilgi = zipfile.ZipInfo(f"turkce-usta/{goreli}", date_time=(2026, 1, 1, 0, 0, 0))
            bilgi.compress_type = zipfile.ZIP_DEFLATED
            bilgi.external_attr = 0o100644 << 16  # ChatGPT 600 izinli dosyayı "oturumda yok" sayabiliyor
            z.writestr(bilgi, veri)


def ozet(yol):
    return hashlib.sha256(Path(yol).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cikis", default="dist")
    cikis = KOK / ap.parse_args().cikis
    cikis.mkdir(exist_ok=True)
    satirlar = []
    for ad, web in (("turkce-usta.zip", False), ("turkce-usta-web.zip", True)):
        yol = cikis / ad
        zip_yaz(yol, web)
        satirlar.append(f"{ozet(yol)}  {ad}")
        print(f"{ad}: {yol.stat().st_size} bayt")
    (cikis / "SHA256SUMS.txt").write_text("\n".join(satirlar) + "\n", encoding="utf-8")
    print("\n".join(satirlar))


if __name__ == "__main__":
    main()
