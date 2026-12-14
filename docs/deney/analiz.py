"""Tekrarlı deney çıktılarını ölçer: yapılandırma x koşul x tekrar. Kullanım: analiz.py <ham klasörü> <çıktı json>"""
import importlib.util
import json
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
KOK = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("denetle", KOK / "scripts" / "denetle.py")
denetle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(denetle)

AYAR = Path(__file__).parent / "gorevler.json"
gorevler = {g["id"]: g for g in json.loads(AYAR.read_text(encoding="utf-8"))["gorevler"]}


def bolumle(metin):
    parcalar = re.split(r"(?m)^#{2,4}\s*(G[1-8])\b[^\n]*\n", metin)
    return {parcalar[i]: parcalar[i + 1].strip() for i in range(1, len(parcalar) - 1, 2)}


def cumle_boylari(metin):
    parcalar = [p for p in re.split(r"(?<=[.!?…])\s+|\n+", metin) if re.search(r"\w", p)]
    return [len(re.findall(r"[\wçğıöşüÇĞİÖŞÜâîû]+", p)) for p in parcalar]


def olgu_denetimi(metin):
    """G7: kaynaktaki beş olgu yerinde mi, fazladan sayı var mı?"""
    kontroller = {
        "12 Mart": r"12\s*Mart",
        "80 kişi": r"\b80\b",
        "09.00": r"\b0?9[.:]00\b",
        "18.00": r"\b18[.:]00\b",
        "hafta sonu": r"hafta\s*sonu|hafta\s*sonlar",
    }
    eksik = [ad for ad, desen in kontroller.items() if not re.search(desen, metin, re.I)]
    kalan = metin
    for desen in kontroller.values():
        kalan = re.sub(desen, " ", kalan, flags=re.I)
    fazla = sorted(set(re.findall(r"\d+", kalan)))
    return {"eksik": eksik, "fazla_sayi": fazla}


def olc(metin, gid):
    sonuc = denetle.analyze_text(metin, gorevler[gid]["sicil"])
    boylar = cumle_boylari(metin)
    cv = statistics.pstdev(boylar) / statistics.mean(boylar) if len(boylar) >= 2 and statistics.mean(boylar) else None
    tur, kimlik = defaultdict(int), defaultdict(int)
    for b in sonuc["bulgular"]:
        tur[b["tur"]] += 1
        kimlik[b["kimlik"]] += 1
    kayit = {"kelime": sonuc["kelime_sayisi"], "cumle": sonuc["cumle_sayisi"], "bulgu": sonuc["bulgu_sayisi"],
             "K": tur["K"], "C": tur["Ç"], "U": tur["Ü"], "kimlikler": dict(kimlik),
             "cv": None if cv is None else round(cv, 3)}
    if gid == "G7":
        kayit["olgu"] = olgu_denetimi(metin)
    return kayit


def main(ham, cikti):
    ham = Path(ham)
    sonuc = {}
    for dosya in sorted(ham.glob("*__*.md")):
        etiket, kosul = dosya.stem.split("__")
        m = re.match(r"^(.*?)(?:-t(\d+))?$", etiket)
        taban, tekrar = m[1], int(m[2] or 1)
        bolumler = bolumle(dosya.read_text(encoding="utf-8"))
        kayit = {"eksik_gorev": sorted(set(gorevler) - set(bolumler)),
                 "gorevler": {gid: {"metin": t, **olc(t, gid)} for gid, t in bolumler.items() if gid in gorevler}}
        sonuc.setdefault(taban, {}).setdefault(str(tekrar), {})[kosul] = kayit
    Path(cikti).write_text(json.dumps(sonuc, ensure_ascii=False, indent=1), encoding="utf-8")

    def ozet(kayit):
        gs = list(kayit["gorevler"].values())
        kelime = sum(g["kelime"] for g in gs) or 1
        cv = [g["cv"] for g in gs if g["cv"] is not None]
        tekduze = sum(1 for g in gs if "tekdüze-boy" in g["kimlikler"])
        g7 = kayit["gorevler"].get("G7", {}).get("olgu", {"eksik": ["?"], "fazla_sayi": []})
        return {"bulgu100": 100 * sum(g["bulgu"] for g in gs) / kelime, "K": sum(g["K"] for g in gs),
                "C": sum(g["C"] for g in gs), "U": sum(g["U"] for g in gs), "tekduze": tekduze,
                "cv": statistics.mean(cv) if cv else 0, "olgu_eksik": len(g7["eksik"]), "olgu_fazla": len(g7["fazla_sayi"]),
                "eksik_gorev": len(kayit["eksik_gorev"])}

    print(f"{'yapılandırma':<12} {'koşul':<7} {'n':>2} {'bulgu/100k':>11} {'Ç':>5} {'tekdüze':>8} {'boy-CV':>7} {'G7 eksik olgu':>14}")
    tablo = {}
    for taban, tekrarlar in sonuc.items():
        for kosul in ("kapali", "acik"):
            satirlar = [ozet(t[kosul]) for t in tekrarlar.values() if kosul in t]
            if not satirlar:
                continue
            def ort(a):
                return statistics.mean(s[a] for s in satirlar)
            tablo[(taban, kosul)] = {"n": len(satirlar), **{a: ort(a) for a in satirlar[0]},
                                      "bulgu100_min": min(s["bulgu100"] for s in satirlar), "bulgu100_max": max(s["bulgu100"] for s in satirlar)}
            t = tablo[(taban, kosul)]
            print(f"{taban:<12} {kosul:<7} {t['n']:>2} {t['bulgu100']:>6.2f} ({t['bulgu100_min']:.2f}-{t['bulgu100_max']:.2f}) {t['C']:>5.1f} {t['tekduze']:>8.1f} {t['cv']:>7.2f} {t['olgu_eksik']:>14.1f}")
    Path(str(cikti).replace(".json", "_tablo.json")).write_text(
        json.dumps({f"{a}|{b}": v for (a, b), v in tablo.items()}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
