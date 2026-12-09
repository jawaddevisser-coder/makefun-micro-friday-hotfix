"""Friday 5 PM hotfix: the sharpest one-line commit message.

Writes exactly one commit subject line to /output/entry.txt.

Standard library only. No network, no randomness, no clock reads, so
every run produces byte-identical output.
"""

import os

LINE = "hotfix: revert the Friday deploy that charged everyone twice"


def _validate(line):
    """Keep the output inside the gate: one line, 1 to 100 characters."""
    if not line or len(line) > 100 or "\n" in line or "\r" in line:
        raise ValueError("commit line must be a single line of 1-100 chars")


def _write(path):
    _validate(LINE)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


def main():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )
    seen = set()
    unique = []
    for path in candidates:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    last_error = None
    for path in unique:
        try:
            _write(path)
            return
        except OSError as exc:
            last_error = exc
    raise RuntimeError("could not write entry.txt to any location") from last_error


if __name__ == "__main__":
    main()
