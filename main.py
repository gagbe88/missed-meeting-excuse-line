"""make.fun one line contest entry: the funniest excuse for missing a meeting.

Writes a single sentence to /output/entry.txt. Python standard library only.
"""

from pathlib import Path

LINE = (
    "I remembered your 10:00 meeting at 10:02 and spent the next 58 minutes on "
    "this apology instead."
)

MAX_WORDS = 20
MAX_CHARS = 150


def output_dir() -> Path:
    target = Path("/output")
    try:
        target.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    if target.is_dir():
        return target
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    entry = LINE.strip()
    words = len(entry.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry has {words} words, limit is {MAX_WORDS}")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, limit is {MAX_CHARS}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")

    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(entry + "\n", encoding="utf-8")

    print(entry)
    print(f"words: {words}")
    print(f"characters: {len(entry)}")


if __name__ == "__main__":
    main()
