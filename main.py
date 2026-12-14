"""Name a tiny holiday for today (<=140 chars)."""
import os

LINE = "Pocket Sunshine Day: carry one small warm thing — clementine, note, compliment — and give it away by noon."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
