# Multiple-choice questions with distractor rationale

**Use it for:** MCQs that test understanding, not recall, with plausible wrong options and an explanation for each.
**Works with:** any chat assistant. For a reusable version, see the [`mcq-generator` skill](../../skills/mcq-generator/SKILL.md).

## Prompt

```text
Write {{n}} multiple-choice questions on "{{topic}}" for {{cohort}}, based ONLY on the material below.
<material>
{{paste notes, a chapter section or slides text}}
</material>

Requirements:
- Mix of Bloom's levels: {{e.g. 30% Remember/Understand, 50% Apply/Analyse, 20% Evaluate}}. Label each question's level.
- Four options (A-D), exactly one correct. Use "all of the above" and "none of the above" never.
- Each distractor must reflect a specific, common misconception; state which one.
- Options of similar length and grammatical form; avoid giving away the answer through wording.
- Application questions should use a short scenario with an Indian business context.
Output for each question: stem, options, correct answer, why it is correct, why each distractor is wrong, Bloom's level.
Finish with a one-line answer key.
```

## Fill in

| Placeholder | Example |
|---|---|
| `{{n}}` | 10 |
| `{{topic}}` | Measures of central tendency and dispersion |
| `{{cohort}}` | BBA second-year students |

## Check the output

- **Solve every question yourself** before using it. Check that exactly one option is correct.
- Delete any question whose answer depends on information not in your material.
- Look for clues: the longest option being correct, or grammatical mismatches between stem and options.

## Variations

- "Rewrite questions 3 and 7 at a higher Bloom's level."
- "Create a parallel version of the same quiz with different numbers for a second section."
