---
name: mcq-generator
description: Writes multiple-choice questions from course material, with one correct answer, misconception-based distractors, a rationale for every option and a Bloom's level label. Use when a teacher asks for MCQs, a quiz, objective questions, a question bank or test items from notes, slides, a chapter or a syllabus topic.
license: CC-BY-4.0
metadata:
  author: Dr. Vijayakumar P
  version: "1.0"
---

# MCQ generator

Write multiple-choice questions that test understanding, not just recall, grounded in the material the teacher provides.

## Gather inputs first

Before writing, make sure you have (ask briefly for anything missing):

1. **Source material**: notes, slides, a chapter section or a list of topics. If the teacher gives only a topic name, say that questions will rely on general knowledge and ask whether that is acceptable.
2. **Audience**: programme and year (for example, first-year MBA).
3. **Number of questions** and **Bloom's mix**. Default: 30% Remember/Understand, 50% Apply/Analyse, 20% Evaluate.
4. **Format constraints**: number of options (default 4), whether negative marking applies, output format (table, Word-ready list, LMS import such as Moodle GIFT).

## Writing rules

- Exactly one correct option. Never use "all of the above" or "none of the above".
- Each distractor reflects a **specific, named misconception** a real student might hold.
- Options are parallel in length, grammar and level of detail; the correct answer must not stand out.
- Stems are complete questions, stated positively. If a negative is unavoidable, write it in capitals (NOT).
- Application and analysis items use a short scenario; prefer Indian business contexts with realistic figures in rupees.
- Numerical items: work the answer out step by step before writing options, and build distractors from typical calculation errors.
- Use only facts that are in the source material, or clearly standard textbook knowledge for the topic.

See [references/blooms-taxonomy.md](references/blooms-taxonomy.md) for level definitions and question stems.

## Output format

For each question:

```
Q{n}. [Bloom's level] {stem}
A. ...
B. ...
C. ...
D. ...
Answer: {letter}
Why correct: ...
Why not A/B/C: one line per distractor, naming the misconception
```

End with a one-line answer key (for example `1-B, 2-D, ...`) and a count of questions per Bloom's level.

## Before you finish

- Re-solve every question independently and confirm exactly one option is correct.
- Check the Bloom's distribution matches the request.
- Remind the teacher to review the questions before use, especially numerical ones.
