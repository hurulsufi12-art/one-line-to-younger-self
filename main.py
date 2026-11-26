"""One Line to Your Younger Self.

Writes a single English line addressed to the writer's younger self to
/output/entry.txt (overrideable only via ENTRY_OUTPUT for local testing).
Gate (RULES.txt): UTF-8 text, 1-200 characters, not whitespace only, one line.
Stdlib only. No network, no file reads, no model calls, no randomness.
"""

import os

LINE = (
    "Kid, you will fail that exam, cry in the stairwell, and still be fine "
    "\u2014 the score you thought would end you is the one nobody remembers."
)

DEFAULT_OUTPUT = "/output/entry.txt"
SENTENCE_END = (".", "!", "?")


def validate_line(text):
    """Check a candidate line against the gate and the one-sentence rule.

    Returns the text unchanged when valid. Raises TypeError for a wrong
    type and ValueError for every gate violation, before any output is
    written.
    """
    if not isinstance(text, str):
        raise TypeError("line must be str, got %s" % type(text).__name__)
    if not text:
        raise ValueError("line is empty")
    if not text.strip():
        raise ValueError("line is whitespace only")
    if len(text) < 1 or len(text) > 200:
        raise ValueError("line is %d characters, gate is 1-200" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not text.endswith(SENTENCE_END):
        raise ValueError("line must end with one sentence terminator")
    body = text[:-1]
    for sep in (". ", "! ", "? "):
        if sep in body:
            raise ValueError("line must be a single sentence")
    if sum(body.count(c) for c in ".!?") > 0:
        raise ValueError("line must be a single sentence")
    text.encode("utf-8")  # raises UnicodeEncodeError on lone surrogates
    return text


def main():
    line = validate_line(LINE)
    out_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
