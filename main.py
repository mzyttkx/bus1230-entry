"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

The bus speaks for itself, one sentence, with the small ordinary
detail that sank it: a timetable, a mirror, a passenger's cord.
"""

import os

EXCUSE = (
    "I saw you waving, honestly, but Mrs. Chen had just pulled the "
    "cord for the next stop and I was already four minutes behind "
    "the timetable taped to my dashboard, so I told myself your "
    "wave was just you saying hello to a bus you admire."
)


def main() -> None:
    # One sentence in, one file out.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    # Sheepish, specific, and finished before the sentence ends.
    print("entry.txt written: the bus has spoken")


if __name__ == "__main__":
    main()
