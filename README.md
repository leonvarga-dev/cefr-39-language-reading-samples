---
license: cc-by-4.0
pretty_name: CEFR 39-Language Graded Reading Samples (A1-C1)
task_categories:
  - text-classification
  - translation
  - text-generation
language:
  - ar
  - bg
  - ca
  - cs
  - da
  - de
  - el
  - en
  - es
  - et
  - fi
  - fr
  - he
  - hr
  - hu
  - is
  - it
  - ja
  - ko
  - lt
  - lv
  - mt
  - nl
  - no
  - pl
  - pt
  - ro
  - ru
  - sk
  - sl
  - sq
  - sr
  - sv
  - th
  - tr
  - uk
  - zh
multilinguality: multilingual
size_categories:
  - n<1K
tags:
  - language-learning
  - cefr
  - comprehensible-input
  - graded-readers
  - nlp
configs:
  - config_name: default
    data_files:
      - split: train
        path: data/cefr_reading_index.jsonl
---

# CEFR 39-Language Graded Reading Samples

A structured, open-license (`CC-BY-4.0`) multilingual index and short public excerpt dataset covering **118 Episode-1 graded short stories** calibrated across **CEFR A1–A2, A2, B1–B2, and C1** in **39 languages** (including under-resourced European and Asian languages such as Albanian, Catalan, Croatian, Danish, Estonian, Finnish, Hebrew, Icelandic, Latvian, Lithuanian, Maltese, Serbian, Slovak, Slovenian, Thai, and Ukrainian).

