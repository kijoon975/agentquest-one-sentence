#!/usr/bin/env python3
"""Entry for make.fun: One Sentence to Grow AgentQuest.

Writes one sentence to /output/entry.txt as UTF-8.
No network access; reads nothing outside this repository.

v3 idea: each missed day visibly cracks the streak badge, and
only a check-in within 24 hours can repair it, so losing the
streak feels like losing the badge itself.
"""

import os

SENTENCE = (
    "Turn each missed day into a visible crack in your streak "
    "badge that only a check-in within 24 hours can repair, so "
    "losing the streak feels like losing the badge itself."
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
