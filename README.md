<p align="center">
  <img src="docs/kapak.png" alt="Türkçe Usta: the letters ç, ğ, ı, ö, ş and ü" width="100%">
</p>

<p align="center"><b>English</b> · <a href="README.tr.md">Türkçe</a></p>

# Türkçe Usta

Türkçe Usta is an **agent skill** that helps language models write and edit Turkish the way a careful native writer would. It is for anyone who uses Claude, ChatGPT/Codex, Gemini or Antigravity to produce Turkish text: e-mails, petitions, articles, product copy, scripts, voice-over, social posts.

Models know Turkish but use only a narrow slice of it. In Turkish, the main trace of AI writing is not a list of giveaway words but **monotony**: every sentence in subject-object-verb order, every relation joined with *ve, ama, çünkü* ("and, but, because"), every sentence about the same length. English "humanizer" or "no AI slop" tools look for words such as *delve* or *crucial*; Turkish has no direct equivalents, so those tools miss the problem ([references/12-yz-oruntuleri.md](references/12-yz-oruntuleri.md)).

Version 4 therefore does not hand the model a list of banned words. It hands it **material**: an inventory of Turkish sentence types, connectors, suffixes and punctuation, plus a catalogue of Turkish AI patterns, and lets meaning, reader and ear decide.

<p align="center">
  <a href="https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip">
    <img src="https://img.shields.io/badge/Download-turkce--usta.zip-9A3B26?style=for-the-badge" alt="Download: turkce-usta.zip">
  </a>
</p>

<p align="center">
  <img src="docs/once-sonra.png" alt="Left: identical grey blocks in a grid. Right: ink strokes of varying length and weight" width="100%">
</p>

The image above is a concept illustration, not test output: on the left, sentences of identical shape and length; on the right, the varied rhythm the skill aims for. It matches the v4 idea of "monotony is the trace".

## Contents

