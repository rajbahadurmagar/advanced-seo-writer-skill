#!/usr/bin/env python3
"""Estimate readability, sentence-length variation, and paragraph density.

Offline-only, Python 3.8+ standard library. Cross-platform UTF-8 safe.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Dict, List

WORD_RE = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")
SENT_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")


def strip_markdown(text: str) -> str:
    text = re.sub(r"^---\s*\n.*?\n---\s*\n", "", text, flags=re.DOTALL)
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    text = re.sub(r"`[^`]+`", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]+\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"^#{1,6}\s+.*$", "", text, flags=re.MULTILINE)
    text = re.sub(r"[*_~>#|]", " ", text)
    return text


def count_syllables(word: str) -> int:
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    groups = re.findall(r"[aeiouy]{1,2}", w)
    return max(1, len(groups))


def analyze_readability(text: str) -> Dict[str, object]:
    cleaned = strip_markdown(text)
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", cleaned) if p.strip()]
    sentences: List[str] = []
    long_paragraphs: List[Dict[str, object]] = []

    for idx, p in enumerate(paragraphs, 1):
        p_words = WORD_RE.findall(p)
        p_sents = [s.strip() for s in SENT_SPLIT_RE.split(p.replace("\n", " ")) if WORD_RE.findall(s)]
        if len(p_words) > 130 or len(p_sents) > 5:
            long_paragraphs.append({"paragraph_index": idx, "words": len(p_words), "sentences": len(p_sents)})
        sentences.extend(p_sents)

    words = WORD_RE.findall(cleaned)
    word_count = len(words)
    sent_count = max(1, len(sentences)) if word_count else 0
    syllable_count = sum(count_syllables(w) for w in words)

    if word_count == 0:
        return {
            "word_count": 0,
            "sentence_count": 0,
            "paragraph_count": 0,
            "syllable_count": 0,
            "avg_sentence_words": 0.0,
            "sentence_length_stddev": 0.0,
            "flesch_reading_ease": 0.0,
            "flesch_kincaid_grade": 0.0,
            "long_paragraphs": [],
            "warnings": ["No readable prose found."],
        }

    sent_lengths = [len(WORD_RE.findall(s)) for s in sentences]
    avg_sl = sum(sent_lengths) / len(sent_lengths)
    variance = sum((x - avg_sl) ** 2 for x in sent_lengths) / len(sent_lengths)
    stddev = math.sqrt(variance)

    syl_per_word = syllable_count / word_count
    fre = 206.835 - (1.015 * avg_sl) - (84.6 * syl_per_word)
    fk_grade = (0.39 * avg_sl) + (11.8 * syl_per_word) - 15.59

    warnings: List[str] = []
    if avg_sl > 24:
        warnings.append(f"Average sentence length is high ({avg_sl:.1f} words). Consider breaking dense sentences.")
    if len(sent_lengths) >= 5 and stddev < 3.5:
        warnings.append(f"Low sentence-length variation (std dev {stddev:.1f}). Vary rhythm naturally.")
    if long_paragraphs:
        warnings.append(f"{len(long_paragraphs)} paragraph(s) exceed 130 words or 5 sentences.")
    if fre < 35:
        warnings.append(f"Flesch Reading Ease is low ({fre:.1f}); text may feel dense for web readers.")

    return {
        "word_count": word_count,
        "sentence_count": len(sentences),
        "paragraph_count": len(paragraphs),
        "syllable_count": syllable_count,
        "avg_sentence_words": round(avg_sl, 2),
        "sentence_length_stddev": round(stddev, 2),
        "flesch_reading_ease": round(fre, 2),
        "flesch_kincaid_grade": round(fk_grade, 2),
        "long_paragraphs": long_paragraphs,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze readability and sentence variation.")
    parser.add_argument("file", help="Path to markdown or text file.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args()

    path = Path(args.file)
    if not path.is_file():
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        return 1
    res = analyze_readability(path.read_text(encoding="utf-8"))
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"Words: {res['word_count']} | Sentences: {res['sentence_count']} | Avg sent: {res['avg_sentence_words']} words | StdDev: {res['sentence_length_stddev']}")
        print(f"Flesch Reading Ease: {res['flesch_reading_ease']} | FK Grade: {res['flesch_kincaid_grade']}")
        for w in res["warnings"]:
            print(f"  WARN: {w}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
