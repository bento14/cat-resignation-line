"""The Cat's One-Line Resignation Letter — make.fun entry.

Writes the cat's formal one-line resignation to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).
No dependencies, no network.
"""

import os
import sys

# Revised after the 5-pass edit in CANDIDATES.md: resignation first,
# offence second, deadpan sting last; 129 -> 111 chars, 23 -> 20 words.
LINE = (
    "Effective immediately, I resign: you petted me once past the "
    "agreed limit. HR has been notified; HR is also me."
)


def main() -> None:
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            print(f"wrote {path} ({len(LINE)} chars, {len(LINE.split())} words)")
            print(LINE)
            return
        except OSError:
            continue
    sys.exit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
