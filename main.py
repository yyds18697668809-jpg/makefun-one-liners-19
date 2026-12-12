import os
from pathlib import Path

ENTRY = (
    "Tip: fold the laundry on the bed, not the chair — its tenant already "
    "pays rent in hoodies and never folds anything."
)
GATE = (1, 160)


def main() -> None:
    assert GATE[0] <= len(ENTRY) <= GATE[1], len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    out_dir = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(ENTRY, encoding="utf-8")
    out.chmod(0o644)
    print(ENTRY)
    print(len(ENTRY), len(ENTRY.split()))


if __name__ == "__main__":
    main()
