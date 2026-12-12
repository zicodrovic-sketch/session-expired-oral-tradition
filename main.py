#!/usr/bin/env python3
"""One-line entry for the make.fun 'session has expired' bounty.

Re-entry conceit: the form did not just eat the text, it processed
it. A resignation typed at full courage comes back from the timeout
already filed — bureaucratically reclassified as something its
author will, in fact, continue to put up with. The line must stay
a single line of at most 199 characters, which validate() enforces.
"""

# The system's whole contribution: two words, no apology attached.
NOTICE = "Log back in."

# The document that did not survive the session: long enough to
# prove it was serious, specific enough to hurt when it vanished.
LOST_DOCUMENT = "Your 64-line resignation"

# Where the system filed it — not sent, not saved, just categorised
# under the author's demonstrated tolerance.
FILING = "has been filed under things you'll put up with."


def build_entry() -> str:
    """Assemble notice, lost document, and filing in that order.

    The pause after the notice is the login screen; everything
    after it is the clerk stamping the resignation into the
    wrong drawer while you watch.
    """
    return f"{NOTICE} {LOST_DOCUMENT} {FILING}"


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
    so the filing can be inspected outside the harness too.
    """
    line = validate(build_entry())
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        print(line)


if __name__ == "__main__":
    main()
