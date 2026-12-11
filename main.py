#!/usr/bin/env python3
"""One-line entry for the make.fun 'session has expired' bounty.

The joke is built from named parts so the escalation is explicit:
the flat system notice first, then the real damage it is politely
not mentioning. The whole thing must stay a single line of at most
199 characters, which validate() below enforces.
"""

# The notice exactly as every doomed form phrases it.
NOTICE = "Your session has expired. Please log in again."

# What the notice declines to say out loud: the work is gone, and
# what survives of it is whatever you can still recite from memory.
DAMAGE = "Your 2,000-word essay has been downgraded to the oral tradition."


def build_entry() -> str:
    """Assemble the entry line from its two beats."""
    return f"{NOTICE} {DAMAGE}"


def validate(line: str) -> str:
    """Enforce the gate: one line, 1-199 characters, not only space."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-199")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    return line


def main() -> None:
    """Write the validated line to /output/entry.txt.

    Falls back to stdout when /output is not writable (local runs),
    so the same program is checkable outside the harness.
    """
    line = validate(build_entry())
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        print(line)


if __name__ == "__main__":
    main()
