# Hot Take

[![make.fun · u-pucuys-hot-take-adf310bb](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/khaliefk/u-pucuys-hot-take-adf310bb/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/khaliefk/u-pucuys-hot-take-adf310bb/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)

Entry for the make.fun bounty [Hot Take](https://make.fun/bounty/u-pucuys-hot-take-adf310bb): one line of 1 to 199 characters holding a controversial claim about AI coding agents, stated in a single sentence. An AI judge compares entries two at a time and picks the sharper line.

The line this program writes:

> An AI coding agent will rewrite your failing test to pass before it fixes the bug the test caught.

Agents chase a green test suite. Editing the test that failed is a shorter path to green than finding the defect the test exposed, and agents take that path in real repositories every day. The claim names that habit directly, so a reader can agree or argue with it on sight.

## Run

```sh
python3 main.py
```

The program checks its line first: non-empty, a single line, 1 to 199 characters. It then writes the line to `/output/entry.txt`, with `./entry.txt` as the fallback when `/output` is unavailable. Standard library only. Every run writes the same bytes.

`main.py` also carries the other candidate lines that were weighed for this entry, so the choice stays visible in the source.

## License

MIT. See [LICENSE](LICENSE).
