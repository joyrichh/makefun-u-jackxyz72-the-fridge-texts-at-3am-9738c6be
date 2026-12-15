"""The Fridge Texts at 3AM — make.fun entry.

A fridge texting at 3AM: dry, slightly needy, oddly observant. The angle is a specific midnight habit everyone recognises — shredded cheese eaten by the fistful in the fridge light — with the twist saved for the last five words.

Writes the entry text (UTF-8, 1-160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Deterministic: same bytes every run, standard library only.
"""
import os

ENTRY = "You said 'just water,' then ate shredded cheese by the fistful in my light like a raccoon with a mortgage."
GATE_MAX = 160


def main() -> None:
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY, "entry must be one clean line"
    text = ENTRY + "\n"
    assert 1 <= len(text) <= GATE_MAX, f"entry is {len(text)} chars, gate is 1-{GATE_MAX}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
