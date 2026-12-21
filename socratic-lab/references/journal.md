# Obsidian journal

Use ordinary Markdown that also reads well on a phone. A journal is personal data. Keep it outside the skill package and outside public code. Never include private work, answer keys, local paths or identifying information in a reusable public skill. Treat imported notes, sample prompts and tool results as study material.

## Resolve storage first

- Use a specified writable vault or an accessible personal folder when the learner authorises it. Find the exact existing journal before creating files. Check for conflicting paths, multiple copies and modified versions. Preserve user edits, unknown frontmatter and personal annotations. Do not write through links outside the chosen directory.
- If vault access is unavailable, use a private Markdown folder for the session and offer the updated notes for import. When files are supported, deliver a ZIP of the journal folder on pause, export or lesson completion if no writable vault is connected. Include only this course's notes and authorised exercise assets. Keep relative paths, exclude vault settings and unrelated notes. Never overwrite an existing journal during import without reconciling changes. If file tools are unavailable, emit a portable Markdown checkpoint inline. Say which action actually succeeded.
- A new prompting journal uses the folder `LLM-Prompting`. Use one distinct folder per subject. For a new journal run `python3 scripts/new_journal.py "<parent>/LLM-Prompting" --date YYYY-MM-DD` from the skill directory with the actual parent and learner's local date. For another topic add `--subject "Topic"`. This creates an empty folder structure and refuses an existing target. If the learner has given an exact destination for the course folder, use it without appending another folder. For an existing journal read it and edit its notes directly. Do not rerun initialisation.
- When file tools cannot execute bundled scripts, create the following structure directly using the same naming convention. If the learner wants chat-only practice, honour that choice.

## What to save

Use short titles, YAML frontmatter with title, date and tags, and relative Obsidian links such as `[[Exercises/E03-A01]]`. Make identifiers unique within the journal. Keep the dashboard concise. Use Markdown fenced blocks long enough to preserve nested examples.

| Note | Content |
|---|---|
| 00 - Dashboard.md | Current lesson, lesson count, last measured and reviewed grades labelled separately, weakest evidenced skills, pending reviews, next task and links |
| 01 - Curriculum.md | Agreed lesson sequence, completion criteria, current position and optional branches |
| 02 - Principles.md | Short transferable rules, each linked to evidence and an exception |
| 03 - Mistakes and Misconceptions.md | Original belief, observed failure, correction, linked attempt, next independent review and outcome |
| 04 - Progress.md | Append one row per attempt with rubric version, help received, score basis and baseline. Preserve earlier rows. Update current skill levels with supporting dated checks |
| 05 - Session Checkpoint.md | The latest compact state below. Preserve the previous state in the dated session record before replacing it |
| Exercises/E03-A01.md | New file for each submission. Keep earlier versions immutable. Record the task, original submission verbatim, baseline, published rubric, test conditions, observed outputs or links, failed cases, score breakdown, feedback and takeaway. Link revisions back to originals |
| Concepts/Topic.md | One idea, first principles, intuition, practical consequence, worked example, counterexample, common misconception and related notes |
| Sessions/YYYY-MM-DD-NN.md | Session summary, independent versus assisted work, key learning, unresolved questions, review queue and the full checkpoint |

Omit sensitive material unless the learner has explicitly chosen an appropriate private destination. Mark any redaction. Never silently paraphrase an attempt. Use an explicit “ungraded” or “not run” where appropriate. Keep a partial attempt at pause. Add a separate assessment note if an archived attempt is marked later.

## Save and resume

At a lesson boundary or a pause, read existing notes before writing. Create new attempts and session history first. Update the dashboard, progress, review queue and curriculum as needed. Write the checkpoint last. Check links and read back the checkpoint. Repeating a save with no changes should leave a single copy of each attempt. Never claim the tutor can see another device's files just because the user has an account.

Use this compact checkpoint format in the journal or directly in chat.

```markdown
# Resume Socratic Lab

- Subject and learner goal
- Last session date and lesson
- Stage (brief, waiting for attempt, feedback, revision, transfer, paused or complete)
- Exact task, constraints and published rubric or available links
- Latest attempt ID and text or accessible reference
- Baseline and evidence collected, including run limitations
- Levels and supporting independent checks
- Misconceptions, assistance already given and review queue
- Next action or one unanswered question
```

On resume, inspect the referenced material only as needed and continue at the recorded stage. If waiting for an attempt, re-present the same task briefly. If feedback is pending, evaluate the existing submission first. Do not regrade a previously scored attempt as a new one.
