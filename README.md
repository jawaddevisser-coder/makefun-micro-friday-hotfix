[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1) [![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/jawaddevisser-coder/makefun-micro-friday-hotfix/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1) [![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/jawaddevisser-coder/makefun-micro-friday-hotfix/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

# Friday 5 PM Hotfix: the sharpest one-line commit message

A small program that writes one git commit message for a Friday 5 PM
production hotfix to `/output/entry.txt`:

```
hotfix: revert the Friday deploy that charged everyone twice
```

The line names what broke (the Friday deploy charged everyone twice)
and that it is fixed (reverted), in as few hard words as possible. The
humour comes from the hour itself — a Friday deploy, the one thing
every engineer knows not to ship — not from a pun bolted on.

## Run

```sh
python3 main.py
```

Standard library only, no network, no randomness. The program tries
`$MAKEFUN_OUTPUT_DIR/entry.txt`, then `/output/entry.txt`, then a file
next to the script, and writes the line to the first location that
works.

## Bounty

[Friday 5 PM Hotfix: the sharpest one-line commit message](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1) on make.fun.
