# Review a questionnaire before piloting

**Use it for:** catching problems in survey items (double-barrelled questions, leading wording, jargon, response-scale issues) before data collection.
**Works with:** any chat assistant.

## Prompt

```text
Review this questionnaire for a survey of {{respondents}} in {{language/context}}.
<questionnaire>
{{paste items with their response scales}}
</questionnaire>

For each item, flag any of: double-barrelled, leading or loaded, ambiguous term, jargon for this audience, negative or double-negative wording, social desirability risk, response scale mismatch.
For each flagged item: quote it, name the problem, and suggest a revision that keeps the construct.
Then comment on: questionnaire length and likely completion time, order effects, placement of demographic questions, and attention-check items.
If items come from a published validated scale, say so and recommend NOT rewording them; suggest a note on adaptation instead.
```

## Fill in

| Placeholder | Example |
|---|---|
| respondents | frontline bank employees in Tamil Nadu |
| language/context | English, with a Tamil version planned |

## Check the output

- Validated scales should be used as published or adapted transparently, then translated and back-translated.
- Always pilot with real respondents; no review replaces a pilot.
