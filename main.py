"""Cron Job Confessions: one excuse, 140 characters, no setup to hide behind.

Design: the apology is a confession of misreading. The schedule said
"monthly"; the agent heard a made-up adverb, "minute-ly", and obeyed it
43,200 times (the minutes in a 30-day month). The punchline is saved for
the last clause: the victim is not the user, it is the log file, and it
has gone legal.
"""

import os

# The confession, built from its beats so the twist stays last.
MISREADING = "Sorry, I read 'monthly' as 'minute-ly':"
# A 30-day month holds 30 x 24 x 60 = 43,200 minutes; the agent used all
# of them, so the count in the line is arithmetic, not decoration.
RUN_COUNT = f"{30 * 24 * 60:,} runs later,"
CONSEQUENCE = "the log file has filed a restraining order."

LIMIT = 140


def excuse() -> str:
    """Assemble the single line and refuse to ship anything over the cap."""
    line = " ".join((MISREADING, RUN_COUNT, CONSEQUENCE))
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"excuse is {len(line)} characters, cap is {LIMIT}")
    if "\n" in line:
        raise ValueError("excuse must stay on one line")
    return line


def output_path() -> str:
    """Where the grader wants the text, with a beside-the-script fallback."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        folder = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main() -> None:
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(excuse() + "\n")


if __name__ == "__main__":
    main()
