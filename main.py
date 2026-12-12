"""Emit the session-expired one-liner for the make.fun judge."""

import os

MESSAGE = (
    "Your session has expired. For your security, please log in again "
    "and pretend the last 20 minutes of typing never happened."
)


def destination() -> str:
    folder = os.getenv("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        return os.path.join(folder, "entry.txt")
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


if __name__ == "__main__":
    assert MESSAGE.strip() and len(MESSAGE) <= 199
    with open(destination(), "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)
