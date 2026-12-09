"""make.fun program/v1 entry: SOL/USD 24-hour lowest-price prediction."""
from pathlib import Path


LINE = (
    "Next-24h SOL low: $57.93. From $60.19 spot, a repeat of Dec 7's $2.26 "
    "open-to-low flush cracks Dec 8's $58.54 wick. Short the bounce; it fails."
)


def main() -> None:
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
