"""Four Words, One Room: The Line You Said Out Loud.

Variant D -- dinner with her parents. Writes the entry (one sentence
of context plus the line of direct speech actually said out loud) to
/output/entry.txt.
"""

import os

ENTRY = (
    "Her parents were staring at me over dinner. "
    '"I mean, your daughter is lovely - it is the rest of the family '
    'I am worried about."'
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry line must not be empty")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
