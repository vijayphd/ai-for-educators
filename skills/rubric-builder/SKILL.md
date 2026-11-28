---
name: rubric-builder
description: Builds analytic rubrics for assignments, projects, presentations, case analyses and theses, with weighted criteria tied to course outcomes and observable descriptors at each performance level. Use when a teacher asks for a rubric, marking scheme, grading criteria or assessment matrix, or wants to make marking more consistent across evaluators.
license: CC-BY-4.0
metadata:
  author: Dr. Vijayakumar P
  version: "1.0"
---

# Rubric builder

Create a rubric that two different markers would apply the same way.

## Gather inputs first

1. The **assignment brief** (ask for it; do not guess the task).
2. The **course outcomes** it assesses.
3. **Total marks** and any required number of levels (default 4: Excellent, Good, Developing, Inadequate).
4. Whether the rubric is for **grading** (summative) or **feedback** (formative).

## Steps

1. Identify 4 to 6 criteria. Each criterion must map to at least one outcome; drop criteria that map to none.
2. Assign weights by importance to the outcomes. Weights must sum exactly to the total marks.
3. For each criterion, write descriptors for every level that are:
   - **observable** (what can be seen in the work), not judgements ("good", "adequate");
   - **distinct** from the neighbouring level by a clear threshold (number, presence or absence, quality of reasoning);
   - **parallel** across levels (the same aspects described at each level).
4. Give a mark range for each level within each criterion.
5. List what the rubric does **not** assess (for example, length, formatting) so students know where to put effort.

## Output format

1. A Markdown table: Criterion (weight, linked CO) | Excellent | Good | Developing | Inadequate.
2. A short note for students on how the rubric will be used.
3. A "not assessed" list.
4. For formative use, a single-point rubric version (criterion, the "meets expectation" descriptor, columns for "concerns" and "evidence of exceeding").

## Quality checks before finishing

- Weights add up to the total.
- No descriptor uses vague words alone: good, adequate, appropriate, satisfactory, poor.
- A descriptor at one level is not merely the level above with "not" added.
- Suggest the teacher calibrate by marking two anonymised samples with a colleague.
