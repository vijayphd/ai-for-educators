# Analytic rubric

**Use it for:** a clear, fair rubric for an assignment, project, presentation or case analysis.
**Works with:** any chat assistant. For a reusable version, see the [`rubric-builder` skill](../../skills/rubric-builder/SKILL.md).

## Prompt

```text
Help me build an analytic rubric that two markers would apply the same way.

Before you start, ask me for the following in one short numbered list. Suggest a default where you can, so I can reply "ok". Skip anything I have already told you or attached.
- the assignment brief
- course outcomes it assesses
- total marks
- class level
If something is still unclear and would change the result, ask once more. Otherwise go ahead and state your assumptions.

- 4 to 6 criteria, each tied to an outcome, weighted by importance and adding up to the total.
- Four levels: Excellent, Good, Developing, Inadequate, each with a mark range.
- Descriptors must be observable ("identifies at least three stakeholders and explains each one's interest"), not vague ("good analysis").
Give the rubric as a table, then a short note for students on how to use it, then a list of what is not assessed.

Before you show me, check the weights add up and neighbouring levels are clearly different.
```

## Have ready

The assignment brief and total marks.

## Check the output

- Weights add up to the total.
- Try marking two real (anonymised) scripts with it, or ask a colleague to. If you disagree often, tighten the descriptors.
- Remove criteria that reward length or formatting more than thinking, unless that is the point.

## Variations

- "Turn this rubric into a single-point rubric for formative feedback."
- "Write a student-friendly checklist version of this rubric."
