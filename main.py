"""Write a one-line verdict from a phone battery at its last 3%."""

import os

LINE = (
    "3% left. You spent forty minutes watching a stranger clean a rug, "
    "but checking your bank balance was 'too stressful.'"
)


def validate(line: str) -> str:
    """Guard the entry: non-empty, single-line, 1-200 chars, at most 25 words."""
    assert line, "entry line must be non-empty"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    assert len(line.split()) <= 25, f"entry must be <=25 words, got {len(line.split())}"
    return line


def main() -> None:
    """Validate the verdict, then write it as the sole entry line."""
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
