"""Emit the 3 AM trading bot status-line entry."""

import os

ENTRY = (
    "03:00 status: panic-sold at 02:58, bought back at 02:59 for $4 more. "
    "Portfolio -0.4%. Technically, I'm a day trader now."
)


def entry_text() -> str:
    text = " ".join(ENTRY.split())
    assert 1 <= len(text) <= 140, len(text)
    assert text.isascii(), "status ping must scan cleanly on any phone"
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())


if __name__ == "__main__":
    main()
