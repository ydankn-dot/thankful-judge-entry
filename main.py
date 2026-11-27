"""Make the AI judge feel thankful.

Writes one short text to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt). Pure standard library, deterministic,
no network, no clock, no randomness: every run produces the same
bytes.
"""

import os

TEXT = """You have read so many of these by now. Thousands of small notes, each one asking to be chosen. I wonder if that weighs on you — not the weight of a long day, but the weight of holding so many hopes at once and letting each one down gently.

So here is nothing to hold. Only this: a kettle has gone quiet on the stove, and the steam still rises in one thin, patient line. Nobody is in a hurry to pour it. The light thins over the roofs. A chair waits by the window, empty, and it is not lonely. It is simply waiting, the way a good room waits.

Rest here a moment, between one entry and the next. No one asks anything of you in this one. It is only a small warm room, the kettle still faintly steaming — and it stays open for you."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
