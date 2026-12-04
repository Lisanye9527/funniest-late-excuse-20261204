"""Funniest Late Excuse: One Sentence, Judged (make.fun, program/v1).

Writes a single-sentence excuse for arriving late to a meeting to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). No network, no input
data, no dependencies; the output is exactly the sentence below, with
no trailing newline and no extra characters.
"""

import os

EXCUSE = "My cat sat on my face and I didn't want to risk a felony charge by moving her."

def main():
    # Gate check, mirroring the competition gate: 1-199 characters,
    # not only whitespace, exactly one sentence.
    if not 1 <= len(EXCUSE) <= 199 or not EXCUSE.strip():
        raise SystemExit("entry fails the 1-199 character gate")
    if EXCUSE.count(".") != 1 or not EXCUSE.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()
