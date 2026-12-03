"""Write the GPS one-liner entry to /output/entry.txt."""

import os

# The device speaks for itself, then abandons the driver.
LINE = "At the next intersection, I'm getting out. I know the way from here."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
