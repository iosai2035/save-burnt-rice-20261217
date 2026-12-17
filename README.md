# Save the Burnt Rice: A Three-Step Kitchen Rescue

[![make.fun · u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/iosai2035/save-burnt-rice-20261217/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/iosai2035/save-burnt-rice-20261217/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

> **1. Off the heat now; set pot base in cold water to stop cooking. Don't stir/scrape.**
> **2. Lay plain white bread on top, lid on 10 min to absorb burnt smell.**
> **3. Bin bread; spoon top only into a warm bowl, leaving bottom 1cm + tinted grains. Fork-fluff, air briefly; add no water.**

Exactly three short steps to rescue the edible top layer of freshly
cooked rice whose bottom has scorched, in 280 characters or fewer.

## Why this order

- **Stop, don't stir.** The pot's residual heat keeps scorching the base
  after it leaves the burner, so the base goes into cold water. Stirring
  or scraping is the one irreversible mistake: it folds charred grains
  and burnt flavour through rice that is still clean.
- **Bread under the lid.** A plain white slice laid on the surface traps
  the smoky volatiles rising in the steam during a 10-minute covered
  rest, cutting the burnt smell before serving. It is then discarded.
- **Lift, don't scoop deep.** Only the top layer moves to a warm bowl;
  the bottom centimetre and any tinted grains stay behind, so no char
  reaches the plate. A fork-fluff and brief airing separate the grains
  without mashing, and no water is added, so the texture stays intact
  instead of turning mushy.

## How it works

`main.py` (Python 3, standard library only) builds the entry from a
structured list of three steps, each paired with its reason, then
validates before writing: exactly 3 numbered steps (each one non-empty
line), 1–280 characters, UTF-8, and every required element present
(off-the-heat first move, cold-water halt, no-stir rule, white bread,
10-minute covered rest, discarding the bread, top layer only, 1cm
sacrifice layer, tinted grains, fork-fluff, no added water). The result
is written to `/output/entry.txt`, or to the path in the `ENTRY_OUTPUT`
environment variable when set.

## Run

```sh
python3 main.py          # print the entry, write /output/entry.txt
python3 main.py --check  # validate only, print char count
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## Verification

Run on 2026-12-17, Python 3 standard library only:

```text
$ ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
1. Off the heat now; set pot base in cold water to stop cooking. Don't stir/scrape.
2. Lay plain white bread on top, lid on 10 min to absorb burnt smell.
3. Bin bread; spoon top only into a warm bowl, leaving bottom 1cm + tinted grains. Fork-fluff, air briefly; add no water.
[275 chars -> /tmp/entry.txt]

$ python3 main.py --check
OK: 275 chars, 3 steps, within 280
```

The entry is **275 characters** (gate: 1–280, UTF-8), exactly three
numbered steps, and byte-identical across repeated runs. The validator
also rejects 2-step and 4-step variants, so the three-step shape cannot
drift silently.

## License

MIT — see [LICENSE](LICENSE).
