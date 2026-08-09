#!/usr/bin/env python3
"""
BTX50 Cancer Indicator Scanner

Scans a free-text file for occurrences of the cancer indicator "BTX50".
For each occurrence, checks the five words immediately before and after
whether the word "intense" appears in that window.
Summarises and reports the number of matching occurrences.
"""

import argparse
import re
import sys
from pathlib import Path


def tokenize(text: str) -> list[str]:
    """Split text into words, preserving order and lower-casing for matching."""
    # Keep alphanumeric tokens (including those with hyphens/underscores)
    return re.findall(r"[A-Za-z0-9_\-]+", text)


def find_btx50_with_intense(words: list[str], window: int = 5) -> list[dict]:
    """
    Locate every occurrence of 'BTX50' (case-insensitive) and check
    whether 'intense' appears in the ±window neighbouring words.

    Returns a list of match details.
    """
    matches = []
    target = "btx50"
    intense = "intense"

    for i, word in enumerate(words):
        if word.lower() == target:
            # Determine the slice of neighbouring words (before + after)
            start = max(0, i - window)
            end = min(len(words), i + window + 1)
            neighbours = words[start:i] + words[i + 1 : end]

            has_intense = any(w.lower() == intense for w in neighbours)

            matches.append(
                {
                    "index": i,
                    "word": word,
                    "context": " ".join(words[start:end]),
                    "has_intense": has_intense,
                }
            )

    return matches


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Scan a text file for the cancer indicator BTX50 and count "
            "how many times the word 'intense' appears within five words "
            "before or after each occurrence."
        )
    )
    parser.add_argument(
        "file",
        type=Path,
        help="Path to the free-text file to analyse",
    )
    parser.add_argument(
        "-w",
        "--window",
        type=int,
        default=5,
        help="Number of words to look before/after BTX50 (default: 5)",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Print each matching context",
    )

    args = parser.parse_args()

    if not args.file.is_file():
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    text = args.file.read_text(encoding="utf-8", errors="ignore")
    words = tokenize(text)

    matches = find_btx50_with_intense(words, window=args.window)

    total_btx50 = len(matches)
    with_intense = sum(1 for m in matches if m["has_intense"])

    print("=" * 60)
    print("BTX50 Cancer Indicator Scan Summary")
    print("=" * 60)
    print(f"File analysed          : {args.file}")
    print(f"Window size            : ±{args.window} words")
    print(f"Total BTX50 occurrences: {total_btx50}")
    print(f"BTX50 near 'intense'   : {with_intense}")
    print("=" * 60)

    if args.verbose and matches:
        print("\nDetailed matches:")
        for idx, m in enumerate(matches, 1):
            status = "YES" if m["has_intense"] else "no"
            print(f"\n[{idx}] position {m['index']}  (intense: {status})")
            print(f"    … {m['context']} …")


if __name__ == "__main__":
        main()
