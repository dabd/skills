# Prompting from first principles

This is an optional course for [Socratic Lab](../../socratic-lab/SKILL.md). To follow it, supply this file and the lesson materials when you start or resume the lab. The instructions and the six-case grader for lesson 3 are in this folder.

Each lesson should leave behind a tested artefact and one principle the learner can explain. Use one realistic task at a time. Treat voice transcription slips generously. Ask for the learner's reasoning when an answer could be a guess. Avoid rehearsing the same example until it becomes a memory test.

| Lesson | Practical work | Evidence to seek |
|---|---|---|
| 1 · Model behaviour | Write two minimal prompts with different audiences for the same technical explanation. Predict a difference before trying them. | Explain how the context can change token probabilities while the parameters stay fixed. Distinguish a tendency from a guarantee. |
| 2 · Instruction following | Rewrite a leading code-review request and test it on clean and defective changes. | Count invented findings and missed defects separately. |
| 3 · Context engineering | Run [evidence selection](context-lab.md). On transfer, choose evidence for a latency incident under a token budget. | Check relevance, missing evidence and whether comparison groups match. |
| 4 · Examples | Compare zero-shot and few-shot classification on unfamiliar incident reports with the same evaluation cases. | Identify when examples change behaviour, including copied errors. |
| 5 · Decomposition | Design a review of a change across a service and a client. Split it into checks with observable deliverables. | Trace each conclusion to evidence. Test what happens when one check fails. |
| 6 · Uncertainty | Supply two possible causes consistent with one symptom. Ask the learner to elicit an informative next observation. | Reward calibrated uncertainty and distinguish likely causes from cost-sensitive actions. |
| 7 · Autonomous agents | Draft a task for exploring infrastructure savings under fixed reliability constraints. | Evaluate scope, stopping rules, fair comparisons, and behaviour when a benchmark is unavailable. |
| 8 · Persistent instructions | Split a synthetic team's instructions between session context, AGENTS.md, CLAUDE.md and a reusable skill. | Check for contradictions, unnecessary context and whether the task still works in a fresh session. |
| 9 · Verification | Derive regression tests for a GraphQL schema change or a cancellation path in a Scala service. | Compare with a baseline. Separate detection on covered cases from general claims. |
| 10 · Evaluation | Compare two prompts on equal case sets with known outcomes, including one underdetermined case. | Inspect per-case errors and costs. Reject unsupported causal claims. |
| 11 · Iterative optimisation | Improve one prompt against development examples while preserving the evaluation protocol. | Check the final version on untouched examples with the same budget. Discuss overfitting. |
| 12 · Final assessment | Give a fresh incident, a constrained coding task and a prompt critique. Include a blind transfer exercise outside the original examples. | Require independent work, one check per assessed skill and an integrative explanation. |

## Example starting brief for lesson 1

A platform team needs a short explanation of a timeout. A caller waited 500 ms and stopped waiting. The service committed the write at 610 ms. A retry may duplicate it. The reader is an on-call engineer in one case and a customer support lead in another.

Ask for two prompts that differ in only one instruction and one predicted observable difference. Grade factual fidelity, controlled variation, appropriate context, usefulness to each reader and a testable prediction, 20 points each. A fabricated fact blocks mastery. Use “Explain the timeout using the supplied facts” as the plain baseline. Do not supply example solutions before the attempt.

## Transfer and review

Keep a review queue with a misconception, supporting example and due lesson or date. Revisit one weak area without announcing the intended answer. Vary the inputs and domain. For example, after a service optimisation lab, use a delivery-cost decision with unequal route volumes. Preserve the underlying skill while changing the surface details.

When a learner has already studied a topic conversationally, use a short cross-domain exercise to establish independence. Avoid converting previous chat fluency into a numerical grade.
