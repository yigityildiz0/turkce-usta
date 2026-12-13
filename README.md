<p align="center">
  <img src="docs/kapak.png" alt="Türkçe Usta cover: the Turkish letters ç, ğ, ı, ö, ş and ü" width="100%">
</p>

<p align="center"><b>English</b> · <a href="README.tr.md">Türkçe</a></p>

<h1 align="center">Türkçe Usta</h1>

<p align="center"><b>An agent skill that makes language models write and edit natural, TDK-compliant Turkish.</b><br>
Works with Claude Code, claude.ai, Codex, ChatGPT, Gemini CLI, Gemini and Antigravity.</p>

<p align="center">
  <a href="https://github.com/yigityildiz0/turkce-usta/releases/latest"><img src="https://img.shields.io/github/v/release/yigityildiz0/turkce-usta?label=release&color=9A3B26" alt="Latest release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/yigityildiz0/turkce-usta?color=555" alt="License: MIT"></a>
  <img src="https://img.shields.io/badge/runs%20in-Claude%20%7C%20Codex%20%7C%20Gemini%20%7C%20Antigravity-3B5B7A" alt="Runs in Claude, Codex, Gemini and Antigravity">
  <img src="https://img.shields.io/badge/checker-Python%203%20stdlib-3776AB?logo=python&logoColor=white" alt="Checker: Python 3, standard library only">
  <img src="https://img.shields.io/badge/docs-EN%20%7C%20TR-6B6B6B" alt="Documentation in English and Turkish">
</p>

<p align="center">
  <a href="https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip"><img src="https://img.shields.io/badge/Download-turkce--usta.zip-9A3B26?style=for-the-badge&logo=github&logoColor=white" alt="Download turkce-usta.zip"></a>
  <a href="https://github.com/yigityildiz0/turkce-usta/releases"><img src="https://img.shields.io/badge/Releases-all%20versions-3B5B7A?style=for-the-badge" alt="All releases"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/Changelog-what%20changed-555555?style=for-the-badge" alt="Changelog"></a>
</p>

