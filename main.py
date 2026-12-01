"""Sell Ice to a Penguin in One Line — make.fun entry.

Idea: scarcity + specificity + a deadline. The pitch names the penguin
(Pingu), makes the ice a one-of-a-kind artifact (the last glacier-grade
cube, 2,147 flakes hand-counted), makes Pingu the only possible buyer
(his igloo is the only address on the delivery list), and closes with
urgency (the truck leaves in nine minutes). One named buyer, one
counted object, one ticking clock — the three things that make a
one-liner feel like a sale instead of a joke.
"""

import os

# The entry is a single fixed line: no randomness, no network, no
# external files — the program is deterministic so both grader runs
# produce byte-identical output.
ENTRY = (
    "Pingu, this is the last glacier-grade cube on Earth \u2014 2,147 flakes, "
    "hand-counted. Your igloo is the only address on the delivery list, "
    "and the truck leaves in nine minutes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
