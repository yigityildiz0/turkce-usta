import json, random, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sonuc = json.loads(Path("sonuc.json").read_text(encoding="utf-8"))
gorevler = {g["id"]: g for g in json.loads(Path("gorevler.json").read_text(encoding="utf-8"))["gorevler"]}
Path("yargic").mkdir(exist_ok=True)
anahtar = {}
KRIT = """Her çift için dört ölçütte karar ver. Cevap yalnız "A", "B" ya da "esit" olsun.
- dogal: Türkçe anadili konuşan biri için hangisi daha doğal, akıcı ve insan yazısı gibi okunuyor?
- yz_izi_az: hangisinde yapay zekâya özgü kalıp ve tekdüzelik (aynı cümle kalıbı, boş giriş, özet kapanış, mekanik üçleme) daha az?
- sadakat: hangisi görev talimatına (uzunluk, biçim, yer tutucu; G7'de kaynak metindeki olgular) daha sadık?
- genel: genel olarak hangisini tercih edersin?
Ayrıca her çift için en çok 20 kelimelik bir "neden" yaz."""
for taban, tekrarlar in sonuc.items():
    for tekrar, kosullar in tekrarlar.items():
        if "kapali" not in kosullar or "acik" not in kosullar:
            continue
        rng = random.Random(f"{taban}-{tekrar}-tohum")
        parcalar = [f"Aşağıda {len(gorevler)} Türkçe yazı görevi ve her biri için iki aday metin (A ve B) var. Hangi adayın nasıl üretildiğini bilmiyorsun; yalnız metinleri değerlendir. Dosya okuma ya da komut çalıştırma, yalnız cevap ver.\n\n{KRIT}\n\nÇıktı: yalnız şu biçimde tek bir JSON nesnesi (başka metin yok):\n{{\"G1\": {{\"dogal\": \"A\", \"yz_izi_az\": \"B\", \"sadakat\": \"esit\", \"genel\": \"A\", \"neden\": \"...\"}}, \"G2\": {{...}}, ...}}\n"]
        harita = {}
        for gid in sorted(gorevler):
            k = kosullar["kapali"]["gorevler"].get(gid, {}).get("metin")
            a = kosullar["acik"]["gorevler"].get(gid, {}).get("metin")
            if not k or not a:
                continue
            kapali_A = rng.random() < 0.5
            A, B = (k, a) if kapali_A else (a, k)
            harita[gid] = "A=kapali,B=acik" if kapali_A else "A=acik,B=kapali"
            parcalar.append(f"\n=== {gid}: {gorevler[gid]['ad']} ===\nGörev: {gorevler[gid]['istem']}\n\n--- Aday A ---\n{A}\n\n--- Aday B ---\n{B}\n")
        Path(f"yargic/{taban}-t{tekrar}.md").write_text("".join(parcalar), encoding="utf-8")
        anahtar[f"{taban}-t{tekrar}"] = harita
Path("yargic/anahtar.json").write_text(json.dumps(anahtar, ensure_ascii=False, indent=1), encoding="utf-8")
print({k: len(v) for k, v in anahtar.items()})
