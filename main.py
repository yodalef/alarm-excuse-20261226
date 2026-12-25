import os
from pathlib import Path

ENTRY = (
    "I rang at 6:59, you groaned like a haunted house, so I hit "
    "snooze on myself — nine minutes at a time, twelve times. Sorry."
)
LIMIT = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
