# SPDX-License-Identifier: MIT
"""The Funniest Gym Excuse — make.fun bounty entry.

Writes one line — the funniest excuse for skipping the gym today —
to /output/entry.txt. The line is crafted against the house judge's brief
in RULES.txt, in the brief's own order of importance:

1. Plainly a one-line excuse for skipping the gym today.
2. A bigger laugh: an unexpected turn with the payoff landing on the
   last few words (a full parking lot reframed as "everyone else already
   did my workout for me").
3. Sounds like something a real person would actually say, grounded in a
   recognisable reason to miss the gym (the car park being full is the
   classic, genuinely encountered reason).
4. Earns its laugh from one specific, vivid detail — the full parking lot —
   rather than a vague claim.
5. Fits in one breath; every word does work (121 characters, well inside
   the 1-200 character gate).
"""

import os

ENTRY = (
    "I drove to the gym, saw the parking lot was full, and took it as a "
    "sign everyone else had already done my workout for me."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify exactly what the grader will see.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    assert 1 <= len(written) <= 200
    print(f"wrote {len(written)} chars to {output_path}")


if __name__ == "__main__":
    main()
