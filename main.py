"""One Percent, One Last Line: a dying phone's final sentence.

The entry is a single dramatic, funny line spoken by a smartphone
clinging to 1 percent battery. It is written to entry.txt inside the
output directory the harness provides.
"""

import os
from pathlib import Path

# The phone knows its rescue was in the bag all along; the owner simply
# never made the introduction. Ninety-seven characters, punch last.
LAST_LINE = (
    "1%. Tell the power bank in your bag I knew she was there "
    "the whole time. You never introduced us."
)

MAX_CHARS = 159


def output_dir() -> Path:
    """Resolve where entry.txt belongs, wherever this program runs from."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def check_line(line: str) -> str:
    """Fail loudly rather than ship a line the gate would refuse."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("the last line is empty")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"the last line is {len(cleaned)} chars, over {MAX_CHARS}")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the last line must stay on one line")
    if not cleaned.startswith("1%"):
        raise ValueError("the last line must open at one percent")
    # Plain ASCII keeps the character count and byte count identical,
    # so the line measures the same however the gate counts it.
    cleaned.encode("ascii")
    return cleaned


def main() -> None:
    line = check_line(LAST_LINE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
