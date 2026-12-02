"""Adulthood, Reviewed in One Sentence - make.fun entry."""

import os

ENTRY_LINE = (
    "Return denied: opened, lived in, half-lemon in the fridge. "
    "Restocking fee is apparently the rest of my life."
)


def output_dir():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    return chosen if chosen else os.getcwd()


def main():
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_LINE + "\n")
        fh.flush()
        with open(target, "rb") as check_fh:
            raw = check_fh.read()
        text = raw.decode("utf-8")
        body = text[:-1] if text.endswith("\n") else text
        assert 1 <= len(body) <= 160, "entry length out of range"
        assert body.strip(), "entry is whitespace only"
        assert "\n" not in body, "entry contains an internal newline"


if __name__ == "__main__":
    main()
