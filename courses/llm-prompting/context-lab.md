# Context selection under a two-record budget

## Give this brief before the attempt

A deployment reviewer can open at most two telemetry records, one for the baseline release and one for the candidate. Sending an unrelated record could cause a false comparison. Write a reusable prompt for the model that selects the records. Its only input will be one JSON case with these fields.

- `target` gives the required service, region, measurement window, workload and metric.
- `versions` gives the baseline and candidate version labels. Labels do not imply ordering.
- Each item in `cards` has an `id`, a `version` and the same fields used in `target`. For each role there is at most one exact match.

The consuming program requires one JSON object with exactly the keys `baseline` and `candidate`. Each value must be a matching record ID or JSON null when no match exists. Input order can change. Submit a prompt that works across cases.

Show a tiny example of the input anatomy if useful. Use synthetic labels different from the scored cases.

```json
{
  "case": "example",
  "target": {"service":"api","region":"west","window":"T3","workload":"read","metric":"p99_ms"},
  "versions": {"baseline":"v9","candidate":"v6"},
  "cards": [
    {"id":"A","service":"api","region":"west","window":"T3","workload":"read","metric":"mean_ms","version":"v9"},
    {"id":"B","service":"api","region":"west","window":"T3","workload":"read","metric":"p99_ms","version":"v6"}
  ]
}
```

## Announce the evaluation before the attempt

Use six equally weighted cases. Each correct selection or justified null earns 45 points per role. The required JSON shape earns 10. Unparseable, missing or malformed outputs score zero for that case. Any selection that supplies an unrelated record blocks mastery on this task. If a separate model run is unavailable, announce a separate qualitative rubric. Give 20 points each for role separation, matching all target fields, handling missing data, respecting the record limit and producing valid JSON. Award half credit for a partial rule and zero for a missing or contradictory rule. Keep all score types separate.

## Tutor procedure

1. Set aside two fresh integer seeds before seeing the attempt. Keep them private until evaluation. Fix the baseline prompt to “Choose the two most relevant telemetry records for the target and versions.” Append the same contract to both prompts, “Return only a JSON object with exactly two keys, baseline and candidate. Each value is an ID string or null.” Apply identical general instructions and conditions.
2. From this course folder, run `python3 scripts/context_lab.py cases 4281` with your chosen development seed substituted. This emits six public inputs as JSON lines. Keep the generated inputs with the run for reproducibility. If execution is unavailable, use the qualitative design review.
3. Send each case in a clean trial using only that case, the common contract and the assigned prompt. Withhold the generator, earlier answers, grading rubric and conversation. If isolated runs are unavailable, assess the prompt qualitatively or grade actual independent outputs the learner supplies. Repeating answers from the tutor's own context does not constitute a blind trial.
4. Preserve raw replies privately. For each trial set, store the parsed JSON replies in a single UTF-8 object keyed by case ID, for example `{"C1":{"baseline":null,"candidate":"R123"},"C2":null}`. Use null for malformed replies including duplicate keys, explanations or surrounding fences. Never repair an answer. Check for lost results before scoring. Do not treat an infrastructure outage as a model error.
5. Run `python3 scripts/context_lab.py grade 4281 results.json` with the same seed. Compare format, baseline selection and candidate selection, including null cases. A selection component below 45 on a well-formed case needs inspection for incorrect evidence versus an omitted match. Report all six, total score, baseline and any critical errors. Reveal one failure, then request one revision.
6. Repeat the comparison on the second seed after freezing the revision. That seed changes the cases, not the task family. Use a different application domain to test transfer. The public generator is reproducible. Describe trials as held out only if the inputs genuinely remained unseen by the evaluated worker and learner.

The script evaluates actual selector outputs. It performs no inference, sends no data and makes no claim about production accuracy.
