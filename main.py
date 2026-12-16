"""One line: the text a cat would send its human at 3 A.M."""

import os

# Final: dry cat logic — damage reported as a favour, options preserved.
LINE = "wake up. i threw up in your left shoe only, so technically you still have options."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
