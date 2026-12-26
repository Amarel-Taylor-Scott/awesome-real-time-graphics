---
name: test-project-lessons
description: "Test a lesson from a project, tune a rendering effect, or run a visual hill climb on quality and speed. Use for paired comparisons with validation views, a functional check and resource budgets."
---

# Test one improvement at a time

Write a falsifiable claim. For example, matching the original triangle order with a shared index buffer may reduce CPU time without changing a pixel. A different claim might concern the waterline in a reflection. Use one primary measure per experiment.

## Set up before tuning

- Freeze an original baseline and log source revision, seed, camera route, driver, quality, output dimensions and measurement boundary. Define lower-is-better costs, such as frame time in milliseconds or mean edge displacement in pixels. Reserve different views for validation. Save at least one final shot that will stay unseen until the design is chosen.
- Set budgets for peak memory, latency, image error or file size. Define absolute units. Check motion, frame order, clipping, exposure, input and loop continuity. Record cold starts separately. Change only one thing initially.
- Use the same recorded input for each pair. Alternate run order and repeat launches when timing matters. Estimate noise first. Never claim causation or a universal speedup from a single timing run.

## Run the decision check

Prepare one JSON object per measured trial. Use the following keys.

| Key | Meaning |
| --- | --- |
| id | Distinct run identifier |
| objective | Cost name with units, shared across both files |
| conditions | Matching description of the fixed settings |
| fit | Object mapping tuning view IDs to measured costs |
| validation | Separate object mapping reserved view IDs to costs |
| measures | Object mapping resource and quality metrics to their observed values |
| works | Boolean result of the functional checks |

Use different keys for the tuning and validation shots. Keep identical sets of keys in each trial. Put the upper bounds for the chosen measures in their own JSON object. From this skill folder run Python 3.11+ with your preset thresholds.

```sh
python3 scripts/compare.py before.json after.json --limits limits.json \
  --min-gain-pct "$MIN_GAIN" --allow-validation-increase "$ALLOWANCE" --out decision.json
```

The script requires a strictly smaller mean cost on tuning views, the minimum percentage gain, no validation view exceeding its absolute tolerance, a working result and every budget satisfied. A rejected trial returns exit status 2. The report does not infer statistical significance or establish that views were independent.

## Iterate and close

Choose the next small change on tuning evidence. Shrink the step after a miss, try both sides, and keep the simplest candidate at a tie. Save a dated row for every failure. A validation view used to steer the next trial has become tuning data. Replace it for the next independent check. Confirm the winning settings on the unseen shot, inspect the full sequence and report the actual cost alongside the visible difference.

## Optional bounded search

Use references/tile-budget.json as the shape of a parameter grid. Replace the units, values and bounds with those of your experiment. An axis can be an ordered number, integer_range, boolean or string choice. Each object in exclude forbids a matching combination of values. The grid digest changes if you change the experimental conditions.

```sh
python3 scripts/search.py references/tile-budget.json --ledger trials.jsonl
```

Omit --ledger for the first proposal. The program prints proposed transitions without editing files or running the experiment. Save the emitted JSON lines in order. For each run, append records with the same grid digest and cell. Set phase to dispatched when the job starts, then evaluated with its actual cost and evidence path, then verified with a boolean passed and a check reference. Only a verified passing run can be promoted. Each line describes one transition. Keep incomplete runs visible.

The next proposal changes one axis of the lowest-cost promoted setting. Empty output means there is no untried neighbor of that choice, or the initial trial is still open. Review pending jobs, noise and budget limits before expanding bounds. Treat a wider grid as a new experiment and keep the earlier ledger.
