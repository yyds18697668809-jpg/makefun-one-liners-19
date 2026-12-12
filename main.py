import os
from pathlib import Path

ENTRY = (
    "Three stars. He reheats one coffee four times and calls the 6 a.m. "
    "alarm 'we're up,' but my bowl is filled before his cup. Lease renewed."
)
GATE = (1, 199)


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
