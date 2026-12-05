"""The excuse you blurt out after wiping production.

Every developer has felt that half-second of silence right after
hitting enter on a command that cannot be taken back. The screen
goes quiet, the rows vanish, and the brain scrambles for the first
sentence that could possibly make it sound like someone else's
fault. This entry bottles that exact reflex: one short, panicked
line, delivered before anyone has even finished asking what
happened. It is the sound of denial arriving faster than the
backup restore ever could.
"""

import os

# The excuse itself: a single line, spoken before the damage sinks in.
TEXT = "Wait — I thought 'prod' was just staging's cooler nickname."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
