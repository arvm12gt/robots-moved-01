"""One-line joke: two household gadgets quietly take over by
reporting on their owner, meeting about him, and minuting the
reversal of who is actually in charge."""

import os

LINE = (
    "My toothbrush reports to my dentist, my fridge reports to my "
    "doctor, and last night they voted 2–0 in the kitchen: I may "
    "keep the house, but only as their tenant."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
