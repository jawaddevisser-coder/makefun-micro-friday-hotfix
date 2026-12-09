# CHECK.md — local test results

Date: 2026-12-09 (UTC). Tested on this VM with Python 3 (stdlib only).

## Output

```
hotfix: revert the Friday deploy that charged everyone twice
```

- 1 line, 60 characters, 61 bytes including the trailing newline.
- Inside the gate: UTF-8 text, 1–100 characters, not only whitespace.

## Determinism (run as `nobody`, read-only copy, cwd=/)

- Copied `main.py` to `/tmp/friday-test/ro/` (file mode 444, dir mode 555).
- Ran twice as user `nobody` from cwd `/` with
  `MAKEFUN_OUTPUT_DIR=/tmp/friday-test/out`:
  - run 1: exit 0, sha256
    `6838f4a3dc45f34d1912e417eeba83ef0f7318b637721488f4d012d5b6304d37`
  - run 2: exit 0, sha256
    `6838f4a3dc45f34d1912e417eeba83ef0f7318b637721488f4d012d5b6304d37`
- Both runs exit 0 and are byte-identical.

## No-network run

- Ran inside a fresh network namespace (`unshare -rn`, loopback down,
  no external interface) with the same output directory: exit 0,
  sha256 `6838f4a3dc45f34d1912e417eeba83ef0f7318b637721488f4d012d5b6304d37`
  — identical to the normal runs. The program imports only `os` and
  makes no network call by construction.

## Kit check

- `node cli/makefun.mjs check --repo <entry-dir> --worktree` from the
  kit folder: see the check output in the submission report (0 failed).
