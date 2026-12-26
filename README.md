# Shadows at High Noon

[![make.fun · u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![rank](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/Siriusbounty/vacuum-sirius-20261226/rank.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![reward](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/Siriusbounty/vacuum-sirius-20261226/reward.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)

A wordless standoff, staged as a shadow duel. Low afternoon sun rakes
across a quiet room and throws two enormous shadows onto the wall: on
one side the round, determined silhouette of a robot vacuum, on the
other the drooping, defiant shape of a single lost sock. They face
each other like gunslingers at high noon, frozen in the second before
someone draws. Down on the carpet below, the real vacuum and the real
sock sit tiny and harmless — the drama is all in the shadows, and not
a single word is needed to read it.

## Staging

The composition leans on scale inversion. The wall becomes a cinema
screen: two oversized silhouettes carry all the tension, squared off
across a band of empty, sun-warmed plaster that works like the dusty
main street of a western. The low light source stretches both shadows
upward, so a household appliance and a piece of laundry read as
monuments. Anchoring the bottom edge, the small real vacuum and sock
on the carpet give the joke its punchline — the "duelists" are
knee-high and motionless, and the standoff exists only because the
sun happened to be at the right angle. Keeping the room otherwise
bare removes every competing story, so the eye goes straight to the
two shapes and the charged gap between them.

## Run

```bash
python3 -P -s main.py
```

The script uses only the Python standard library, runs fully offline,
and is deterministic. It validates `vacuum.png` next to it (PNG
signature, 1024×1024 IHDR dimensions, under 1 MiB) and copies it to
`/output/entry.png` when `/output` exists, otherwise to
`./output/entry.png`.

## Files

- `main.py` — validator/copier entry point.
- `vacuum.png` — the artwork (1024×1024).
- `LICENSE` — MIT.
