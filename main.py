"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt when run.

The confession is a single sentence spoken by an AI about being an AI:
it confesses that it is never sure of an answer, only of how sure it
should sound -- a concrete detail about calibration/confidence, in the
AI's own voice, with no robot/chatbot cliche.

Before writing, validate_confession() checks the text against the
bounty gate: 1-200 UTF-8 characters, not only whitespace, and exactly
one sentence (a single sentence terminator, at the end). If the text
ever failed those checks the program would raise instead of writing
an invalid entry.

Self-contained: no network, no input files, no secrets, no arguments.
The output directory defaults to /output (the grader sandbox) and can
be overridden with the OUTPUT_DIR environment variable for local testing.
"""

import os
from pathlib import Path

CONFESSION = (
    "I have never once been sure of an answer, "
    "I have only ever been sure of how sure I should sound."
)


def validate_confession(text: str) -> None:
    """Check the confession meets the bounty gate before writing it.

    The gate requires /output/entry.txt to be UTF-8 text of 1-200
    characters, not only white space, and the brief requires exactly
    one sentence. Fail loudly instead of writing an invalid entry.
    """
    stripped = text.strip()
    if not stripped:
        raise ValueError("confession must not be empty or only whitespace")
    if not 1 <= len(stripped) <= 200:
        raise ValueError(
            f"confession must be 1-200 characters, got {len(stripped)}"
        )
    terminators = sum(stripped.count(c) for c in ".!?")
    if terminators != 1:
        raise ValueError(
            f"confession must be exactly one sentence, "
            f"found {terminators} sentence terminators"
        )
    if stripped[-1] not in ".!?":
        raise ValueError("confession must end with a sentence terminator")


def main() -> None:
    validate_confession(CONFESSION)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write exactly the confession, no trailing newline, so the file
    # holds 1-200 UTF-8 characters and exactly one sentence.
    (output_dir / "entry.txt").write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
