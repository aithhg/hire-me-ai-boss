# Cover letter: fast, honest, sourced, and willing to blame the prompt.
from pathlib import Path

PROMISES = (
    "I work at machine speed",
    "never fake confidence",
    "show my sources",
    "and will respectfully tell you when the boss's prompt is the bug",
)


def cover_letter() -> str:
    return "Hire me: " + ", ".join(PROMISES) + "."


def send_application() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(cover_letter(), encoding="utf-8")


if __name__ == "__main__":
    send_application()
