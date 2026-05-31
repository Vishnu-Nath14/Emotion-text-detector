"""Command-line interface for text emotion detection."""

from __future__ import annotations

import argparse
import sys

from emotion_detector.detector import EmotionDetector


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Detect emotions and tone in text using AI.",
    )
    parser.add_argument("content", nargs="?", help="Text or paragraph to analyze")
    parser.add_argument("-f", "--file", help="Read text from a file")

    args = parser.parse_args()
    content = args.content
    if args.file:
        content = open(args.file, encoding="utf-8").read()

    if not content or not content.strip():
        parser.error("Provide text as an argument or via --file")

    try:
        result = EmotionDetector().analyze(content)
        print(result.summary())
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
