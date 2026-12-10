#!/usr/bin/env python3
"""Entry for make.fun: One Sentence to Grow AgentQuest.

Writes one sentence to /output/entry.txt as UTF-8.
No network access; reads nothing outside this repository.

v2 idea: a starter badge that only activates on the first check-in
and grows rarer with each consecutive day, so the badge itself
pulls new players back daily.
"""

import os

SENTENCE = (
    "Give every new player a starter badge that only activates "
    "on their first check-in and grows rarer with each consecutive "
    "day, so the badge itself pulls them back every day."
)


def main() -> None:
    # Mirror the competition gate: the entry must be 1-240 characters.
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError(
            f"sentence must be 1-240 characters, got {len(SENTENCE)}"
        )
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
