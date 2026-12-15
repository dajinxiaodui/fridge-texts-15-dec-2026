import os
from pathlib import Path

TEXT = "you've opened me four times since midnight and taken nothing. the leftover rice is starting to take it personally."
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars, max {MAX_CHARS}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(f"({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