- [Features](#features)
- [What is new in 4.0.0](#what-is-new-in-400)
- [How it works](#how-it-works)
- [Installation](#installation)
- [Usage](#usage)
- [The `denetle.py` checker](#the-denetlepy-checker)
- [Keeping the skill up to date](#keeping-the-skill-up-to-date)
- [Troubleshooting](#troubleshooting)
- [Privacy](#privacy)
- [Related projects](#related-projects)
- [License](#license)

## Features

- **Material, not restrictions.** Every Turkish connector is allowed, including rare ones such as *lakin*, *zira*, *hâlbuki*, *gelgelelim*. The only test is whether the chosen form does the best job in that sentence. Version 3's "marked-word budget" is gone.
- **Sentence-type inventory.** Sentences classified on four axes (predicate, word order, meaning, structure) with examples and when to use each: canonical and inverted, elliptical, question, exclamation, sequential, coordinated, complex sentences ([11](references/11-cumle-turleri.md)).
- **Connector inventory.** Connectors grouped by relation (contrast, cause, result, addition, condition, time, explanation, example, emphasis) with nuance and punctuation, so a contrast can be *ama*, *oysa*, *ne var ki* or *hâlbuki* depending on what it means ([03](references/03-baglaclar-ve-gecisler.md)).
- **Punctuation reference.** TDK spelling-guide rules for each mark, the apostrophe, numbers, dates and times, and *de/da*, *ki*, *mi* ([10](references/10-noktalama.md), detailed spelling in [07](references/07-tdk-yazim-ve-noktalama.md)).
- **Turkish AI pattern catalogue.** Structure and rhythm patterns (Y1-Y9), phrase patterns (S1-S8) and format patterns (B1-B4), each with a counter-move and an evidence label: independent study, community guide, commercial vendor or unmeasured observation ([12](references/12-yz-oruntuleri.md)).
- **Fact lock.** Every fact, number, attribution, degree of certainty and cause-effect order in the source is kept. Nothing new is added; if concrete data is needed the skill leaves a `[somut veri: ...]` placeholder ([08](references/08-yz-izleri-ve-olgu-kilidi.md)).
- **User first.** Length, format and tone limits given by the user override every style rule. If the user's own writing is available, its sentence length, form of address and vocabulary level are adopted.
- **Four modes.** `yaz` (write), `düzelt` (edit, default), `denetle` (audit with K/Ç/Ü findings: definite error, translation or AI trace, style suggestion), `imla` (spelling, with a `Wrong → Right → Rule` table).
- **Register profiles.** Chat, blog, technical, corporate, official, academic, literary, UX, voice-over and social media ([09](references/09-sicil-ve-ornekler.md)).
- **Offline checker.** `scripts/denetle.py` uses only the Python standard library; no network, no external packages.

## What is new in 4.0.0

| Area | 3.0.0 | 4.0.0 |
|---|---|---|
| Approach | Rare connectors limited by a budget (1-2 per text) | No count limit; only near repetition of the same connector is flagged |
| `SKILL.md` | Long rule text | Short four-step flow; details live in the references |
| Activation | Manual in Claude Code (`disable-model-invocation: true`) | Activates on its own for long or outgoing Turkish text; `/turkce-usta` still works |
| References | 9 files | 12 files: new `10-noktalama`, `11-cumle-turleri`, `12-yz-oruntuleri`; `03` rewritten as a connector inventory |
| `denetle.py` | `işaretli-bütçe`, `işaretli-tekrar` | Those removed; new phrase patterns, closing patterns and a uniform sentence length check (`tekdüze-boy`) |
| Updating | None | Built-in method for adding new AI patterns (see below) |

Full list: [CHANGELOG.md](CHANGELOG.md).

## How it works

### Trigger and flow

```mermaid
flowchart TD
    A["Request"] --> B{"Long or outgoing<br/>Turkish text?"}
    B -- "No: short chat reply,<br/>code or code comment" --> Z["Skill not needed"]
    B -- "Yes, or the user says<br/>'Türkçeleştir', 'düzelt', 'imla'<br/>or types /turkce-usta" --> M["Pick mode:<br/>yaz / düzelt / denetle / imla"]
    M --> S1["Step 1 · Draft<br/>reader, medium, register, address"]
    S1 --> S2["Step 2 · Pattern scan<br/>catalogue 12 + optional denetle.py"]
    S2 --> S3["Step 3 · Diversify<br/>sentence types, connectors,<br/>suffixes, rhythm"]
    S3 --> S4["Step 4 · Punctuation and TDK"]
    S4 --> L{"Fact lock:<br/>every fact, number and<br/>attribution kept?"}
    L -- "No" --> S3
    L -- "Yes" --> R["Read aloud once"]
    R --> O["Output: text only<br/>or findings / table by mode"]
```

The skill's description tells the agent to use it without being asked for long or outgoing Turkish text; when editing, step 1 is the source text. Step 2 findings are hints, not verdicts.

### Reference map

```mermaid
flowchart LR
    SK["SKILL.md<br/>4-step flow"]
    SK --> P["Pattern scan"]
    SK --> V["Diversify"]
    SK --> T["Punctuation and TDK"]
    SK --> X["Context"]
    P --> R12["12 AI pattern catalogue"]
    P --> R08["08 Translation traces<br/>and fact lock"]
    V --> R11["11 Sentence types"]
    V --> R03["03 Connector inventory"]
    V --> R02["02 Suffixes, moods,<br/>sound changes"]
    V --> R04["04 Vocabulary<br/>and variety"]
    V --> R05["05 Tone and rhythm"]
    V --> R01["01 Sentence and<br/>information structure"]
    T --> R10["10 Punctuation"]
    T --> R07["07 Detailed TDK spelling"]
    X --> R09["09 Registers and examples"]
    X --> R06["06 Voice-over and<br/>video scripts"]
```

The model opens only the file the task needs; most reference files start with a table of contents (all except 03, 10 and 11, which open with a summary).

| File | Open when |
|---|---|
| [12-yz-oruntuleri.md](references/12-yz-oruntuleri.md) | Pattern scan; living catalogue and update method |
| [11-cumle-turleri.md](references/11-cumle-turleri.md) | Sentence types and how to vary them |
| [03-baglaclar-ve-gecisler.md](references/03-baglaclar-ve-gecisler.md) | Connector inventory: groups, nuance, punctuation |
| [10-noktalama.md](references/10-noktalama.md) | TDK punctuation, apostrophe, numbers and dates, de/da/ki/mi |
| [01-cumle-ve-bilgi-yapisi.md](references/01-cumle-ve-bilgi-yapisi.md) | Word order, focus, left branching, sentence faults |
| [02-ekler-kipler-ve-ses-olaylari.md](references/02-ekler-kipler-ve-ses-olaylari.md) | Suffix order and harmony, mood, aspect, voice |
| [04-soz-varligi-ve-cesitlilik.md](references/04-soz-varligi-ve-cesitlilik.md) | Word choice, near synonyms, repetition, empty verbs, idioms |
| [05-anlatim-duygu-ve-ritim.md](references/05-anlatim-duygu-ve-ritim.md) | Emotion, reduplication, figures of speech, openings and closings, rhythm |
| [06-seslendirme-ve-video-metni.md](references/06-seslendirme-ve-video-metni.md) | Writing for the ear: video, podcast, voice-over |
| [07-tdk-yazim-ve-noktalama.md](references/07-tdk-yazim-ve-noktalama.md) | Detailed spelling: compounds, circumflex, suffixes on terms |
| [08-yz-izleri-ve-olgu-kilidi.md](references/08-yz-izleri-ve-olgu-kilidi.md) | Translation traces, structural traps, fact lock, false positives |
| [09-sicil-ve-ornekler.md](references/09-sicil-ve-ornekler.md) | Register profiles, official correspondence, before/after examples |

### A before/after example

From [09-sicil-ve-ornekler.md](references/09-sicil-ve-ornekler.md) (a reference example written for the skill, not a model output):

| Before | After |
|---|---|
| Dosyayı gönderecektik, lakin imza tamamlanmadı. Bugün iletemiyoruz, zira imza eksik. İmza tamamlanınca dosyayı iletme nezaketini gösterebilir misiniz? | Dosyayı gönderecektik ama imza eksik olduğu için bugün gönderemiyoruz. İmza tamamlanınca dosyayı gönderir misiniz? |

The problem is not *lakin* or *zira* themselves: the same reason is stated twice and the request is wrapped in a stilted phrase. The plan, today's obstacle and the conditional request are all kept.

## Installation

Download the package: **[turkce-usta.zip](https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip)**. The archive contains a `turkce-usta/` folder with `SKILL.md`, `references/`, `scripts/` and `LICENSE`. The link always points to the latest published release.

### Claude Code

macOS / Linux:

```bash
curl -L -o turkce-usta.zip https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip
mkdir -p ~/.claude/skills
unzip -o turkce-usta.zip -d ~/.claude/skills
```

Windows (PowerShell):

```powershell
Invoke-WebRequest https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip -OutFile turkce-usta.zip
Expand-Archive turkce-usta.zip -DestinationPath "$HOME\.claude\skills" -Force
```

You should end up with `~/.claude/skills/turkce-usta/SKILL.md`. Restart Claude Code. The skill now activates on its own for long Turkish text; you can also call it with `/turkce-usta`.

### Codex and ChatGPT desktop

Extract the archive into the user skills folder. Codex reads `~/.agents/skills/`; the older `~/.codex/skills/` is still read for backward compatibility.

```bash
mkdir -p ~/.agents/skills
unzip -o turkce-usta.zip -d ~/.agents/skills
```

On Windows the target is `"$HOME\.agents\skills"`. Restart Codex.

### Antigravity and Gemini CLI

Antigravity's app, IDE and CLI share the global folder `~/.gemini/config/skills/`. Extract the archive there and keep the folder name `turkce-usta`.

Gemini CLI can install straight from the repository:

```bash
gemini skills install https://github.com/yigityildiz0/turkce-usta
```

Or extract the archive into `~/.gemini/skills/` (or the shared `~/.agents/skills/`). In an open session, run `/skills reload` to refresh the list.

### claude.ai

1. Download `turkce-usta.zip`; do not extract it.
2. Go to **Customize → Skills → Add → Upload** and choose the zip. Code execution must be enabled.
3. Ask for Turkish text or an edit, or type `/turkce-usta`.

### ChatGPT

Skill upload is available in Business, Enterprise and Edu workspaces where an admin has enabled it: **Plugins → Skills → Add → Upload from your computer**.

### Gemini (web)

Use **Customize → Skills → Create → Upload** and upload the `turkce-usta` folder or the zip. Gemini takes one skill at a time and expects `SKILL.md` at the root of the upload.

Menu names on hosted platforms change often; if a path differs, check that platform's current documentation.

## Usage

Without a mode, the skill works in `düzelt` (edit) mode and returns only the cleaned text.

```text
/turkce-usta düzelt: Bu yeni özellik, kullanıcıların kendi verilerini daha etkili bir şekilde yönetmelerine olanak sağlayarak önemli bir rol oynamaktadır.
```

```text
/turkce-usta yaz: Belediyeye sokak lambası arızası için resmî bir dilekçe. Ad, adres ve tarih yer tutucu olsun.
```

```text
/turkce-usta denetle: (paste your text here)
```

```text
/turkce-usta imla: Sende yarınki toplantıya gelecekmisin?
```

On platforms that activate it automatically, a plain request such as "Bu e-postayı doğallaştır" (make this e-mail sound natural) is enough.

## The `denetle.py` checker

A deterministic pre-scan that the skill runs in step 2 when it can execute code. Python 3, standard library only.

```bash
python -B scripts/denetle.py text.md --sicil blog
python -B scripts/denetle.py script.txt --sicil seslendirme --json
cat text.txt | python -B scripts/denetle.py - --sicil sohbet
```

- **Registers (`--sicil`):** `sohbet`, `blog`, `teknik`, `kurumsal`, `resmi`, `akademik`, `edebi`, `ux`, `seslendirme`, `sosyal`. The old `--register` flag still works.
- **Finding types:** `K` definite spelling error, `Ç` translation or AI trace, `Ü` style suggestion.
- **Exit codes:** `0` no definite error, `1` definite spelling error found, `2` input or CLI error.
- **Scope:** spelling (common misspellings, *de/da*, *ki*, *mi*, apostrophes on institutions and abbreviations, numbers, times), stock phrases and openings/closings from the catalogue, repeated connectors, content-word and sentence-opening repetition, `-arak` and `-mektedir` pile-ups, uniform sentence length, voice-over checks. Markdown code, tables, link targets and block quotes are left alone.

Sample run on [`docs/ornek-metin.txt`](docs/ornek-metin.txt), a deliberately stilted 67-word paragraph written for this purpose (generic, no real text). The command and its complete output:

```bash
python -I scripts/denetle.py --sicil blog docs/ornek-metin.txt
```

```text
blog | 67 kelime | 8 cümle | 7 bulgu
1:1 [Ç] kalıp-açılış  Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru. → "Günümüzün hızla değişen dünyasında"
1:57 [Ç] kalıp  Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru. → "büyük bir önem taşımaktadır"
1:86 [Ç] kalıp  Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru. → "Önemle belirtmek gerekir ki"
1:233 [Ç] kalıp  Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru. → "kritik bir rol oynamaktadır"
1:262 [Ç] kalıp  Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru. → "Bu bağlamda"
1:478 [Ç] kalıp-kapanış  Bu kalıp gerekli bir vurgu taşıyorsa koru. Çıkarırsan anlamı ve iddianın gücünü koru. → "Sonuç olarak"
1:248 [Ü] makta-yığılması  8 cümlenin 5 tanesinde «-maktadır» veya «-mektedir» var. → "oynamaktadır"
```

The same paragraph also contains "Uzmanlara göre" (vague attribution, S7) and "sadece ... kalmaz, aynı zamanda" (S1, in a form the regex does not match); the script did not flag them. It covers part of the catalogue, not all of it, and it does not judge authorship or factual accuracy.

Tests run from the repository root:

```bash
python -I testler/denetle_test.py
```

The [`docs/v3-degerlendirme-arsivi/`](docs/v3-degerlendirme-arsivi) folder keeps the blind evaluation data of v2.2.0 (6 models, 96 outputs) that was summarised in the v3 README; that evaluation has not been repeated for v4.

## Keeping the skill up to date

The catalogue in `12-yz-oruntuleri.md` is meant to grow with use. When a user says a text "sounds like AI", or the same pattern shows up a second time while editing, the agent follows §5 of that file:

```mermaid
flowchart TD
    A["User: this sounds like AI<br/>or the same pattern appears twice"] --> B["Name the pattern in one sentence<br/>and keep a real example"]
    B --> C["Add a dated line to<br/>§4 New observations"]
    C --> D{"Seen in at least<br/>two separate texts?"}
    D -- "No" --> W["Wait for more evidence"]
    D -- "Yes" --> E["Move it to the table in §1-3<br/>with a number: Y10, S9, B5..."]
    E --> F{"Catchable with<br/>a regular expression?"}
    F -- "Yes" --> G["Add to denetle.py patterns<br/>and check on a sample file"]
    F -- "No" --> H["Catalogue only"]
    G --> I{"No longer seen in<br/>new model versions?"}
    H --> I
    I -- "Yes" --> J["Mark 'retired' with a date,<br/>do not delete"]
```

Rules from §5: entries describe a pattern and the richer alternative, never "do not use word X"; long ban lists can pull a model toward the banned words (the file cites limited evidence for this). Outside §4, other files are changed only when the user asks.

## Troubleshooting

| Symptom | Likely cause and fix |
|---|---|
| The skill does not activate in Claude Code | Check that `~/.claude/skills/turkce-usta/SKILL.md` exists (not a nested `turkce-usta/turkce-usta/`). Restart Claude Code. Short chat replies and code are excluded by design; use `/turkce-usta` to force it. |
| Gemini CLI does not list it | Run `/skills reload` or `/skills list` in the session. |
| `denetle.py` shows garbled Turkish characters on Windows | The script writes UTF-8; switch the console to UTF-8 (for example `chcp 65001`) or use Windows Terminal. Input files must be UTF-8; otherwise the script exits with code `2`. |
| The output is longer than asked | User limits override style rules in v4; restate the limit explicitly in the request. |
| A rare word was flagged | v4 flags only near repetition of the same connector, not rare words themselves. Treat findings as hints. |

## Privacy

The skill is plain text plus one offline Python script. It makes no network requests and collects nothing. What your text goes through depends only on the agent platform you use.

## Related projects

Other Turkish adaptations listed in the catalogue's sources:

- [yucezerey/turkish-anti-ai-skill](https://github.com/yucezerey/turkish-anti-ai-skill)
- [bushrabeg/turkce-humanizer](https://github.com/bushrabeg/turkce-humanizer)

## License

[MIT](LICENSE)
