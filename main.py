#!/usr/bin/env python3
"""Save the burnt rice: three practical steps, 280 characters or fewer.

The rescue works by separation, not masking: stop the scorch spreading,
let bread pull the smoky smell out of the steam, then lift only the clean
top layer away from the charred base. No stirring at any point, because
stirring folds burnt grains and their flavour through the whole pot.
"""

import os
import sys

# Each step is (action, why) so the reasoning stays next to the wording;
# only the action text is shipped in the entry.
STEPS = [
    ("Off the heat now; set pot base in cold water to stop cooking. "
     "Don't stir/scrape.",
     "Residual heat keeps scorching; stirring spreads char and smell."),
    ("Lay plain white bread on top, lid on 10 min to absorb burnt smell.",
     "Bread traps smoky volatiles rising in the steam."),
    ("Bin bread; spoon top only into a warm bowl, leaving bottom 1cm + "
     "tinted grains. Fork-fluff, air briefly; add no water.",
     "Leaving the base behind keeps char out; no water keeps texture."),
]

MAX_CHARS = 280

REQUIRED = [
    "Off the heat",  # immediate first move, before anything else
    "cold water",    # halt the cooking at the base
    "Don't stir",    # the no-stir / no-scrape rule
    "white bread",   # plain slice as the smell absorber
    "lid on 10 min",  # timed covered rest so the bread can work
    "Bin bread",     # the absorber is discarded, never served
    "top only",      # rescue the clean layer, nothing deeper
    "1cm",           # how much scorched base to abandon
    "tinted",        # discard discoloured grains too
    "Fork-fluff",    # separate grains without mashing
    "add no water",  # protect the texture from turning mushy
]


def build_entry(steps=STEPS):
    """Render the numbered three-step entry text."""
    return "\n".join(
        f"{number}. {action}"
        for number, (action, _why) in enumerate(steps, start=1)
    )


def validate(entry, steps=STEPS):
    """Raise ValueError unless the entry meets every gate and content rule."""
    if len(steps) != 3:
        raise ValueError(f"expected exactly 3 steps, got {len(steps)}")
    for action, _why in steps:
        if not action.strip() or "\n" in action:
            raise ValueError(f"each step must be one non-empty line: {action!r}")
    lines = entry.splitlines()
    if len(lines) != 3:
        raise ValueError(f"expected exactly 3 lines, got {len(lines)}")
    for number, line in enumerate(lines, start=1):
        if not line.startswith(f"{number}. "):
            raise ValueError(f"line {number} is not numbered: {line!r}")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    entry.encode("utf-8")  # gate requires UTF-8; fail loudly if not
    for needle in REQUIRED:
        if needle not in entry:
            raise ValueError(f"missing required element: {needle!r}")
    return entry


def output_path():
    """ENTRY_OUTPUT overrides the platform default of /output/entry.txt."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    entry = validate(build_entry())
    if "--check" in argv:
        print(f"OK: {len(entry)} chars, 3 steps, within {MAX_CHARS}")
        print(entry)
        return 0
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)
    print(f"[{len(entry)} chars -> {path}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
