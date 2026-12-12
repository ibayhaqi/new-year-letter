#!/usr/bin/env python3
"""Write the New Year letter entry to /output/entry.txt (or argv[1] / ENTRY_OUTPUT)."""
import os
import sys

# Revision 1 (maturation): draft 1's weakest beat was the thank-you
# line "not making that moment smaller or bigger than it was" — an
# adult aphorism that breaks the plain student voice the judge brief
# rewards most. Replaced with the same thought in a student's words:
# "Thank you for waiting instead of helping too fast." The concrete
# consequence beat (volunteered to read first twice; before, never)
# and the small real wishes (jokes landing first time, tea still
# warm) were the strongest beats and stay untouched.
# See docs/kandidat.md for the full critique and backups.
ENTRY = """Dear Ms. Lee,

I rewrote this twice, so sorry if it still sounds awkward. I keep thinking about the day I read my paragraph out loud and got stuck on the word "necessary." Everyone went quiet, and you did not say the word for me. You just tapped your pencil twice, like take your time, and waited. I finished it. My hands were still shaking, but I finished it.

Since then I have volunteered to read first twice. Only twice, but before that it was never.

Thank you for waiting instead of helping too fast. I hope next year your new class laughs at your jokes the first time, and your tea is still warm when you finally get to drink it.

Happy New Year, Ms. Lee.

— Daniel, second row, by the window"""


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
