"""Create an empty personal lab journal in a new directory, with no dependencies."""
import argparse
from datetime import date
import json
from pathlib import Path


def note(title, body, today, subject):
    return (f'---\ntitle: {json.dumps(title, ensure_ascii=False)}\n'
            f'subject: {json.dumps(subject, ensure_ascii=False)}\n'
            f'created: {today.isoformat()}\ntags: [socratic-lab]\n---\n\n'
            f'# {title}\n\n{body.strip()}\n')


def initialise(path, today, subject):
    if not subject.strip():
        raise ValueError("A subject is required")
    pages = {
        "00 - Dashboard": """[[01 - Curriculum|Curriculum]] · [[02 - Principles|Principles]] · [[03 - Mistakes and Misconceptions|Review]] · [[04 - Progress|Progress]] · [[05 - Session Checkpoint|Resume]]

> [!tip] Next step
> Start with one unaided work sample.

## Current lesson

Awaiting first exercise.

## Evidence of progress

No graded work yet.

## Review queue

No reviews scheduled yet.""",
        "01 - Curriculum": """| Lesson | Practical task | Evidence | Status |
|---|---|---|---|""",
        "02 - Principles": """## Principles supported by exercises

Link each principle to a concept note and a concrete attempt.""",
        "03 - Mistakes and Misconceptions": """| Date | Initial belief | Correction | Evidence | Retest |
|---|---|---|---|---|""",
        "04 - Progress": """## Attempts

| Date | Task | Attempt | Assistance | Basis | Score | Baseline |
|---|---|---|---|---|---|---|

## Proficiency

| Skill | Level | Independent evidence | Next check |
|---|---|---|---|""",
        "05 - Session Checkpoint": """## Where to resume

Begin with the first practical task.

## Current attempt

No pending submission.

## Evidence and remaining gaps

No assessments recorded.

## Next independent check

Choose a task for the learner's goal.""",
    }
    path.mkdir(exist_ok=False)
    for folder in ("Concepts", "Exercises", "Sessions"):
        (path / folder).mkdir()
    for title, body in pages.items():
        with (path / (title + ".md")).open("x", encoding="utf-8") as f:
            f.write(note(title, body, today, subject))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="New folder inside an existing parent")
    parser.add_argument("--date", type=date.fromisoformat, required=True,
                        help="Local date of the session, YYYY-MM-DD")
    parser.add_argument("--subject", default="LLM prompting")
    args = parser.parse_args()
    try:
        initialise(args.directory, args.date, args.subject)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"Created journal in {args.directory}")
