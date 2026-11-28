# Course outcomes with Bloom's taxonomy

**Use it for:** writing or repairing course outcomes (COs) so they are measurable and cover the right cognitive levels.
**Works with:** any chat assistant.

## Prompt

```text
Act as an outcome-based education (OBE) reviewer.

Course: {{course_title}} for {{programme}}.
Current course outcomes:
{{paste existing COs, or "none yet"}}
Syllabus units:
{{paste unit titles}}

Task:
1. Rewrite or write 5 to 6 course outcomes. Each must start with "Students will be able to", use ONE measurable action verb, name the content, and where useful a condition or standard.
2. Tag each with its Bloom's level (K1 Remember to K6 Create) and the units it covers.
3. Make sure at least two outcomes are at K4 or above.
4. Show a table: CO | Statement | Bloom's level | Units | How it could be assessed.
5. Below the table, explain each change you made to the original outcomes in one line.
Avoid vague verbs: understand, know, learn, appreciate, be aware of.
```

## Fill in

| Placeholder | Example |
|---|---|
| `{{course_title}}` | Performance Management |
| `{{programme}}` | MBA (HR specialisation), semester 3 |
| existing COs | "CO1: Understand the concept of performance management..." |

## Check the output

- One verb per outcome. Two verbs usually means two outcomes.
- The assessment column is realistic for your course; if an outcome cannot be assessed, rewrite it.
- The Bloom's levels match your university's terminology (some use K1-K6, some use L1-L6).

## Variations

- Paste a question paper and ask which COs it actually assesses, and at which levels.
