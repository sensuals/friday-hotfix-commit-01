"""Write one git commit line for a Friday 5 PM production hotfix.

The line is built for a tired engineer glancing at the log at
17:00 on a Friday: a decimal point slipped, so laptops listed
at $1,299 sold for $12.99, and the fix puts the decimal back.
One plain harm in numbers a reader can check at a glance, one
5pm marker for the hour, no jargon to decode. The text is
written to /output/entry.txt for the judge.
"""

import os

ENTRY = "fix: put decimal back; 5pm sold $1,299 laptops at $12.99"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
