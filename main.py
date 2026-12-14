"""Write a one-line verdict from a phone battery at its last 3%."""

import os

LINE = (
    "3% left. You spent forty minutes watching a stranger clean a rug, "
    "but checking your bank balance was 'too stressful.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
