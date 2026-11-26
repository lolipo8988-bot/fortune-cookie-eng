"""Fortune Cookie Funnies for Engineers entry.

Writes exactly one funny fortune cookie message (<= 120 characters) for a
software engineer to /output/entry.txt. Deterministic: same bytes on every
run. No network, no secrets, no dependencies.
"""

import os

ENTRY = (
    "You will ship the fix on Friday at 4:59 p.m. \u2014 and spend the "
    "weekend wishing you hadn't."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
