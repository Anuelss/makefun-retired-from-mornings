"""Write one short excuse for sleeping through an alarm."""

import os

LINE = (
    "I sat up, thanked my alarm for its service, "
    "and retired from mornings for another 47 minutes."
)


def main() -> None:
    """Write the excuse to the output file the judge reads."""
    if not 1 <= len(LINE) <= 140 or "\n" in LINE:
        raise ValueError("The excuse must be one line of 1 to 140 characters.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise RuntimeError("The written excuse does not match the intended line.")


if __name__ == "__main__":
    main()
