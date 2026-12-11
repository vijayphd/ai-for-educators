# Multiple-choice questions with distractor rationale

**Use it for:** MCQs that test understanding, not recall, with plausible wrong options and an explanation for each.
**Works with:** any chat assistant. For a reusable version, see the [`mcq-generator` skill](../../skills/mcq-generator/SKILL.md).

## Prompt

```text
Help me write multiple-choice questions that test understanding, not recall.

Before you start, ask me for the following in one short numbered list. Suggest a default where you can, so I can reply "ok". Skip anything I have already told you or attached.
- topic and class
- the teaching material (notes, chapter section or slides)
- number of questions
- Bloom's mix (default 30% remember/understand, 50% apply/analyse, 20% evaluate)
If something is still unclear and would change the result, ask once more. Otherwise go ahead and state your assumptions.

- Four options, exactly one correct, similar in length and grammar. No "all of the above" or "none of the above".
- Each wrong option reflects a real student misconception. Name it.
- Application questions use a short Indian business scenario.
- Use only my material. If you need something outside it, tell me.
For each question give: stem, options, answer, why it is right, why the others are wrong, Bloom's level. End with a one-line answer key.

Before you show me, solve every question yourself and fix any with more than one defensible answer.
```

## Have ready

The material the questions should come from.

## Check the output

- **Solve every question yourself** before using it. Check that exactly one option is correct.
- Delete any question whose answer depends on information not in your material.
- Look for clues: the longest option being correct, or grammatical mismatches between stem and options.

## Variations

- "Rewrite questions 3 and 7 at a higher Bloom's level."
- "Create a parallel version of the same quiz with different numbers for a second section."
