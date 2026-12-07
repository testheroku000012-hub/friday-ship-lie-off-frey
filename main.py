#!/usr/bin/env python3
"""The Friday Ship Lie-Off — Frey (@il1-bam) entry.

Writes one line (<=140 characters) to /output/entry.txt: the most
convincing lie a developer tells themselves right before shipping
on a Friday. Stdlib only, deterministic, no network.
"""

import os

ENTRY = (
    "The flag's off by default, so this deploy literally cannot "
    "break anything \u2014 I'm not even really shipping today."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "entry must be a single line"
    # The angle: the "technically not shipping" self-deception. The flag
    # is off, so the deploy feels risk-free — the lie is that flipping
    # the switch later is a different, safer day. It is not.
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
