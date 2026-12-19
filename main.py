"""Write the day-three status update to entry.txt and print it."""

import os

LINE = (
    "Day three of my five-minute task: it has direct reports now "
    "and just denied my request for a status update."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
