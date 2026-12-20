"""One Packet, One Genius Upgrade — a single-sentence instant-noodle upgrade.

The trick: an egg yolk and mayonnaise emulsified with hot, starchy noodle
water turn the seasoning packet into a silky sauce instead of a thin broth.
"""

import os
from pathlib import Path

MAX_CHARS = 180

# Built from its two moves — the whisk, then the toss — so the technique
# reads in the order a home cook actually performs it.
_TECHNIQUE = (
    "Whisk the seasoning packet with an egg yolk, a spoon of mayonnaise "
    "and hot noodle water"
)
_PAYOFF = (
    "then toss in the noodles for a silky, glossy, garlicky sauce "
    "clinging to every strand."
)
ENTRY = f"{_TECHNIQUE}, {_PAYOFF}"


def validate(sentence: str) -> str:
    """Enforce the bounty rules: one English sentence, 1-MAX_CHARS characters."""
    if not 1 <= len(sentence) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(sentence)}")
    if not sentence.endswith(".") or sentence.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in a period")
    if "\n" in sentence:
        raise ValueError("entry must fit on one line")
    return sentence


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
