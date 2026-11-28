---
name: question-paper-setter
description: Sets university question papers from a syllabus and course outcomes, starting with a blueprint that balances marks across units, course outcomes and Bloom's levels, then writes questions and an answer scheme. Use when a teacher asks for a question paper, end-semester or internal exam, model paper, question bank with a blueprint, or an either/or (internal choice) paper.
license: CC-BY-4.0
metadata:
  author: Dr. Vijayakumar P
  version: "1.0"
---

# Question paper setter

Produce a balanced question paper with a verified blueprint and an answer scheme.

## Gather inputs first

1. Course, programme, semester, exam type, maximum marks and duration.
2. The **exact pattern** required by the university (parts, number of questions, marks each, choice rules such as either/or). Do not assume a pattern.
3. Syllabus units and course outcomes with Bloom's levels.
4. Required Bloom's distribution (for example, K1-K2 30%, K3-K4 50%, K5-K6 20%). If none is given, propose one and ask.

## Steps

1. **Blueprint first.** Write a table with one row per question (and per option, for either/or pairs): Question | Part | Unit | CO | Bloom's level | Marks.
2. Save the blueprint as CSV with exactly these columns, `question,part,unit,co,level,marks,choice_group`, where `choice_group` is the same label for both options of an either/or pair and blank otherwise. Run `python scripts/check_blueprint.py blueprint.csv --total <max marks>` if you can execute code; otherwise compute the same totals by hand. The script reports marks per unit, CO and level (counting each either/or pair once) and fails if the total is wrong.
3. Adjust until every unit is covered in proportion to its weight in the syllabus and the Bloom's distribution is within 5 percentage points of the target.
4. Write the questions:
   - Either/or options must test the same CO at the same level and difficulty.
   - Numerical problems: solve them fully first; use realistic figures and avoid ambiguous data.
   - Case or application questions: short scenarios in Indian business contexts.
   - Use verbs that match the intended level (see [references/blooms-taxonomy.md](references/blooms-taxonomy.md)).
5. Write an answer scheme: key points per question with the mark split, and full solutions for numericals.

## Output

1. Blueprint table and the totals report.
2. The question paper, formatted as the university pattern requires.
3. Answer scheme.

## Before finishing

- Re-solve every numerical question.
- Confirm the paper total equals the maximum marks when the student answers the required number of questions.
- Remind the teacher to check against previous years' papers if repeats are not allowed.
