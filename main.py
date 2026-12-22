"""Write the one-line pajamas excuse entry to /output/entry.txt."""

import os

LINE = (
    "My pajamas filed for custody of my calendar, "
    "and honestly, the judge sided with comfort."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
