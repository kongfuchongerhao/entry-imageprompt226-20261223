"""Two-line entry: a reusable image prompt plus the detail it forces.

Line one is a subject-agnostic prompt template; line two names the single
concrete visual detail the prompt makes every generated scene include.
The whole entry stays within the 140-character gate.
"""
import os
from pathlib import Path

ENTRY = (
    "Candid photo of [subject] in its usual place, side window light, "
    "one masking-tape label dated by hand\n"
    "a masking-tape label dated by hand"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
