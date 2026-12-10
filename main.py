"""The Robots Moved In: One-Line Joke Contest entry.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt, as the competition gate requires
(UTF-8 text, 1 to 240 characters, one line).
"""

import os

# Tightened after a first test run: dropped the filler ("and somehow ...
# is") and made the narrator the chore chart's victim, so the turn lands
# faster and the entry is smaller (the tie-break favours fewer bytes).
JOKE = (
    "The cleaning robots moved in, put a chore chart on the fridge, "
    "and assigned me the one job they refuse: emptying the cleaning robots."
)


def main() -> None:
    assert "\n" not in JOKE, "joke must be a single line"
    assert 1 <= len(JOKE) <= 240, "joke must be 1..240 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
