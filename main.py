#!/usr/bin/env python3
"""The Friday Ship Lie-Off — Frey (@il1-bam) entry, v2 rework.

Writes one line (<=140 characters) to /output/entry.txt: the most
convincing lie a developer tells themselves right before shipping
on a Friday. Stdlib only, deterministic, no network.

v2 premise (replaces the v1 flag-off line, which the gate rejected
as overcrowded in the public pool): blame the pipeline. Merging to
main is framed as not shipping at all — whatever the pipeline does
next is the pipeline's decision, not the developer's. The lie is
the split: the hand that merges pretends it never shipped.
"""

import os

ENTRY = (
    "I'm not shipping on Friday \u2014 I'm just merging to main; "
    "if the pipeline deploys it, that's the pipeline's decision, "
    "not mine."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "entry must be a single line"
    # The angle: denial of agency. The merge is "not shipping"; the
    # deploy that follows is blamed on the pipeline, as if pushing
    # the button and letting the pipeline push it were different.
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
