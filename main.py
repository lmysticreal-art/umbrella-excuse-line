import os
from pathlib import Path

ENTRY = (
    "After three winters in your closet, I faked my death on the 7:42 train. "
    "Tell the coat rack I loved her."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
