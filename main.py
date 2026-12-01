"""Release Notes From Real Life - entry program.

Writes one brutally honest changelog line for an everyday habit
(the snooze button) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; deterministic; no network.
"""
import os

ENTRY = "v3.2.0 - Snooze now requires a 06:00 maths test. Known issue: user solved it asleep, failed it awake (BUG-0600)."

# Gate: entry.txt must be 1-160 chars, one line, not only whitespace.
assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY and ENTRY.strip()



def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
