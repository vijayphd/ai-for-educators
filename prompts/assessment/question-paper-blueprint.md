# Question paper with a blueprint

**Use it for:** an end-semester or internal question paper that covers the syllabus evenly and matches the required Bloom's distribution.
**Works with:** any chat assistant. For a reusable version, see the [`question-paper-setter` skill](../../skills/question-paper-setter/SKILL.md).

## Prompt

```text
Set a question paper for {{course}}, {{exam type}}, maximum marks {{marks}}, duration {{hours}} hours.
Pattern required by the university:
{{e.g. Part A: 10 x 2 marks, answer all; Part B: 5 x 13 marks, either/or; Part C: 1 x 15 marks case study}}
Units and topics:
{{paste syllabus units}}
Course outcomes:
{{paste COs}}
Required Bloom's distribution: {{e.g. K1-K2 30%, K3-K4 50%, K5-K6 20%}}.

First produce a BLUEPRINT table: Question no. | Unit | CO | Bloom's level | Marks.
Check and state: marks per unit, marks per CO, and the Bloom's percentages achieved.
Only then write the questions. In either/or pairs, both options must be at the same level and difficulty.
Finish with a short answer scheme for each question (key points and mark split).
```

## Fill in

| Placeholder | Example |
|---|---|
| `{{course}}` | Decision Science |
| exam type | end-semester examination, MBA semester 2 |
| pattern | from your university's regulations |

## Check the output

- Recount the blueprint totals yourself.
- Solve every numerical problem. Make sure numbers are realistic and the answer is unambiguous.
- Check for overlap with previous years' papers if your university forbids repeats.

## Variations

- "Create a second, equivalent set (Set B) with the same blueprint."
