"""Write the competition entry: one text message from the future self.

Reads nothing, needs nothing but the standard library. The entry is a
single line written to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = (
    "future you here: do NOT name the roomba. "
    "you will grieve it like a pet.\n"
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
