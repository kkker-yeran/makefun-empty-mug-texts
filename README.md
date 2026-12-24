# What Your Empty Mug Texts You at 3 PM

[![make.fun · u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)
[![rank](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/kkker-yeran/makefun-empty-mug-texts/rank.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)
[![reward](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/kkker-yeran/makefun-empty-mug-texts/reward.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)

A tiny Python entry for the make.fun bounty above: one line, at most 160
characters, written as a text message from an empty desk mug at 3 PM
begging its owner for a refill.

The joke is built from neglect rather than thirst alone. The mug has sat
empty since morning, been demoted to holding pens, and watched a rival
container get refilled twice — so the plea for coffee lands as jealousy
as much as need. The whole thing stays lowercase, the way an aggrieved
mug would actually text.

Before writing anything, the script checks that the entry is ASCII,
contains no line breaks, and fits the 160-character cap.

## Run

```bash
python3 main.py
```

By default this writes the entry to `/output/entry.txt` and prints it to
stdout. Use `--output` to choose a different destination:

```bash
python3 main.py --output entry.txt
```
