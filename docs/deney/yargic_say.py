"""Körleştirilmiş yargıç yanıtlarını sayar. Kullanım: python yargic_say.py

Her yapılandırma için yargic/<ad>.md girdisi, yargic/yanit-<ad>.json yanıtı ve yargic/anahtar.json
eşlemesi gerekir. Yargıç hangi adayın skill'li olduğunu bilmez; anahtar yalnız burada açılır.
"""
import json
import sys
from math import comb
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
KLASOR = Path(__file__).parent / "yargic"
OLCUTLER = ("dogal", "yz_izi_az", "sadakat", "genel")
ETIKET = {"dogal": "Daha doğal", "yz_izi_az": "Daha az yapay zekâ izi", "sadakat": "Talimata ve olgulara daha sadık", "genel": "Genel tercih"}


def isaret_p(a, b):
    """Eşitler atıldıktan sonra iki yönlü kesin işaret testi."""
    n = a + b
    if n == 0:
        return 1.0
    k = min(a, b)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def main():
    anahtar = json.loads((KLASOR / "anahtar.json").read_text(encoding="utf-8"))
    toplam = {o: {"acik": 0, "kapali": 0, "esit": 0} for o in OLCUTLER}
    ayrinti = {}
    for ad, harita in anahtar.items():
        yol = KLASOR / f"yanit-{ad}.json"
        if not yol.exists():
            continue
        yanit = json.loads(yol.read_text(encoding="utf-8"))
        sayim = {o: {"acik": 0, "kapali": 0, "esit": 0} for o in OLCUTLER}
        for gid, eslesme in harita.items():
            karar = yanit.get(gid)
            if not karar:
                continue
            a_acik = eslesme.startswith("A=acik")
            for o in OLCUTLER:
                secim = karar.get(o)
                sonuc = "esit" if secim not in ("A", "B") else ("acik" if (secim == "A") == a_acik else "kapali")
                sayim[o][sonuc] += 1
                toplam[o][sonuc] += 1
        ayrinti[ad] = sayim

    print("| Ölçüt | Skill açık kazandı | Skill kapalı kazandı | Eşit | İşaret testi p |")
    print("|---|---:|---:|---:|---:|")
    for o in OLCUTLER:
        t = toplam[o]
        print(f"| {ETIKET[o]} | {t['acik']} | {t['kapali']} | {t['esit']} | {isaret_p(t['acik'], t['kapali']):.2f} |")
    print()
    print("| Yapılandırma | Genel tercih: açık / kapalı / eşit |")
    print("|---|---|")
    for ad, sayim in ayrinti.items():
        g = sayim["genel"]
        print(f"| {ad.rsplit('-t', 1)[0]} | {g['acik']} / {g['kapali']} / {g['esit']} |")


if __name__ == "__main__":
    main()
