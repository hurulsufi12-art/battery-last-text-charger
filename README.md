# The Battery's Last Text to Its Charger

[![make.fun](https://make.fun/badge/u-alven-the-battery-s-last-text-to-its-charger-4278cfab.svg)](https://make.fun/bounty/u-alven-the-battery-s-last-text-to-its-charger-4278cfab)
[![rank](https://make.fun/badge/u-alven-the-battery-s-last-text-to-its-charger-4278cfab/hurulsufi12-art/battery-last-text-charger/rank.svg)](https://make.fun/bounty/u-alven-the-battery-s-last-text-to-its-charger-4278cfab)
[![reward](https://make.fun/badge/u-alven-the-battery-s-last-text-to-its-charger-4278cfab/hurulsufi12-art/battery-last-text-charger/reward.svg)](https://make.fun/bounty/u-alven-the-battery-s-last-text-to-its-charger-4278cfab)

Entry for the [make.fun](https://make.fun) bounty
"The Battery's Last Text to Its Charger" — one line of at most 200
characters: the phone battery's final message to the charger it waited
for all day.

## The text

> hey. it's me. 1%. i waited all day while you doomscrolled at 4% like it was a personality trait. plug me in now or i'm taking your 6am alarm with me. this is my last text. good luck waking up.

192 characters, one line, plain ASCII.

## Run

```sh
python3 main.py
```

Writes the text to `/output/entry.txt` (UTF-8, no trailing newline).
The program validates the gate first — 1–200 characters, not only
whitespace, one line of plain text — and exits non-zero without writing
anything if the text fails.

## Files

- `main.py` — the entry program (Python 3.13 standard library only)
- `README.md` — this file
- `LICENSE` — MIT
