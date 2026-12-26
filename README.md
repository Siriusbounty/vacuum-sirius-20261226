# Shadows at High Noon

[![make.fun · u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![rank](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/Siriusbounty/vacuum-sirius-20261226/rank.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![reward](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/Siriusbounty/vacuum-sirius-20261226/reward.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)

A wordless western standoff between a round robot vacuum and one stubborn
sock — told entirely through their shadows.

On the living-room wall, the two duelists loom as giant silhouettes: the
vacuum in a cowboy hat with its side brush raised like a gunslinger's hand,
the striped sock standing upright in its own cowboy hat, a puff of dust
hanging between them. Down on the shaggy rug, the real duelists are tiny —
a small white robot vacuum and one small striped sock, each in a miniature
cowboy hat, facing off. The joke is the scale: epic shadows, pocket-sized
gunslingers. No text, letters, numbers, or captions anywhere in the image.

## Run

```sh
python3 -P -s main.py
```

Writes the bundled 1024×1024 artwork (`vacuum.png`, under 1 MiB) to
`/output/entry.png` when `/output` exists, otherwise to
`./output/entry.png`. Standard library only, offline, deterministic —
identical bytes on every run. Before copying, the script validates the PNG
signature and that the IHDR header declares exactly 1024×1024, and refuses
to write anything if the artwork is oversized or malformed.
