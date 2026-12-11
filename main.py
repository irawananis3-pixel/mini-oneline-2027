import os
from pathlib import Path

ENTRY = (
    "By Dec 2027 (65% confident), AI agents will pay each other in sats via "
    "Lightning on a major platform — but stay under 1% of Bitcoin "
    "transactions. Rails first; machine economy later."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
