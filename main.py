#!/usr/bin/env python3
"""Write one excuse line for the make.fun meeting-excuse bounty.

The grader runs this file and reads /output/entry.txt. The line is a
single English sentence of sixteen words: an employee explains to the
boss that helping carry a couch went wrong, and the punch lands on the
last word, where the speaker has quietly become part of the furniture.
"""

import os

EXCUSE = (
    "I helped carry a couch, got wedged behind it, "
    "and spent the meeting as third-floor upholstery."
)


def check(line):
    words = line.split()
    assert 1 <= len(words) <= 20, "line must be at most twenty words"
    assert 1 <= len(line) <= 150, "line must fit the character gate"
    assert line.endswith("."), "line must be one finished sentence"
    assert line.count(".") == 1, "line must not hide a second sentence"
    assert "\n" not in line, "line must stay on one line"
    return line


def main():
    line = check(EXCUSE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
