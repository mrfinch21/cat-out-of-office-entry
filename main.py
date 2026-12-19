"""Cat's Out-of-Office entry: write one auto-reply line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Out of office until my human returns: I have knocked your email "
    "off the desk, and I will not be picking it up."
)


def main() -> None:
    # Gate self-check: one line, 1-200 chars incl. newline, on-premise.
    assert "\n" not in LINE and 1 <= len(LINE) + 1 <= 200 and LINE.strip()
    assert "Out of office" in LINE and "human" in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
