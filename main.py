"""The Moon Gets One Star — make.fun bounty entry.

Writes a single one-star review of the Moon (100 characters) to
/output/entry.txt. Pure Python standard library, fully deterministic.
"""

import os

ENTRY = (
    # Three beats, one grievance: unpaid rent, stolen light, 3 a.m. wake-up.
    "One star. The Moon never pays rent, borrows the Sun's light, "
    "and still wakes me up glowing at 3 a.m."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
