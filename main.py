"""Too Alive — one sentence from the plant.

The sister hid it in a closet for the whole vacation so her selfies
would not look too alive; darkness did the rest. Writes the line to
$MAKEFUN_OUTPUT_DIR/entry.txt, the file the judge reads.
"""

import os

LINE = "I died because your sister Priya hid me in the closet for your whole vacation so her selfies wouldn't look too alive."


def main() -> None:
    # Gate: exactly one sentence, 1-200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.count(".") == 1 and LINE.endswith(".")
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
