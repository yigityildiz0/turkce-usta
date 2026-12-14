#!/bin/bash
# Kullanım: bash kos_codex.sh <etiket> <model> <efor>
# Örnek:    bash kos_codex.sh sol-medium gpt-6.2-sol medium
# Önce `python hazirla.py` ile komut metinlerini üretin (uretilen/ klasörüne yazılır).
# Çıktılar ham/<etiket>__<koşul>.md dosyalarına gider; koşul "kapali" (skill yok) ya da "acik" (skill metni brief'e gömülü).
cd "$(dirname "$0")" || exit 1
mkdir -p ham temiz_klasor
for kosul in kapali acik; do
  (cd temiz_klasor && codex exec -m "$2" -c model_reasoning_effort="$3" -s read-only --skip-git-repo-check \
     --ephemeral --ignore-user-config --json -o "../ham/$1__$kosul.md" - < "../uretilen/brief_$kosul.md" > "../ham/$1__$kosul.log" 2>&1)
done
