"""Write one funny line about a resolution already broken.

Candidate duel (instant laugh > punchiness > relatability > originality):
- Lying-to-myself / Christmas confession: clever, but more smirk than laugh.
- Planner bought to plan being broke: relatable recursion, slower setup.
- Doomscrolling search in bed: specific and relatable, familiar territory.
- Snoozed alarm renamed for 2027 me: vivid, but a well-worn alarm joke.
- Quitting early, broken before Jan 1: the Dec 24 date is the mechanism,
  not decoration -- quitting the resolution early proves the resolution.
Winner: the early-quitting paradox, tightened in revision below.
"""

import os

# Revised: cut "everything/so naturally/a full/had even" and spend the saved
# characters on a closing punchline that reframes quitting as finishing.
LINE = (
    "I resolved to stop quitting things early, then broke it on Dec 24 "
    "\u2014 a week before it started. Finally, something I finished ahead of schedule."
)


def checked_line(text):
    """Return text only if it is a single line within the gate limits."""
    assert isinstance(text, str), "line must be text"
    assert "\n" not in text and "\r" not in text, "line must be one line"
    assert text.strip(), "line must not be only whitespace"
    assert text == text.strip(), "line must not have padding spaces"
    assert 1 <= len(text) <= 160, f"line length {len(text)} outside 1..160"
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(checked_line(LINE) + "\n")


if __name__ == "__main__":
    main()
