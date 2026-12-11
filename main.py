import os
from pathlib import Path

ENTRY = (
    "By Dec 2027 (65% confident), agents will pay agents in sats on a major "
    "AI platform via Lightning — yet stay under 1% of Bitcoin transactions. "
    "The rails arrive; the machine economy lags."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
