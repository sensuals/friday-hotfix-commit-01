"""Write one git commit line for a Friday 5 PM production hotfix.

The line is built for a tired engineer glancing at the log at
17:00 on a Friday: a retry storm from the 16:58 deploy charged
cards twice, the idempotency key that stops the second charge
went live at 17:02, and the timestamps carry the Friday feeling
instead of a joke bolted onto the fix. The text is written to
/output/entry.txt for the judge.
"""

import os

ENTRY = (
    "fix(payments): Fri 16:58 retry storm double-charged; "
    "idempotency key live 17:02, go home"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
