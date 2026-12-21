from pathlib import Path
from os import environ

EXCUSE = (
    "Sorry, I set three reminders, then confidently reminded everyone else "
    "and somehow never reminded myself to actually attend."
)


def emit() -> str:
    target = environ.get("MAKEFUN_OUTPUT_DIR", "")
    if target:
        folder = Path(target)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(EXCUSE + chr(10), encoding="utf-8")
    return EXCUSE.strip()


if __name__ == "__main__":
    print(emit())
