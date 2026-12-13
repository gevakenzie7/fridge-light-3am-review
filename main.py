from pathlib import Path

ENTRY = (
    "Sari, 3:04 a.m.: your brother's last rendang pizza slice, "
    "'just checking it's safe' — at breakfast you'll blame Dad. "
    "I was on. I saw your face."
)


def main() -> None:
    assert "3:04" in ENTRY, "fridge light must name the hour it witnessed"
    assert 1 <= len(ENTRY) <= 160, "entry must fit the 160-character limit"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
