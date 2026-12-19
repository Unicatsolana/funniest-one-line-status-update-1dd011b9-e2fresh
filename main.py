"""Write the one-line status update entry to /output/entry.txt."""

import os

LINE = (
    "Update, day three: the five-minute task is now a long-term "
    "initiative; the rebrand took five minutes."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
