"""The 2027 Chaos Forecast Open — entry program for a make.fun micro.

Pure standard library. When run, it drops the forecast line into
entry.txt inside $MAKEFUN_OUTPUT_DIR (or /output), character for
character, with nothing appended.
"""

import os

ENTRY = "In 2027, grocery stores lock the butter behind glass, and the only thing still compounding is the rent."
MAX_LEN = 140


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return folder + os.sep + "entry.txt"


def emit(path):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


def main():
    assert len(ENTRY) <= MAX_LEN, f"too long: {len(ENTRY)}"
    assert "\n" not in ENTRY, "single line only"
    path = destination()
    emit(path)
    print(f"saved {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
