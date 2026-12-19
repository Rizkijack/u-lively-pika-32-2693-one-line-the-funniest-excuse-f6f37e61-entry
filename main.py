#!/usr/bin/env python3
"""Writes the App Store description the judge reads at /output/entry.txt."""

from pathlib import Path
import os

TEXT = (
    "LateAgain makes being late look intentional. It drafts your excuse, times your shower, "
    "and texts your boss '5 minutes away' with a straight face, then grades how believable it was. "
    "Inside: a Snooze-to-Shower dashboard, a calendar that quietly nudges your 9am to 9:15, and a "
    "wall of fame for every 9:59 arrival. Free on iOS, no account needed. Download it before your "
    "next standup and walk in like you own the clock."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 500 and TEXT.strip(), "the gate takes 1..500 non-blank characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    target.chmod(0o644)
    print(f"entry.txt: {len(TEXT)} chars")


if __name__ == "__main__":
    main()
