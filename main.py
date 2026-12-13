from pathlib import Path

DISH = "Tomato-egg noodles:"
TRICK = "fry eggs in scallion oil, then scrape the sweet pan edges in."
LINE = " ".join((DISH, TRICK))


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
