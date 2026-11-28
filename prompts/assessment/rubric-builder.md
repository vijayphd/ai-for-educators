# Analytic rubric

**Use it for:** a clear, fair rubric for an assignment, project, presentation or case analysis.
**Works with:** any chat assistant. For a reusable version, see the [`rubric-builder` skill](../../skills/rubric-builder/SKILL.md).

## Prompt

```text
Create an analytic rubric for this assignment:
<assignment>
{{paste the assignment brief}}
</assignment>
Course outcomes it assesses: {{list COs}}.
Total marks: {{marks}}.

Requirements:
- 4 to 6 criteria, each tied to an outcome. Weight criteria by importance; weights must add up to {{marks}}.
- 4 performance levels: Excellent, Good, Developing, Inadequate, with a mark range for each.
- Descriptors must be observable and specific ("identifies at least three stakeholders and explains each one's interest"), not vague ("good analysis").
- Each level's descriptor must differ from the next in a way a second marker could agree on.
Output as a table, then a short "how to use this rubric" note for students, then a list of what is NOT assessed.
```

## Fill in

| Placeholder | Example |
|---|---|
| assignment brief | "Analyse attrition data for a firm of your choice and recommend three retention actions" |
| `{{marks}}` | 20 |

## Check the output

- Weights add up to the total.
- Try marking two real (anonymised) scripts with it, or ask a colleague to. If you disagree often, tighten the descriptors.
- Remove criteria that reward length or formatting more than thinking, unless that is the point.

## Variations

- "Turn this rubric into a single-point rubric for formative feedback."
- "Write a student-friendly checklist version of this rubric."
