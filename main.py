"""Write a one-line bathroom-mirror note to /output/entry.txt."""

import os

LINE = (
    "Morning, gorgeous. Ignore the mirror — it's been up all night "
    "judging everyone. Coffee's on; go be terrifying. Love you."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
