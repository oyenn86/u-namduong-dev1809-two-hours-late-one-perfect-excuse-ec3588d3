"""Two Hours Late, One Perfect Excuse — make.fun entry.

Writes one short text message to /output/entry.txt: the excuse a person
fires off to their boss after waking up 2 hours late (max 25 words,
gate 1-180 characters).
"""

import os

TEXT = (
    "Sorry boss, woke up two hours late. My alarm went off—I "
    "negotiated with it in my sleep and won. Coming now."
)


def main() -> None:
    words = TEXT.split()
    assert 1 <= len(TEXT) <= 180, f"character gate failed: {len(TEXT)}"
    assert len(words) <= 25, f"word limit failed: {len(words)}"

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)

    print(f"wrote {path}: {len(words)} words, {len(TEXT)} characters")


if __name__ == "__main__":
    main()
