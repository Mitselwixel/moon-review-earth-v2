"""make.fun entry: One Line - The Moon's Review of Earth.

Writes exactly one line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years.

The line is a give-and-take contrast: the Moon gave Earth tides and a night
light; humanity repaid it with two real Apollo artefacts left on the surface,
a flag and a golf ball. The golf ball is the punchline: a real, specific,
slightly absurd detail (Alan Shepard, Apollo 14) that lands last and makes
four billion years of service look repaid with litter.
"""

import os
from pathlib import Path

LINE = "I gave them tides and a night light; they left me a flag and a golf ball."


def main() -> None:
    # Entry gate: exactly one line, at most 140 characters.
    assert "\n" not in LINE and len(LINE) <= 140, (
        "gate failed: LINE must be one line of at most 140 characters"
    )
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
