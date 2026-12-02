"""Name the Final Boss — entry program.

Writes one short original boss name to /output/entry.txt and nothing else.
"""

import os

BOSS_NAME = "The Stillborn Star"


def validate_boss_name(name: str) -> str:
    """Check the boss name against the competition gate.

    The gate requires /output/entry.txt to hold 1-60 UTF-8 characters
    and not only whitespace, so refuse a name that would fail it
    instead of writing an invalid entry.
    """
    if not isinstance(name, str):
        raise ValueError("boss name must be text")
    if not 1 <= len(name) <= 60:
        raise ValueError(
            f"boss name must be 1-60 characters, got {len(name)}"
        )
    if not name.strip():
        raise ValueError("boss name must not be only whitespace")
    return name


def main() -> None:
    name = validate_boss_name(BOSS_NAME)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(name)


if __name__ == "__main__":
    main()
