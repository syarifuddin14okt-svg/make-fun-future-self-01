"""Future You: Water the Plant — one funny text from your future self,
under 200 characters.

The Texts From Your Future Self gate: /output/entry.txt must hold
exactly one line of UTF-8 text, 1-200 characters, not whitespace-only.
The joke is a text from a future self with a specific, lived-in voice:
the plant nobody waters outlives the gym membership, the side hustle
and the situationship — and the punchline lands on a pun, "rooting",
in the last clause. Fresh angle: not the obvious broke/tired joke.
"""

import os

LINE = (
    "Future you here. The plant you keep forgetting to water? "
    "It outlived the gym membership, the side hustle, AND the "
    "situationship. Water it. It's the only thing still rooting "
    "for you."
)


def verify_output() -> None:
    """Read-back verification: the file on disk must be byte-identical
    to the line this program wrote (guards against a partial write)."""
    with open("/output/entry.txt", "rb") as f:
        on_disk = f.read()
    assert on_disk == LINE.encode("utf-8"), (
        f"read-back mismatch: {len(on_disk)} bytes on disk, "
        f"{len(LINE.encode('utf-8'))} expected"
    )


def main() -> None:
    # Gate assertions: one line, 1-200 chars, not whitespace-only.
    assert LINE.strip(), "line must not be whitespace-only"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_output()


if __name__ == "__main__":
    main()
