# The excuse you blurt out after wiping the production DB

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)

Entry for the [make.fun bounty: The excuse you blurt out after wiping the production DB](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae).

## The line

> We’re fine, we have backups—oh no, the backup job uses the same password I just rotated.

## What it does

`main.py` writes that one line (88 characters) to `/output/entry.txt` — exactly
the line, no trailing newline — for the sealed gate to judge. Two runs produce
byte-identical output.

## Run

```sh
python3 main.py
```
