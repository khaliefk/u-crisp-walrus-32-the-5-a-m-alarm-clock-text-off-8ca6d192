"""Write the 5 A.M. alarm clock text entry.

The timestamp and speaker land first. The bet then gives the owner a
stake, and the rise/bread-browner pairing closes the appliance insult
in one short text-like line.
"""

import os

ENTRY = (
    "5 a.m. Alarm clock here: I bet the toaster you'd rise, and I "
    "won't lose to a bread-browner."
)


def validate(entry):
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if not entry.endswith("."):
        raise ValueError("entry must end with a period")
    if "\n" in entry:
        raise ValueError("entry must be one line")


def write_entry(entry):
    validate(entry)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(entry)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(entry)
    return path


if __name__ == "__main__":
    written = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {written}")
    print(ENTRY)
