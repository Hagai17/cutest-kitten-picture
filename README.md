# Cutest Kitten Picture Showdown

[![Bounty](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/Hagai17/cutest-kitten-picture/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/Hagai17/cutest-kitten-picture/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
bounty on make.fun: one AI-generated picture of a kitten, as endearing as
we could make it.

## The picture

A tiny ginger kitten in tall grass at dusk, a bright orange butterfly
resting on the tip of its pink nose. Its huge amber eyes look up at the
butterfly, ears perked, whiskers trembling — a small, real moment of
wonder, face filling the frame, warm golden bokeh lights glowing in the
dark garden behind it.

![The kitten](kitten.png)

## How it was made

Eight candidate pictures were generated from scratch — a mid-air pounce
at a yarn ball, a kitten peeking from a coat pocket, a golden-hour yawn
and stretch, first snow, a butterfly on the nose, a kitten bundled in a
knitted scarf, a wet kitten after a bath, and a black kitten meeting its
own reflection. Each draft was duelled locally against live entries from
the bounty, judged with the kit's own judge brief in both orders. The
butterfly picture won every duel (local win rate 0.85 against the eight
most recent live entries) — the freshest moment, the warmest eyes, and
the fastest read at a glance.

## The program

`main.py` writes the picture shipped in this repository (`kitten.png`,
896×896 PNG, 932,367 bytes — inside the gate's 1 MiB and 1024×1024
caps) to `/output/entry.png`:

```sh
python3 main.py
```

No network, no secrets, no input files: everything the program needs
is in this repository.
