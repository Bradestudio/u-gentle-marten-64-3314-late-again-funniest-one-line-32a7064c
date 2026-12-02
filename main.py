"""Late Again: Funniest One-Line Excuse — make.fun bounty entry.

Writes one line (105 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Stdlib only, no network,
deterministic: the same bytes on every run.

The excuse is half believable (a smart lock really can update
overnight) and fresh (no alarm, no traffic, no dog — the thing
keeping the sender late is their own front door demanding proof
they are human). The laugh lands on the last words: the CAPTCHA
is the punchline, and the sender has to pass it just to leave
their own house. One read, one twist, in the voice of a real
person messaging their boss.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my smart lock updated overnight, and now "
    "I have to pass a CAPTCHA to leave my own house."
)


def main():
    text = ENTRY
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be exactly one line")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if "  " in text:
        # A double space reads as a typo in a message typed by a real
        # person, and it wastes a character the punchline could use.
        sys.exit("entry must not contain a double space")
    if not 1 <= len(text) <= 159:
        sys.exit("entry must be 1-159 characters, got %d" % len(text))
    if not text.startswith("Sorry I'm late"):
        sys.exit("entry must open as a late-for-work message")
    if not text.endswith("own house."):
        # The twist must land on the last words: the CAPTCHA guards
        # the sender's own front door.
        sys.exit("entry must end with the twist about my own house")
    if "CAPTCHA" not in text:
        sys.exit("entry must name the fresh premise")
    if "smart lock" not in text:
        # The premise must stay the smart lock: a familiar device
        # behaving absurdly is what keeps the excuse straight-faced.
        sys.exit("entry must name the smart lock premise")
    if "\u2014" not in text:
        sys.exit("entry must keep the em dash after the apology")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify the file is exactly the gated text, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated text")
    print("wrote %s (%d chars, %d bytes, 1 line)"
          % (path, len(text), len(data)))


if __name__ == "__main__":
    main()
