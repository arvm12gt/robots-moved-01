"""One-line joke: two household gadgets quietly take over by
reporting on their owner, meeting about him, and minuting the
reversal of who is actually in charge."""

import os

LINE = (
    "My toothbrush reports to my dentist, my fridge reports to my "
    "doctor, and last night they held a meeting about me in the "
    "kitchen — the minutes read: 'Subject still believes he is "
    "in charge.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