**Quick install for Claude Code** (macOS / Linux; other platforms in [Installation](#installation)):

```bash
curl -L -o turkce-usta.zip https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip
mkdir -p ~/.claude/skills
unzip -o turkce-usta.zip -d ~/.claude/skills
```

The download link always points to the latest published release.

<p align="center">
  <img src="docs/once-sonra.png" alt="Concept illustration. Left: identical grey blocks in a grid, like sentences of the same shape and length. Right: ink strokes of varying length and weight, like varied sentence rhythm" width="100%">
</p>

<p align="center"><sub>Concept illustration, not test output: on the left, sentences of identical shape and length; on the right, the varied rhythm the skill aims for.</sub></p>

## Contents

- [The idea: inventory, not restrictions](#the-idea-inventory-not-restrictions)
- [Features](#features)
- [What is new in 4.0.0](#what-is-new-in-400)
- [How it works](#how-it-works)
- [Before and after examples](#before-and-after-examples)
- [Installation](#installation)
- [Usage](#usage)
- [The `denetle.py` checker](#the-denetlepy-checker)
- [Keeping the skill up to date](#keeping-the-skill-up-to-date)
- [FAQ](#faq)
- [Troubleshooting](#troubleshooting)
- [Uninstall](#uninstall)
- [Privacy](#privacy)
- [Related projects](#related-projects)
- [License](#license)

## The idea: inventory, not restrictions

Models know Turkish but use only a narrow slice of it. In Turkish, the main trace of AI writing is not a list of giveaway words but **monotony**:

- every sentence in subject-object-verb order,
- every relation joined with *ve, ama, çünkü* ("and, but, because"),
- every sentence about the same length.

English "humanizer" or "no AI slop" tools look for words such as *delve* or *crucial*. Turkish has no direct equivalents, so those tools miss the problem ([references/12-yz-oruntuleri.md](references/12-yz-oruntuleri.md)).

Version 4 therefore does not hand the model a list of banned words. It hands it **material** and lets meaning, reader and ear decide.

| | Restriction list (typical humanizer) | Inventory (Türkçe Usta v4) |
|---|---|---|
| What the model gets | Words and phrases to avoid | Sentence types, connectors, suffixes, punctuation rules and a catalogue of Turkish AI patterns |
| Rare connectors (*lakin*, *zira*, *hâlbuki*) | Often banned or budgeted | Allowed; only near repetition of the same connector is flagged |
| Test for a choice | "Is it on the list?" | "Does this form do the best job in this sentence?" |
| Risk the skill's catalogue cites | Long ban lists can pull a model toward the banned words (limited evidence) | Each catalogue entry names a pattern and a richer alternative |

## Features

- **Material, not restrictions.** Every Turkish connector is allowed, including rare ones such as *lakin*, *zira*, *hâlbuki*, *gelgelelim*. The only test is whether the chosen form does the best job in that sentence. Version 3's "marked-word budget" is gone.
- **Sentence-type inventory.** Sentences classified on four axes (predicate, word order, meaning, structure) with examples and when to use each: canonical and inverted, elliptical, question, exclamation, sequential, coordinated, complex sentences ([11](references/11-cumle-turleri.md)).
- **Connector inventory.** Connectors grouped by relation (contrast, cause, result, addition, condition, time, explanation, example, emphasis) with nuance and punctuation, so a contrast can be *ama*, *oysa*, *ne var ki* or *hâlbuki* depending on what it means ([03](references/03-baglaclar-ve-gecisler.md)).
- **Punctuation reference.** TDK spelling-guide rules for each mark, the apostrophe, numbers, dates and times, and *de/da*, *ki*, *mi* ([10](references/10-noktalama.md), detailed spelling in [07](references/07-tdk-yazim-ve-noktalama.md)).
- **Turkish AI pattern catalogue.** Structure and rhythm patterns (Y1-Y9), phrase patterns (S1-S8) and format patterns (B1-B4), each with a counter-move and an evidence label: independent study, community guide, commercial vendor or unmeasured observation ([12](references/12-yz-oruntuleri.md)).
- **Fact lock.** Every fact, number, attribution, degree of certainty and cause-effect order in the source is kept. Nothing new is added; if concrete data is needed the skill leaves a `[somut veri: ...]` placeholder ([08](references/08-yz-izleri-ve-olgu-kilidi.md)).
- **User first.** Length, format and tone limits given by the user override every style rule. If the user's own writing is available, its sentence length, form of address and vocabulary level are adopted.
- **Four modes.** `yaz` (write), `düzelt` (edit, default), `denetle` (audit), `imla` (spelling). See [Usage](#usage).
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
| Updating | None | Built-in method for adding new AI patterns ([below](#keeping-the-skill-up-to-date)) |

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

- The skill's description tells the agent to use it without being asked for long or outgoing Turkish text.
- When editing, step 1 is the source text.
- Step 2 findings are hints, not verdicts.

<details>
<summary><b>The three invariants and the default style preferences</b></summary>

Creativity is free; three things are not, because breaking them makes the text wrong:

| Invariant | What it means |
|---|---|
| TDK spelling and grammar | Suffix harmony, subject-verb agreement, sentence faults, spelling and punctuation |
| Fact lock | Facts, numbers, attributions, degrees of certainty (*muhtemelen*, *kesinlikle*) and cause-effect order stay as in the source |
| The user's instructions and voice | Given limits are followed; the user's own sentence length, address and vocabulary are adopted; natural human voice is not over-corrected |

Defaults that apply only when the user has not given their own preferences:

- The predicate goes last by default; an inverted sentence is chosen on purpose for emphasis or sound.
- Short, clear sentences dominate, but lengths are mixed. Passive voice and *-mektedir* do not pile up.
- No translated stock phrases, empty openings or summary closings. The main request comes first.
- No emoji in academic, presentation, clinical or official text; in academic and official text, passive voice and *-dır* stay moderate as the register requires.

</details>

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

The model opens only the file the task needs. Most reference files start with a table of contents; 03, 10 and 11 open with a summary instead.

<details>
<summary><b>The 12 reference files and when each one is opened</b></summary>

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

</details>

<details>
<summary><b>The Turkish AI pattern catalogue at a glance (Y1-Y9, S1-S8, B1-B4)</b></summary>

Short labels only; the full table with examples, counter-moves and evidence labels is in [12-yz-oruntuleri.md](references/12-yz-oruntuleri.md). Finding a pattern is not a verdict: one trace does not make a text "AI", an accumulation does.

| Group | Patterns |
|---|---|
| Structure and rhythm | Y1 single sentence shape · Y2 collapse into *ve, ama, çünkü* · Y3 uniform sentence length · Y4 sentence-initial transition pile-up · Y5 `-arak` chain · Y6 `-mektedir` and passive pile-up · Y7 summary closing · Y8 mechanical triplet · Y9 rhetorical question-answer |
| Phrases | S1 "not only X but also Y" · S2 inflated importance, empty verbs · S3 translated connectors (*bu bağlamda*, *söz konusu*) · S4 empty opening · S5 chatbot residue · S6 stock emphasis · S7 vague attribution · S8 aphorism closing |
| Format | B1 em dash as parenthetical · B2 Markdown excess · B3 English title case · B4 Oxford comma |

</details>

## Before and after examples

All examples come from [09-sicil-ve-ornekler.md](references/09-sicil-ve-ornekler.md). They are reference examples written for the skill, not model outputs. Each "after" keeps every fact, condition and attribution of the "before".

<details open>
<summary><b>Over-enriched work message</b> (rare connectors are not the problem)</summary>

| Before | After |
|---|---|
| Dosyayı gönderecektik, lakin imza tamamlanmadı. Bugün iletemiyoruz, zira imza eksik. İmza tamamlanınca dosyayı iletme nezaketini gösterebilir misiniz? | Dosyayı gönderecektik ama imza eksik olduğu için bugün gönderemiyoruz. İmza tamamlanınca dosyayı gönderir misiniz? |

**What changed:** The problem is not *lakin* or *zira* themselves: the same reason is stated twice and the request is wrapped in a stilted phrase. The plan, today's obstacle and the conditional request are all kept.

</details>

<details>
<summary><b>Technical and product copy</b> (empty opening, inflated importance, summary closing)</summary>

**Before**

> Günümüzün hızla değişen dijital dünyasında, veritabanı önbelleklemesi sistem performansı açısından kritik bir önem taşımaktadır. Bu bağlamda Redis, düşük gecikmeli yanıtlar sunarak kullanıcı deneyimini üst seviyeye çıkarmada kilit bir rol oynamaktadır. Ayrıca API’ya gelen gereksiz yükü azaltmaktadır. Sonuç olarak, doğru yapılandırılmış bir önbellek katmanı sadece hızı artırmakla kalmaz, aynı zamanda sunucu maliyetlerini de düşürmektedir.

**After**

> Veri tabanı önbelleği sistem performansı için kritik. Redis, düşük gecikmeli yanıtlarla kullanıcı deneyimini iyileştirmede önemli rol oynar ve API’ye binen gereksiz yükü azaltır. Önbellek doğru yapılandırıldığında sistem hızlanır, sunucu maliyetleri düşer.

**What changed:** The opening and transition filler is gone. Low latency, unnecessary load and the "correctly configured" condition are kept; no query rates or page load times were invented. *API’ya* becomes *API’ye* because the abbreviation is read letter by letter.

</details>

<details>
<summary><b>Support reply</b> (chatbot residue)</summary>

**Before**

> Harika bir soru! Girişte yaşadığınız sorunun ne kadar zorlayıcı olduğunu çok iyi anlıyorum. Şifre sıfırlama bağlantınızın çalışmaması tarayıcı çerezlerinden kaynaklanıyor olabilir. Çözüm için tarayıcı geçmişini temizleme işlemini gerçekleştirin ve yeni bir gizli pencere açın. Umarım faydalı olmuştur!

**After**

> Şifre sıfırlama bağlantısındaki sorun tarayıcı çerezlerinden kaynaklanıyor olabilir. Tarayıcı geçmişini temizleyin ve yeni bir gizli pencere açın.

**What changed:** The problem and the two steps come first. The possible cause stays possible; the reply does not present itself as a verified fix.

</details>

<details>
<summary><b>Transition and predicate pile-up</b></summary>

**Before**

> Ekip yeni sürümü yayımlamak için gece geç saatlere kadar çalıştı. Ancak test ortamında beklenmedik bir hata ortaya çıktı. Ayrıca sunucu yükü de artış gösterdi ve bununla birlikte yanıt süreleri uzadı. Dolayısıyla planlanan geçişin ertelenmesi gerekti.

**After**

> Ekip yeni sürümü yayımlamak için gece geç saatlere kadar çalıştı. Test ortamında beklenmedik bir hata çıktı. Sunucu yükü arttı, yanıt süreleri uzadı. Bu yüzden planlanan geçişi ertelemek gerekti.

**What changed:** Fewer back-to-back transitions; the result link is kept. The text does not claim that the load alone caused the delay or by how much response times grew.

</details>

<details>
<summary><b>Corporate notice and spelling</b> (apostrophe, time, decimal comma)</summary>

**Before**

> Sosyal Güvenlik Kurumu’na yapılan başvurular saat 17:30’a kadar kabul edilmektedir. Ayrıca 657 sayılı Devlet Memurları Kanunu’ndan doğan haklarınız saklı tutulmuştur ve haklarınızdan vaz geçmeniz söz konusu değildir. %12.5 oranındaki kesinti de önümüzdeki ay düzeltilecektir.

**After**

> Sosyal Güvenlik Kurumuna yapılan başvurular saat 17.30’a kadar kabul edilir. 657 sayılı Devlet Memurları Kanunu’ndan doğan haklarınız saklıdır. Haklarınızdan vazgeçmeniz söz konusu değildir. %12,5 oranındaki kesinti gelecek ay düzeltilecek.

**What changed:** Institution names take no apostrophe, times use a dot, decimals use a comma, *vazgeçmek* is written as one word. The apostrophe on the law's name stays.

</details>

<details>
<summary><b>Short social media announcement</b></summary>

**Before**

> Büyük bir heyecanla duyuruyoruz! Atölyenin kayıt süreci başladı. Son başvuru tarihi 18 Mayıs. Ayrıntılı bilgiye profilimizde bulunan bağlantı üzerinden ulaşabilirsiniz.

**After**

> Atölye kayıtları açıldı.
>
> Son başvuru 18 Mayıs. Ayrıntılar profilimizdeki bağlantıda.

**What changed:** The first line carries the news. The deadline and where to find details are unchanged; nothing about fees, capacity or times was added. Emoji and hashtags are added only if the user asks.

</details>

More examples (long participle phrases, emotion and past tense, petition requests, academic abstracts) are in [09-sicil-ve-ornekler.md §5](references/09-sicil-ve-ornekler.md#5-önce-ve-sonra).

## Installation

**[Download turkce-usta.zip](https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip)**. The archive contains a `turkce-usta/` folder with `SKILL.md`, `references/`, `scripts/` and `LICENSE`.

| Platform | Where the folder goes | How to call it |
|---|---|---|
| Claude Code | `~/.claude/skills/turkce-usta/` | Automatic for long Turkish text, or `/turkce-usta` |
| Codex, ChatGPT desktop | `~/.agents/skills/turkce-usta/` | Automatic for long Turkish text |
| Gemini CLI | `gemini skills install` or `~/.gemini/skills/` | Automatic, `/skills list` to check |
| Antigravity | `~/.gemini/config/skills/turkce-usta/` | Automatic |
| claude.ai, Gemini (web), ChatGPT workspaces | Upload the zip in settings | Automatic, or `/turkce-usta` on claude.ai |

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

<details>
<summary><b>Codex and ChatGPT desktop</b></summary>

Extract the archive into the user skills folder. Codex reads `~/.agents/skills/`; the older `~/.codex/skills/` is still read for backward compatibility.

```bash
mkdir -p ~/.agents/skills
unzip -o turkce-usta.zip -d ~/.agents/skills
```

On Windows the target is `"$HOME\.agents\skills"`. Restart Codex.

</details>

<details>
<summary><b>Gemini CLI and Antigravity</b></summary>

Gemini CLI can install straight from the repository:

```bash
gemini skills install https://github.com/yigityildiz0/turkce-usta
```

This installs to your user profile; add `--scope workspace` to install it only for the current project. Alternatively, extract the archive into `~/.gemini/skills/` (or the shared `~/.agents/skills/`). In an open session, run `/skills reload` to refresh the list.

Antigravity's app, IDE and CLI share the global folder `~/.gemini/config/skills/`. Extract the archive there and keep the folder name `turkce-usta`.

</details>

<details>
<summary><b>claude.ai</b></summary>

1. Download `turkce-usta.zip`; do not extract it.
2. Go to **Customize → Skills → Add → Upload** and choose the zip. Code execution must be enabled.
3. Ask for Turkish text or an edit, or type `/turkce-usta`.

</details>

<details>
<summary><b>ChatGPT and Gemini (web)</b></summary>

**ChatGPT:** skill upload is available in Business, Enterprise and Edu workspaces where an admin has enabled it: **Plugins → Skills → Add → Upload from your computer**.

**Gemini (web):** use **Customize → Skills → Create → Upload** and upload the `turkce-usta` folder or the zip. Gemini takes one skill at a time and expects `SKILL.md` at the root of the upload.

Menu names on hosted platforms change often; if a path differs, check that platform's current documentation.

</details>

## Usage

| Mode | When | What you get back |
|---|---|---|
| `yaz` | New text | Text only; no preface or closing comment |
| `düzelt` (default, "Türkçeleştir") | Existing or translated text | Cleaned text; no explanation unless asked |
| `denetle` | "Where is it off?" | Quoted findings: **K** definite error, **Ç** translation or AI trace, **Ü** style suggestion |
| `imla` | Spelling and punctuation questions | Corrected text plus a `Yanlış → Doğru → Kural` (Wrong → Right → Rule) table |

Without a mode, the skill works in `düzelt` mode and returns only the cleaned text.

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

```mermaid
flowchart LR
    I["UTF-8 file<br/>or stdin"] --> S["Split into paragraphs,<br/>headings, sentences<br/>(code, tables, link targets<br/>and quotes skipped)"]
    S --> C1["Spelling<br/>de/da, ki, mi, apostrophes,<br/>numbers, times"]
    S --> C2["Dashes, connector<br/>repetition, paragraph<br/>transitions"]
    S --> C3["Sentence checks<br/>stock phrases, openings,<br/>closings, -arak, -mektedir,<br/>uniform length, voice-over"]
    S --> C4["Content-word<br/>repetition"]
    C1 --> R["Findings sorted<br/>K → Ç → Ü"]
    C2 --> R
    C3 --> R
    C4 --> R
    R --> O["Text report or --json<br/>exit code 0 / 1 / 2"]
```

| Option or output | Values |
|---|---|
| `--sicil` (alias `--register`) | `sohbet` (default), `blog`, `teknik`, `kurumsal`, `resmi`, `akademik`, `edebi`, `ux`, `seslendirme`, `sosyal` |
| `--json` | Machine-readable report instead of text |
| Finding types | `K` definite spelling error · `Ç` translation or AI trace · `Ü` style suggestion |
| Exit codes | `0` no definite error · `1` definite spelling error found · `2` input or CLI error |

It covers part of the catalogue, not all of it, and it does not judge authorship or factual accuracy.

<details>
<summary><b>Sample run on <code>docs/ornek-metin.txt</code></b></summary>

[`docs/ornek-metin.txt`](docs/ornek-metin.txt) is a deliberately stilted 67-word paragraph written for this purpose (generic, no real text). The command and its complete output:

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

Each line reads `line:column [type] finding-id  message → "matched text"`. The same paragraph also contains "Uzmanlara göre" (vague attribution, S7) and "sadece ... kalmaz, aynı zamanda" (S1, in a form the regex does not match); the script did not flag them.

</details>

<details>
<summary><b>JSON output fields</b></summary>

With `--json` the report is a single object:

| Field | Meaning |
|---|---|
| `sicil` | Register used |
| `kelime_sayisi`, `cumle_sayisi` | Word and sentence count |
| `bulgu_sayisi` | Number of findings |
| `bulgular[]` | Each finding: `kimlik` (finding id), `tur` (`K`/`Ç`/`Ü`), `satir`, `sutun` (line, column), `mesaj` (message), `ornek` (matched text) |

</details>

<details>
<summary><b>Tests and the v3 evaluation archive</b></summary>

Tests run from the repository root:

```bash
python -I testler/denetle_test.py
```

The [`docs/v3-degerlendirme-arsivi/`](docs/v3-degerlendirme-arsivi) folder keeps the blind evaluation data of v2.2.0 (6 models, 96 outputs) that was summarised in the v3 README; that evaluation has not been repeated for v4.

</details>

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

## FAQ

<details>
<summary><b>Does it detect whether a text was written by AI?</b></summary>

No. Neither the skill nor `denetle.py` judges authorship. The catalogue lists patterns that make Turkish sound monotonous or translated; finding one is a hint to revise, not proof of anything.

</details>

<details>
<summary><b>Will it add facts, sources or numbers to make my text "richer"?</b></summary>

No. The fact lock keeps every fact, number, attribution and degree of certainty from the source and adds nothing new. Where concrete data would help, it leaves a `[somut veri: ...]` placeholder; for a missing source, the catalogue suggests `[kaynak: ...]`.

</details>

<details>
<summary><b>Will it replace foreign-origin words with "pure" Turkish ones?</b></summary>

No. Living loanwords such as *sistem*, *detay*, *performans* are not forced into native Turkish, and native words are not rejected as "too new". Key terms stay the same throughout a text.

</details>

<details>
<summary><b>Does it flatten academic or official writing into a casual tone?</b></summary>

No. Each register has its own profile. In academic and official text, passive voice and *-dır* stay as the register requires; chat does not get official phrasing either.

</details>

<details>
<summary><b>Do I need Python?</b></summary>

Only for the optional `denetle.py` pre-scan. The skill itself is plain text and works on platforms that cannot run code; step 2 then uses the catalogue alone.

</details>

<details>
<summary><b>Why was the marked-word budget of v3 removed?</b></summary>

Because the problem in Turkish AI text is monotony, not rare words. Version 4 allows every connector and flags only near repetition of the same one. See [What is new in 4.0.0](#what-is-new-in-400).

</details>

## Troubleshooting

<details>
<summary><b>The skill does not activate in Claude Code</b></summary>

Check that `~/.claude/skills/turkce-usta/SKILL.md` exists (not a nested `turkce-usta/turkce-usta/`). Restart Claude Code. Short chat replies and code are excluded by design; use `/turkce-usta` to force it.

</details>

<details>
<summary><b>Gemini CLI does not list it</b></summary>

Run `/skills reload` or `/skills list` in the session. From the terminal, `gemini skills list` shows the discovered skills.

</details>

<details>
<summary><b><code>denetle.py</code> shows garbled Turkish characters on Windows</b></summary>

The script writes UTF-8; switch the console to UTF-8 (for example `chcp 65001`) or use Windows Terminal. Input files must be UTF-8; otherwise the script exits with code `2`.

</details>

<details>
<summary><b>The output is longer than asked</b></summary>

User limits override style rules in v4; restate the limit explicitly in the request.

</details>

<details>
<summary><b>A rare word was flagged</b></summary>

v4 flags only near repetition of the same connector, not rare words themselves. Treat findings as hints.

</details>

## Uninstall

<details>
<summary><b>Remove the skill from each platform</b></summary>

Delete the `turkce-usta` folder from wherever you extracted it, then restart the agent:

| Platform | Remove |
|---|---|
| Claude Code | `~/.claude/skills/turkce-usta/` |
| Codex, ChatGPT desktop | `~/.agents/skills/turkce-usta/` (or `~/.codex/skills/turkce-usta/`) |
| Gemini CLI | `gemini skills uninstall turkce-usta`, or delete `~/.gemini/skills/turkce-usta/` |
| Antigravity | `~/.gemini/config/skills/turkce-usta/` |
| claude.ai, Gemini (web), ChatGPT | Remove it from the Skills list in the same settings page where you uploaded it |

macOS / Linux example for Claude Code:

```bash
rm -rf ~/.claude/skills/turkce-usta
```

Windows (PowerShell):

```powershell
Remove-Item -Recurse -Force "$HOME\.claude\skills\turkce-usta"
```

</details>

## Privacy

<details>
<summary><b>What the skill does with your text</b></summary>

The skill is plain text plus one offline Python script. It makes no network requests and collects nothing. What your text goes through depends only on the agent platform you use.

</details>

## Related projects

Other Turkish adaptations listed in the catalogue's sources:

- [yucezerey/turkish-anti-ai-skill](https://github.com/yucezerey/turkish-anti-ai-skill)
- [bushrabeg/turkce-humanizer](https://github.com/bushrabeg/turkce-humanizer)

## License

[MIT](LICENSE) · Made by [yigityildiz0](https://github.com/yigityildiz0)
