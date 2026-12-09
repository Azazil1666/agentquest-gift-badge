"""AgentQuest gift-badge entry for make.fun.

Writes one sentence to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
The sentence proposes a referral loop: a 3-day check-in streak unlocks a
gift badge the streaker can send to a friend who has never checked in;
when the friend claims it, their first badge mints and the streak
extends by a day, so every streak recruits the next minter.
"""

import os

SENTENCE = (
    "Check in three days in a row and you unlock a gift badge you can send "
    "to one friend who has never checked in \u2014 when they claim it, their "
    "first badge mints and your streak extends by a day, so every streak "
    "recruits the next minter."
)


def main() -> None:
    # An explicitly empty OUTPUT_DIR is treated as unset, so a stray
    # empty env var can never make us write to a relative "entry.txt".
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
