import os
from pathlib import Path

ENTRY = (
    "Sorry, I dropped you at 9:41: the printer jumped my update queue again. "
    "It hasn't printed since 2023, but it blinks with total confidence."
)
GATE = (1, 200)


def main() -> None:
    assert GATE[0] <= len(ENTRY) <= GATE[1], len(ENTRY)
    out_dir = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(ENTRY, encoding="utf-8")
    out.chmod(0o644)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
