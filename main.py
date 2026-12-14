"""A tiny invented holiday for today, name plus how to celebrate it."""

import os

LINE = (
    "Pocket Sunshine Day: carry one small warm thing — a clementine, a kind "
    "text, a song — and hand that warmth to somebody before noon."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
