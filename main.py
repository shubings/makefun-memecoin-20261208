"""One-Line Memecoin Pitch — make.fun entry.
Competition: u-ninetynine99-n-one-line-memecoin-pitch-49a12b45
The program writes a one-sentence memecoin pitch into entry.txt.
"""

from os import environ
from pathlib import Path

# The name and the pitch belong together: $NAP pays the still
# wallets from the fees of everyone who cannot stop trading.
ENTRY_TEXT = "$NAP pays you to do nothing: wallets that sit still for a week split the fees of everyone who can't stop trading.\n"


# Fixed text only: the output never changes between runs.

def write_entry() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
