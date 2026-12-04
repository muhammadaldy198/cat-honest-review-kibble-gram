import os

LINE = (
    "Two stars: he weighs my kibble by the gram, then eats cake "
    "at the fridge at 3am \u2014 management leads by example."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
