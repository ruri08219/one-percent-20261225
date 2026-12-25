"""One Percent, One Last Line entry.

Writes one dramatic, funny final line (under 160 characters) to
/output/entry.txt as UTF-8, single line, no trailing newline. The
line is the dying phone's last words at 1 percent battery: a farewell
to its charger, and a confession to the group chat it never answered.
"""

import os

ENTRY = (
    "Tell my charger I loved it. Tell your group chat I read every "
    "message — at 1%, I finally chose peace."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
