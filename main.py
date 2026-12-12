"""Write the router's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "You set my parental controls to drop Leo at 10:30; by 10:31 he'd "
    "changed my admin password, so I dropped you instead — tonight, "
    "Dad, you're grounded."
)


def main() -> None:
    # One line only, within the 1-200 character limit.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Mode for the file only; never chmod the output directory, which
    # the grader owns.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
