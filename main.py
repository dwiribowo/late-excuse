"""Late excuse one-liner — make.fun bounty entry.

Writes the excuse to /output/entry.txt and prints it.
"""

import os

LINE = "Sorry I'm late — my cat sat on my shoes, judged my outfit, and refused to move until I apologized for yesterday's late dinner."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
