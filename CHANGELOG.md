# Changelog

## 4.1.1 (2026-12-13)

- Kalan yönlendirici ifadeler gözlem diline çevrildi: sicil tablosunda "Kaçınılacaklar" yerine "Bu sicilde metni bozan (gözlem)"; cümle başı *ve* ve ünlem cümlesi notları yasak değil kullanım gözlemi.

## 4.1.0 (2026-12-13)

### Added
- `references/13-dil-bagimsiz-ilkeler.md`: language-independent writing principles that also hold in Turkish: decision-first (BLUF) structure, short announcement format, one-read clarity checks with the Ateşman (1997) readability formula as a hint, extra AI tells (answering objections nobody raised, the text describing itself, filling gaps with guesses, hedge stacks), and method tweaks (re-scan after fixing, keep voice-carrying detail).

## 4.0.0 (2026-12-13)

### Changed
- Approach is now "material, not restrictions": every connector, including rare ones (*lakin*, *zira*, *hâlbuki*), is allowed; the marked-word budget is removed from `SKILL.md` and references 02, 04, 07, 08, 09.
- `SKILL.md` rewritten as a short four-step flow: draft, pattern scan, diversify, punctuation and TDK. Three invariants: TDK grammar and spelling, fact lock, the user's instructions and voice.
- The skill now activates on its own for long or outgoing Turkish text (`disable-model-invocation` removed); `/turkce-usta` still works.
- `references/03-baglaclar-ve-gecisler.md` rewritten as a connector inventory grouped by relation, with nuance and punctuation.
- `scripts/denetle.py`: `işaretli-bütçe` and `işaretli-tekrar` removed; `geçiş-tekrarı` now covers common and rare connectors alike and reports only near repetition of the same connector.

### Added
- `references/10-noktalama.md` (TDK punctuation), `references/11-cumle-turleri.md` (sentence types), `references/12-yz-oruntuleri.md` (living catalogue of Turkish AI patterns with evidence labels and an update method).
- `scripts/denetle.py`: new stock-phrase patterns (*bu bağlamda*, *söz konusu*, *rol oynamak*, *önem taşımak*, *etkili bir şekilde* and others), new closing patterns (*sonuç olarak*, *özetle*), and a uniform sentence length check (`tekdüze-boy`).
- English `README.md`, Turkish `README.tr.md`, Mermaid diagrams for the flow, the reference map and the update loop.
- Tests for the v4 checker behaviour in `testler/denetle_test.py`.

### Moved
- v2.2.0 evaluation data from `testler/*.json` to `docs/v3-degerlendirme-arsivi/`.

## 3.0.0 (2026-12-01)

- Redesign: connector frequency bands with a budget for marked words, new references for vocabulary (04) and voice-over (06), accuracy review against TDK sources, new `denetle.py` checks.
