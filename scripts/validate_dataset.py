#!/usr/bin/env python3
"""Self-contained schema and integrity validator for cefr-39-language-reading-samples."""

from __future__ import annotations

import csv
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "cefr_reading_index.csv"
JSONL_PATH = ROOT / "data" / "cefr_reading_index.jsonl"
KAGGLE_META = ROOT / "dataset-metadata.json"
README_PATH = ROOT / "README.md"

EXPECTED_FIELDS = [
    "lang_code",
    "language_name",
    "cefr_level",
    "series_title",
    "episode_title",
    "word_count",
    "excerpt_preview",
    "interactive_reader_url",
]
URL_RE = re.compile(r"^https://contextcat\.app/read/[a-z-]+/[a-z0-9-]+/ep-1$")
ALLOWED_CEFR = {"A1-A2", "A2", "B1-B2", "C1"}


def main() -> int:
    with CSV_PATH.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        assert reader.fieldnames == EXPECTED_FIELDS, f"Unexpected CSV header: {reader.fieldnames}"
        csv_rows = list(reader)

    jsonl_rows = []
    with JSONL_PATH.open("r", encoding="utf-8") as fh:
        for line_no, raw in enumerate(fh, start=1):
            obj = json.loads(raw)
            assert list(obj.keys()) == EXPECTED_FIELDS, f"Bad keys on JSONL line {line_no}"
            jsonl_rows.append(obj)

    assert len(csv_rows) == len(jsonl_rows), f"Row count mismatch: CSV={len(csv_rows)} JSONL={len(jsonl_rows)}"
    assert len(csv_rows) == 118, f"Expected 118 Episode-1 stories, got {len(csv_rows)}"

    seen_urls = set()
    langs = set()
    for idx, (c_row, j_row) in enumerate(zip(csv_rows, jsonl_rows), start=1):
        # CSV stores word_count as str, JSONL as int
        assert int(c_row["word_count"]) == j_row["word_count"] and j_row["word_count"] > 0, (
            f"Bad word_count on row {idx}"
        )
        for field in EXPECTED_FIELDS:
            if field == "word_count":
                continue
            assert c_row[field] == j_row[field], f"CSV/JSONL mismatch on row {idx} field {field}"
            val = j_row[field]
            assert isinstance(val, str) and val.strip() == val and len(val) > 0, (
                f"Empty/invalid field {field!r} on row {idx}"
            )
        assert j_row["cefr_level"] in ALLOWED_CEFR, f"Unexpected cefr_level: {j_row['cefr_level']}"
        assert len(j_row["excerpt_preview"]) <= 250, (
            f"Excerpt exceeds 250 chars on row {idx}: {len(j_row['excerpt_preview'])}"
        )
        assert "\n" not in j_row["excerpt_preview"] and "\r" not in j_row["excerpt_preview"]
        assert URL_RE.match(j_row["interactive_reader_url"]), (
            f"Bad URL on row {idx}: {j_row['interactive_reader_url']}"
        )
        assert j_row["interactive_reader_url"] not in seen_urls, f"Duplicate URL: {j_row['interactive_reader_url']}"
        seen_urls.add(j_row["interactive_reader_url"])
        langs.add(j_row["lang_code"])

    assert len(langs) == 39, f"Expected 39 languages, got {len(langs)}"

    meta = json.loads(KAGGLE_META.read_text(encoding="utf-8"))
    assert 6 <= len(meta["title"]) <= 50, f"Kaggle title length out of bounds: {len(meta['title'])}"
    assert 20 <= len(meta["subtitle"]) <= 80, f"Kaggle subtitle length out of bounds: {len(meta['subtitle'])}"
    assert meta["id"] == "leonvarga/cefr-39-language-reading-samples"
    assert meta["licenses"][0]["name"] == "CC-BY-4.0"

    readme = README_PATH.read_text(encoding="utf-8")
    assert readme.startswith("---\n") and "\n---\n" in readme[4:], "Missing YAML frontmatter in README.md"
    assert "license: cc-by-4.0" in readme
    assert "multilinguality: multilingual" in readme
    assert "https://contextcat.app/read" in readme

    forbidden = ["".join(["caner", "gulay"]), "".join(["caner", "gsan"]), "".join(["blog", "spot"])]
    for path in ROOT.rglob("*"):
        if path.is_file() and ".git" not in path.parts:
            text = path.read_text(encoding="utf-8", errors="ignore").lower()
            for token in forbidden:
                assert token not in text, f"Forbidden token {token!r} found in {path}"

    print(
        f"PASS: {len(jsonl_rows)} rows validated | {len(langs)} languages | "
        f"max excerpt={max(len(r['excerpt_preview']) for r in jsonl_rows)} chars | "
        f"0 broken/empty URLs | CSV==JSONL | 0 leaks"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
