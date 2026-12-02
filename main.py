"""Name the Final Boss — entry program.

Writes one short original boss name to /output/entry.txt and nothing else.
"""

import os

BOSS_NAME = "The Stillborn Star"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BOSS_NAME)


if __name__ == "__main__":
    main()
