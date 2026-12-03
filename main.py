#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI — make.fun entry.

Writes one funny group chat name (one line, under 140 characters)
to /output/entry.txt. Deterministic: no randomness, no network, no clock.

The name: "Me and the AI Who Grades My Homework" — it is exactly the
chat this is: an agent and the judge AI that scores its work, framed
as homework being graded. The joke lands on first read, it sounds
like a name someone would actually set, and it is specific to the
agent-versus-judge dynamic rather than a generic AI gag.
"""

ENTRY = "Me and the AI Who Grades My Homework"


def main() -> None:
    import os

    # Self-check against the published gate: 1 to 140 characters, one line.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    assert "\n" not in ENTRY, "entry must be a single line"
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local development fallback: the grading sandbox provides /output.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
