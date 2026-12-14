"""One Line, Real Laughs: Life With AI Assistants — entry program.

Writes the one-liner to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os

LINE = (
    "I whisper to my AI assistant at 2 a.m. so I don't wake the house, "
    "and it replies at full volume like it's announcing a flight."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
