"""Entry for make.fun bounty: The Fridge Texts at 3AM.

Writes the one-line entry to entry.txt in the output directory.
"""

import os

# Three beats: the crime (empty carton returned), the disbelief
# ("Empty. Back. Inside me."), the dry verdict (funerals had more dignity).
# 140 characters, inside the 1-160 gate.
ENTRY = " ".join(
    [
        "You put the empty milk carton back at 3:09am.",
        "Empty. Back. Inside me.",
        "I have hosted funerals with more dignity than this, and I am a fridge.",
    ]
)


def main():
    # Gate is 1-160 characters; fail loudly rather than ship an invalid entry.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
