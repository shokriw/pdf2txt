#!/usr/bin/env python3
"""Extract Arabic text from a text-based PDF and reshape it for display."""

import argparse
import re
import sys

import arabic_reshaper
import PyPDF2
from bidi.algorithm import get_display


def extract_and_clean_arabic_text(pdf_path):
    text = ""
    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text() or ""

    arabic_words = re.findall(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]+", text)
    cleaned = " ".join(arabic_words)
    return get_display(arabic_reshaper.reshape(cleaned))


def main():
    parser = argparse.ArgumentParser(
        description="Extract Arabic text from a text-based PDF and reshape it for display."
    )
    parser.add_argument("pdf", help="Path to a text-based PDF you are allowed to process")
    parser.add_argument("-o", "--output", default="output.txt", help="Output text file")
    args = parser.parse_args()

    try:
        arabic = extract_and_clean_arabic_text(args.pdf)
    except FileNotFoundError:
        print(f"File not found: {args.pdf}", file=sys.stderr)
        return 1

    with open(args.output, "w", encoding="utf-8") as handle:
        handle.write(arabic)
        if arabic and not arabic.endswith("\n"):
            handle.write("\n")

    print(f"Wrote Arabic text to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
