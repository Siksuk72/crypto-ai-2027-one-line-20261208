#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

The whole entry is a single sentence: a bold, checkable prediction
for crypto and AI in 2027. This program writes that sentence to
/output/entry.txt and nothing else.
"""

from pathlib import Path

# The prediction. Grounded in December 2026 facts, checked 8 Dec 2026:
# Bitcoin fell from ~$59,000 (2 Dec) to a $40,832 low (5 Dec) and was
# trading near $47,000 on 8 Dec, ahead of the 8-9 Dec FOMC meeting.
# The call: a full recovery past $150,000 by December 2027, driven not
# by human traders but by AI agents executing their owners' standing
# orders while their owners sleep.
PREDICTION = (
    "By December 2027, Bitcoin closes above $150,000 — bought back "
    "from its $40,000 December crash by AI agents running their "
    "owners' standing orders while their owners sleep."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def check_prediction(text: str) -> str:
    """Enforce the gate: one non-blank line, 1-200 characters."""
    if not text.strip():
        raise ValueError("prediction must not be blank")
    if text != text.strip():
        raise ValueError("prediction must not have leading/trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"prediction is {len(text)} chars, over the {MAX_CHARS} cap"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must be a single line")
    return text


def main() -> None:
    line = check_prediction(PREDICTION)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write the bare line with no trailing newline: the gate counts the
    # file's characters, and the judged text is exactly this sentence.
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
