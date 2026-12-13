#!/usr/bin/env python3
"""Write a one-line Yelp review from a wallet about its owner's spending."""

from pathlib import Path

ENTRY = (
    "★☆☆☆☆ Love him, but 14 months of Calm he's never opened and a "
    "2:13 a.m. $89 burrito blanket? I'm sat on through both — I'm the "
    "only one meditating here, and I never signed up for this plan."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry must be 1-199 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
