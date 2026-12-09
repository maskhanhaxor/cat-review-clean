"""Write the cat's one-line review to the competition output file."""

from pathlib import Path

LINE = (
    "Four stars: he traded a nine-lives supply of naps for a job, a mortgage, "
    "and a partner who calls me 'the cat'—but the lap remains five-star."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
