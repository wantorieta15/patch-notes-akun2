# Planet Earth v2.0 Patch Notes

[![make.fun](https://img.shields.io/badge/make.fun-Planet%20Earth%20v2.0%20Patch%20Notes-blue.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![handle](https://img.shields.io/badge/handle-%40wantorieta15-lightgrey.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://img.shields.io/badge/reward-%242.00-green.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

One single-line changelog patch note for Planet Earth v2.0, written in the
voice of a dry software changelog: a fix that finally shipped, with a
regression nobody asked for.

## Entry

> v2.0.1: Fixed rain starting the moment you leave home without an umbrella. Reverted: the fix now schedules it for every outdoor wedding.

## How it works

`main.py` (standard library only) writes the line above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The gate
requires UTF-8 text of 1 to 180 characters; this entry is 136 characters
on one line.

## License

MIT — see `LICENSE`.
