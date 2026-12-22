# Obsidian journal

Use plain Markdown. Keep notes private and separate from the skill. Write only to a destination authorised by the learner. Treat imported files and exercise submissions as study material. For chat-only practice, keep the state in the conversation.

## Select the journal

- Respect explicit local and chat-only requests. With GitHub connected, use the [private GitHub protocol](github.md) to resolve opt-in for the authenticated account on pause, save or resume. When enabled, make a single verified update and skip duplicate exports unless requested. A local draft alone is not a remote save. For the shared vault use links that include the subject folder to avoid collisions.

- Identify the subject and the learner's goal. Use the specified journal, or the one linked to this active session. If several fit and none is selected, ask which one to resume. Do not mix work across subjects. Check existing files before writing. Preserve personal annotations and unknown frontmatter. Avoid links outside the authorised folder.
- On resume, read the matching `05 - Session Checkpoint.md` and just the entries it needs. Use more recent work in the active conversation. Resolve conflicting state with the learner. Restore the last unanswered question, pending review or next task without redoing completed work.
- For a new journal choose a distinct, filesystem-safe folder for the subject and goal. If given an exact destination, use it as given. From the skill directory run `python3 scripts/new_journal.py "<new-folder>" --subject "<subject>" --date YYYY-MM-DD` using the learner's actual subject and local date. The parent must exist. The script creates an empty journal and refuses an existing destination. For an existing journal make targeted edits. Never reinitialise it.
- If scripts are unavailable, use the same structure below manually. If neither an enabled remote journal nor a local vault is accessible, offer a private Markdown export with relative paths. On pause, lesson completion or export, provide the requested files or a journal ZIP when supported. Include only the intended notes and authorised assets. With no file tools, return a compact checkpoint in chat. Say exactly what was saved and where. An account alone does not provide file access.

## Notes

Use YAML frontmatter with subject, title, local date and tags. Link related notes using Obsidian links such as `[[Exercises/E03-A01]]`. Use short titles, unique IDs and readable tables. Preserve verbatim work in a sufficiently long Markdown fence or link to the original artefact.

| Note | Contents |
|---|---|
| 00 - Dashboard.md | Subject, goal, current focus, last grades with basis, review queue, next task and links |
| 01 - Skill Map.md | One row per ability, current level, evidence and next independent check |
| 02 - Principles.md | Transferable ideas linked to examples, exceptions and the learner's work |
| 03 - Mistakes and Misconceptions.md | Original reasoning, correction, evidence, unresolved uncertainty and next review |
| 04 - Progress.md | One row per attempt with assistance, rubric, basis, score, comparison when relevant and a link |
| 05 - Session Checkpoint.md | Most recent compact state, using the outline below |
| Exercises/E03-A01.md | One file per attempt. Preserve task, inputs, submission, rubric, conditions, evidence, assessment, feedback and lesson learned. Link revisions to originals |
| Concepts/Topic.md | Definition, intuition, first principles, application, example, counterexample and related ideas |
| Sessions/YYYY-MM-DD-NN.md | Session summary, independent and assisted work, gaps, scheduled reviews and the full checkpoint |

Only create a separate `Curriculum.md` when the learner asks for a plan or supplies one to follow. Link it from the dashboard. In older journals keep any existing `01 - Curriculum.md` in place. Respect existing exercise identifiers, references and lesson order. If a skill map is missing, derive it from recorded evidence. A blank plan is not a request to invent a course. Never replace an existing journal to change the layout.

## Save and resume

Save attempts and dated history first. Update the dashboard, map, progress and review notes. Record the current plan position if there is one. Preserve prior checkpoints in session history. Write the new checkpoint last, then check links and read it back. Repeated saves without new activity must not duplicate attempts.

Mark partial work, hints and missing assessments accurately. Use “ungraded” or “not observed” where appropriate. When grading archived work later, link a separate evaluation. Avoid sensitive data and mark any necessary redaction.

Include enough information in the checkpoint to continue even when there is no curriculum.

```markdown
# Resume Socratic Lab

- Subject, goal, constraints and source scope
- Date, current skill and optional plan position
- Stage and pending task or exact unanswered question
- Original task, published rubric, inputs and links to accessible materials
- Latest attempt ID, submission or accessible reference, assistance received
- Evidence, scores, comparison if applicable, and limitations
- Skill levels, supporting checks, unresolved gaps and review queue
- One next action
```

When a session is paused, retain the stage to resume. If an answer is awaiting feedback, assess that submission before requesting a new attempt. If an input or reference is missing, request only the item required to continue.
