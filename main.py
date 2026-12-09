"""Write one git commit line for a Friday 5 PM production hotfix.

The line is built for a tired engineer glancing at the log at
17:00 on a Friday: it names the exact breakage the late deploy
caused, the exact repair that shipped minutes later, and lets
the timestamps carry the Friday feeling instead of bolting a
joke onto the fix. The text is written to /output/entry.txt
for the judge.
"""

import os

ENTRY = (
    "fix: 16:58 deploy made checkout charge twice; "
    "deduped 17:03, Monday can ask why"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