Every entry links to its free, publicly accessible interactive web reader on [ContextCat](https://contextcat.app/read), where readers can tap any word to inspect its meaning in that exact sentence.

## Dataset Overview

- **Total entries:** `118` public Episode-1 graded stories (zero paywalled episodes)
- **Languages:** `39` reading languages (including separate Brazilian/European Portuguese and Simplified/Traditional Chinese editions)
- **CEFR distribution:**
  - `A1-A2` (Beginner — *Lost Things Office*): `39` stories (1 per language)
  - `A2` (Upper-Beginner — *Yuki in London*): `1` story (`en`)
  - `B1-B2` (Intermediate — *The Swap*): `39` stories (1 per language)
  - `C1` (Advanced — *Margin Notes*): `39` stories (1 per language)
- **Combined Episode-1 word count:** `75,602` words across all 39 languages
- **Excerpt preview cap:** `<= 250` Unicode characters per entry
- **Formats:** `data/cefr_reading_index.csv` (UTF-8 CSV) and `data/cefr_reading_index.jsonl` (UTF-8 JSON Lines)
- **License:** Creative Commons Attribution 4.0 International (`CC-BY-4.0`)

## 39-Language Breakdown

| Language | Code | Native Name | Stories | CEFR Levels | Total Words | Web Reader |
|---|---|---|---:|---|---:|---|
| Albanian | `sq` | Shqip | 3 | A1-A2, B1-B2, C1 | 1,864 | [Read](https://contextcat.app/read/sq) |
| Arabic | `ar` | العربية | 3 | A1-A2, B1-B2, C1 | 1,616 | [Read](https://contextcat.app/read/ar) |
| Bulgarian | `bg` | Български | 3 | A1-A2, B1-B2, C1 | 1,640 | [Read](https://contextcat.app/read/bg) |
| Catalan | `ca` | Català | 3 | A1-A2, B1-B2, C1 | 2,027 | [Read](https://contextcat.app/read/ca) |
| Chinese (Simplified) | `zh` | 简体中文 | 3 | A1-A2, B1-B2, C1 | 3,186 | [Read](https://contextcat.app/read/zh) |
| Chinese (Traditional) | `zh-tw` | 繁體中文 | 3 | A1-A2, B1-B2, C1 | 2,470 | [Read](https://contextcat.app/read/zh-tw) |
| Croatian | `hr` | Hrvatski | 3 | A1-A2, B1-B2, C1 | 1,668 | [Read](https://contextcat.app/read/hr) |
| Czech | `cs` | Čeština | 3 | A1-A2, B1-B2, C1 | 1,681 | [Read](https://contextcat.app/read/cs) |
| Danish | `da` | Dansk | 3 | A1-A2, B1-B2, C1 | 1,773 | [Read](https://contextcat.app/read/da) |
| Dutch | `nl` | Nederlands | 3 | A1-A2, B1-B2, C1 | 1,943 | [Read](https://contextcat.app/read/nl) |
| English | `en` | English | 4 | A1-A2, A2, B1-B2, C1 | 2,009 | [Read](https://contextcat.app/read/en) |
| Estonian | `et` | Eesti | 3 | A1-A2, B1-B2, C1 | 1,699 | [Read](https://contextcat.app/read/et) |
| Finnish | `fi` | Suomi | 3 | A1-A2, B1-B2, C1 | 1,451 | [Read](https://contextcat.app/read/fi) |
| French | `fr` | Français | 3 | A1-A2, B1-B2, C1 | 1,963 | [Read](https://contextcat.app/read/fr) |
| German | `de` | Deutsch | 3 | A1-A2, B1-B2, C1 | 1,865 | [Read](https://contextcat.app/read/de) |
| Greek | `el` | Ελληνικά | 3 | A1-A2, B1-B2, C1 | 1,719 | [Read](https://contextcat.app/read/el) |
| Hebrew | `he` | עברית | 3 | A1-A2, B1-B2, C1 | 1,486 | [Read](https://contextcat.app/read/he) |
| Hungarian | `hu` | Magyar | 3 | A1-A2, B1-B2, C1 | 1,470 | [Read](https://contextcat.app/read/hu) |
| Icelandic | `is` | Íslenska | 3 | A1-A2, B1-B2, C1 | 1,809 | [Read](https://contextcat.app/read/is) |
| Italian | `it` | Italiano | 3 | A1-A2, B1-B2, C1 | 1,796 | [Read](https://contextcat.app/read/it) |
| Japanese | `ja` | 日本語 | 3 | A1-A2, B1-B2, C1 | 3,508 | [Read](https://contextcat.app/read/ja) |
| Korean | `ko` | 한국어 | 3 | A1-A2, B1-B2, C1 | 1,300 | [Read](https://contextcat.app/read/ko) |
| Latvian | `lv` | Latviešu | 3 | A1-A2, B1-B2, C1 | 1,612 | [Read](https://contextcat.app/read/lv) |
| Lithuanian | `lt` | Lietuvių | 3 | A1-A2, B1-B2, C1 | 1,713 | [Read](https://contextcat.app/read/lt) |
| Maltese | `mt` | Malti | 3 | A1-A2, B1-B2, C1 | 1,886 | [Read](https://contextcat.app/read/mt) |
| Norwegian | `no` | Norsk | 3 | A1-A2, B1-B2, C1 | 1,728 | [Read](https://contextcat.app/read/no) |
| Polish | `pl` | Polski | 3 | A1-A2, B1-B2, C1 | 1,490 | [Read](https://contextcat.app/read/pl) |
| Portuguese | `pt` | Português | 3 | A1-A2, B1-B2, C1 | 1,904 | [Read](https://contextcat.app/read/pt) |
| Portuguese (Brazil) | `pt-br` | Português (Brasil) | 3 | A1-A2, B1-B2, C1 | 1,866 | [Read](https://contextcat.app/read/pt-br) |
| Romanian | `ro` | Română | 3 | A1-A2, B1-B2, C1 | 1,812 | [Read](https://contextcat.app/read/ro) |
| Russian | `ru` | Русский | 3 | A1-A2, B1-B2, C1 | 1,784 | [Read](https://contextcat.app/read/ru) |
| Serbian | `sr` | Српски | 3 | A1-A2, B1-B2, C1 | 1,809 | [Read](https://contextcat.app/read/sr) |
| Slovak | `sk` | Slovenčina | 3 | A1-A2, B1-B2, C1 | 1,859 | [Read](https://contextcat.app/read/sk) |
| Slovenian | `sl` | Slovenščina | 3 | A1-A2, B1-B2, C1 | 1,667 | [Read](https://contextcat.app/read/sl) |
| Spanish | `es` | Español | 3 | A1-A2, B1-B2, C1 | 1,962 | [Read](https://contextcat.app/read/es) |
| Swedish | `sv` | Svenska | 3 | A1-A2, B1-B2, C1 | 1,683 | [Read](https://contextcat.app/read/sv) |
| Thai | `th` | ไทย | 3 | A1-A2, B1-B2, C1 | 5,988 | [Read](https://contextcat.app/read/th) |
| Turkish | `tr` | Türkçe | 3 | A1-A2, B1-B2, C1 | 1,349 | [Read](https://contextcat.app/read/tr) |
| Ukrainian | `uk` | Українська | 3 | A1-A2, B1-B2, C1 | 1,547 | [Read](https://contextcat.app/read/uk) |

## Schema

Every row in `data/cefr_reading_index.csv` and `data/cefr_reading_index.jsonl` contains 8 non-empty fields:

| Column | Type | Description |
|---|---|---|
| `lang_code` | `string` | Language identifier (`ar`, `es`, `pt-br`, `zh-tw`, etc.) |
| `language_name` | `string` | English display name for the reading language |
| `cefr_level` | `string` | CEFR difficulty band (`A1-A2`, `A2`, `B1-B2`, or `C1`) |
| `series_title` | `string` | Localized title of the graded story series |
| `episode_title` | `string` | Localized title of Episode 1 |
| `word_count` | `int` | Total word/token count of the full Episode-1 public reading passage |
| `excerpt_preview` | `string` | Short opening excerpt (`<= 250` Unicode characters) from the public Episode-1 text |
| `interactive_reader_url` | `string` | Canonical public URL for the full interactive tap-to-explain reader (`https://contextcat.app/read/...`) |

## Example Usage

### Python (`datasets` / HuggingFace)

```python
from datasets import load_dataset

ds = load_dataset("leonvarga-dev/cefr-39-language-reading-samples", split="train")
a1_samples = ds.filter(lambda row: row["cefr_level"] == "A1-A2")
print(f"Parallel A1-A2 samples: {len(a1_samples)} languages")
print(a1_samples[0])
```

### Python (`pandas`)

```python
import pandas as pd

df = pd.read_csv("data/cefr_reading_index.csv")
print(df.groupby("cefr_level")["word_count"].describe())
```

## Validation

Run the self-contained validator to verify row counts, 39-language coverage, excerpt bounds, URL structure, and CSV/JSONL parity:

```bash
python3 scripts/validate_dataset.py
```

## Interactive Web Reader & Companion Tools

- Browse all 39 languages and read full Episode-1 stories free with in-sentence tap explanations: [https://contextcat.app/read](https://contextcat.app/read)
- Open-source MCP server for fetching live CEFR stories in Markdown: [leonvarga-dev/contextcat-stories-mcp](https://github.com/leonvarga-dev/contextcat-stories-mcp)

## License & Citation

Released under **Creative Commons Attribution 4.0 International (`CC-BY-4.0`)**.

```bibtex
@dataset{varga_2026_cefr_39_language_reading_samples,
  author       = {Varga, Leon},
  title        = {CEFR 39-Language Graded Reading Samples (A1--C1)},
  year         = {2026},
  publisher    = {Leon Varga},
  url          = {https://contextcat.app/read},
  license      = {CC-BY-4.0}
}
```
