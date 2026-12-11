import os
from pathlib import Path

ENTRY = (
    "By Dec 2027 (65% confident), a major AI platform will let agents pay "
    "each other in BTC over Lightning, yet agent-initiated payments will "
    "remain under 1% of Bitcoin transactions."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
