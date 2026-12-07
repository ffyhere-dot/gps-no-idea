"""Write the one-line entry for 'The GPS Has No Idea Where You Are'."""

import os

LINE = (
    "In 500 feet, you will reach a dead end. Please enjoy it: it's the "
    "first place today we've arrived at on purpose."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} characters"
    assert "\n" not in LINE, "entry must be a single line"
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            continue
        os.chmod(path, 0o644)
        return
    raise OSError("could not write entry.txt to /output or the working directory")


if __name__ == "__main__":
    main()
