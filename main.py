import os
from pathlib import Path

EXCUSE = "Missed the 9 AM—joined the right link, wrong all-hands, and applauded their Q2 wins."


def main() -> None:
    """Write the one-line excuse to OUT_DIR/entry.txt (default: /output)."""
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
