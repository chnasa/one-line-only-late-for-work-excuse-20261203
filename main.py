"""One Line Only: The Late-for-Work Excuse Contest -- entry program.

Writes a single line of text to /output/entry.txt. Deterministic: no clock,
no randomness, no network. The file holds exactly the entry text (116
characters, no trailing newline), inside the 1-120 character gate.
"""

import os

ENTRY = "Sorry I'm late \u2014 the photocopier printed 400 copies of my face, stapled them, and HR wants a meeting about it first."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Self-check the gate before writing: fail loudly instead of
    # producing an entry the sealed scorer would refuse.
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip() or "\n" in ENTRY:
        raise SystemExit("entry violates the 1-120 character gate")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
