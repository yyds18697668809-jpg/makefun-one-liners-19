import os
from pathlib import Path

ENTRY = (
    "Tell my fan it can stop screaming now. Since Tuesday it's been the "
    "loudest thing in this house, and I'm the one dying."
)
GATE = (1, 120)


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
