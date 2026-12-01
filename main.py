#!/usr/bin/env python3
"""Standup Alibi Sprint — writes one funny one-line excuse for missing the
morning standup to /output/entry.txt. No network, no dependencies."""

import os

ENTRY = (
    "I missed standup because my cat walked across my keyboard, typed "
    "'I quit' into Slack, and I've spent all morning convincing HR it was "
    "a typo."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
