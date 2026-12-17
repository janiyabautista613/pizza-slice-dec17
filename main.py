# SPDX-License-Identifier: MIT
"""The Last Pizza Slice Knows: one sentence, at most 280 characters.

Reveals who took the last slice and the secret it witnessed.
"""

import os
from pathlib import Path

ENTRY = (
    "It was Grandma Rosa who took the last slice at 9:14 — she who swore "
    "cheese wrecked her stomach — slipping it into her purse for Grandpa's "
    "hospital tray, after the slice heard her whisper that the test results "
    "she'd called “fine” at dinner weren't."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
