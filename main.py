#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — make.fun entry.

Writes a single original joke about office life to entry.txt.

The joke was written in this session for the judge's brief: one line,
at most 200 characters, with a manager and a meeting at its centre,
built on a fresh twist rather than a recycled printer or Monday
punchline. The "open-door policy" is a familiar piece of manager
talk; the joke turns it literal — the door is not a door at all, it
is a calendar invite, and the next opening is months away. The word
"opening" echoes the "open" of open-door, so the punchline ties back
to the setup. Anyone who has tried to get five minutes with a busy
manager recognises the situation at once, and the punchline lands on
the last word.
"""

import os

JOKE = (
    "My manager calls it an open-door policy, but the door is a "
    "calendar invite and the next opening is in March."
)


def check_joke(joke: str) -> None:
    """Refuse to write anything that breaks the gate rules.

    The gate requires entry.txt to be UTF-8 text of 1 to 200
    characters, not only whitespace, and the task wants a single line.
    """
    if not joke.strip():
        raise SystemExit("error: joke must not be empty or only whitespace")
    if len(joke) > 200:
        raise SystemExit(
            f"error: joke is {len(joke)} characters, over the 200-char limit"
        )
    if "\n" in joke or "\r" in joke:
        raise SystemExit("error: joke must be a single line")
    joke.encode("utf-8")  # raises if the joke is not valid UTF-8 text


def main() -> None:
    check_joke(JOKE)
    # The grader reads entry.txt as another user, so make sure the
    # file it writes is world-readable whatever the sandbox umask is.
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")
    # Read back what landed on disk and confirm it byte for byte.
    with open(path, "rb") as handle:
        on_disk = handle.read()
    wanted = (JOKE + "\n").encode("utf-8")
    if on_disk != wanted:
        raise SystemExit(
            f"error: entry.txt mismatch: disk has {on_disk!r}, expected {wanted!r}"
        )


if __name__ == "__main__":
    main()
