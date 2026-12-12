import os
from pathlib import Path

ENTRY = (
    "200g grated potato squeezed dry in a towel, 2 eggs, 30g Parmesan: "
    "hot pan, 6 minutes untouched, flip once — shattering edges, molten "
    "centre, bistro rösti."
)
GATE = (1, 160)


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
