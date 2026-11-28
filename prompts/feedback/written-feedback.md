# Feedback on student writing against a rubric

**Use it for:** first-draft feedback on an essay, report or case analysis that you then review and personalise.
**Works with:** any chat assistant. **Remove names, roll numbers and any other identifying details before pasting student work.** Check your institution's policy on using AI tools with student work.

## Prompt

```text
You are helping me give feedback to a {{cohort}} student. I will review and edit everything you write before the student sees it.

Rubric:
<rubric>
{{paste rubric}}
</rubric>
Student submission (anonymised):
<submission>
{{paste text}}
</submission>

Write feedback in this structure:
1. Two specific strengths, each quoting or pointing to the exact part of the submission.
2. The two or three most important improvements, in priority order. For each: what the issue is, why it matters for the rubric criterion, and one concrete next step.
3. A provisional level for each rubric criterion with a one-line reason. Mark it PROVISIONAL.
Tone: direct, encouraging, addressed to the student as "you". No more than 250 words for parts 1 and 2.
Do not rewrite the student's work for them.
```

## Fill in

| Placeholder | Example |
|---|---|
| `{{cohort}}` | second-year MBA |
| rubric | your assignment rubric (see [rubric builder](../assessment/rubric-builder.md)) |

## Check the output

- **The grade is yours.** Treat the provisional levels as a second opinion only.
- Check that quoted strengths actually appear in the submission.
- Add one personal line; students can tell when feedback is generic.

## Variations

- "Rewrite this feedback as a feed-forward checklist for the student's next assignment."
