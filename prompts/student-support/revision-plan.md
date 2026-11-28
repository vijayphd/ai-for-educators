# Exam revision plan (for students)

**Use it for:** a realistic day-by-day revision plan that prioritises weak topics and includes active recall and past papers.
**Works with:** any chat assistant; students can use it themselves.

## Prompt

```text
Make me a revision plan.
- Exams: {{list subjects with dates}}
- Today: {{date}}. Hours I can study per day: {{hours}} (weekdays) and {{hours}} (weekends).
- For each subject, my confidence per unit from 1 (weak) to 5 (strong): {{list}}
- Past question papers available: {{yes/no, which years}}

Rules:
- More time for weak units and for subjects with earlier exams.
- Use active recall and practice questions, not just re-reading. Include at least one timed past paper per subject.
- Build in one buffer slot every three days and a lighter day before each exam.
Output a table by date: time block | subject | unit | activity. Then five rules for using the plan.
```

## Fill in

| Placeholder | Example |
|---|---|
| exams | Business Statistics 12 March, Marketing 15 March |

## Check the output

- Adjust the plan after the first two days; first plans are usually too ambitious.
