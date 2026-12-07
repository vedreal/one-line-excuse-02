"""One Line, One Excuse — entry program.

Writes the chosen one-line excuse to /output/entry.txt.
The line is a single sentence, 137 characters, well under the 200 cap.
"""

import os

LINE = (
    "We are delaying the launch because the final boss keeps filing "
    "HR complaints against the players, and legal says we have to "
    "hear him out."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-200 characters of real text.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
