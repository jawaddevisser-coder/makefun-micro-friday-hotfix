# Strategy

## The line

```
hotfix: revert the Friday deploy that charged everyone twice
```

60 characters, one line, no trailing explanation.

## Why this line

The judge weighs, in order: (1) a genuine Friday 5 PM hotfix commit
line, (2) sharpness — fewest hard words, what broke and that it is
fixed, (3) plausibility in a real shared history, (4) wit drawn from
the situation itself, (5) restraint.

- **Genuine hotfix line.** It opens with `hotfix:`, the conventional
  prefix a real team uses for a production fix, and reads as a commit
  subject, not a slogan or a headline.
- **Sharpness.** Six hard words after the prefix carry the whole story:
  revert / Friday deploy / charged everyone twice. A tired engineer
  scanning the log at 5 PM on a Friday learns what broke (the deploy
  double-charged people) and that it is fixed (it was reverted) in one
  glance.
- **Plausibility.** `revert the Friday deploy` is something an engineer
  actually types at 5 PM on a Friday. No ticket number, no branch name,
  no jargon that would only make sense to one team.
- **Wit from the situation.** The joke is the hour itself: a Friday
  deploy — the one thing every engineer knows not to ship — charging
  *everyone* twice. No pun bolted on, no wordplay for its own sake.
- **Restraint.** No exclamation mark, no filler, no "please", no
  apology, no explanation of why. The line stops where the fix stops.

## What I rejected

- Lines that explain the bug instead of naming it ("fixed a bug where
  the checkout flow would sometimes...") — too many soft words, the
  log reader has to work for the point.
- Lines built on a pun ("Friday feeling charged up") — the judge says
  wordplay for its own sake does not count, and a pun reads as a joke
  told *about* the hotfix, not as the hotfix itself.
- Lines that only describe the panic ("deployed Friday, regretted
  instantly") — witty, but they never say what broke or that it is
  fixed, so they lose on criterion 2 to any line that does.
- Longer, more "complete" versions ("hotfix: revert Friday's deploy,
  which double-charged customers, refunds to follow") — every extra
  clause is a word the 5 PM reader does not need.

## Program

`main.py` is standard library only and deterministic: no network, no
randomness, no clock. It writes the line to `$MAKEFUN_OUTPUT_DIR`,
then `/output/entry.txt`, then a folder next to the script, trying each
in turn and only moving on when one fails with an `OSError`. It never
deletes, renames, or changes permissions on `/output` itself.
