"""Write the one-line upgraded-egg breakfast entry."""
import os

LINE = (
    "Fry the egg straight in a spoonful of pesto so the whites set "
    "in basil-garlic oil and the edges crisp, then slide it, jammy "
    "yolk and all, onto toast."
)


def validate(line: str) -> str:
    """Gate guard: one line, under 180 chars, no URL/hashtag."""
    assert "\n" not in line, "entry must be one line"
    assert "\t" not in line, "entry must not contain tabs"
    assert 1 <= len(line) < 180, "entry must be under 180 characters"
    assert "http" not in line.lower(), "no URLs"
    assert "#" not in line, "no hashtags"
    assert "  " not in line, "single spaces only"
    assert line == line.strip(), "no leading/trailing whitespace"
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(LINE))


if __name__ == "__main__":
    main()
