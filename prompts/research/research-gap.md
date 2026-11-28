# Sharpen a research gap and research questions

**Use it for:** stress-testing a proposed research gap and turning it into precise research questions and hypotheses.
**Works with:** any chat assistant.

## Prompt

```text
Act as a demanding but fair doctoral committee member in {{field}}.
My proposed study:
- Gap I see: {{gap}}
- Why it matters: {{importance}}
- Planned design: {{design, sample, context}}
- Key papers I build on: {{3-8 citations with one-line summaries}}

1. Classify the gap (population, context, methodological, theoretical, empirical contradiction) and judge how convincing it is as stated.
2. List the three objections a reviewer would most likely raise.
3. Rewrite the gap statement in two or three sentences that answer those objections.
4. Propose 2-4 research questions and, where appropriate, testable hypotheses with direction, each tied to a theory.
5. Name the constructs I must measure, and flag any where I should check for established scales.
Do not invent citations. If a point needs literature support, write [find support] instead.
```

## Fill in

| Placeholder | Example |
|---|---|
| `{{field}}` | organisational behaviour |
| gap | "Few studies examine performance pressure in Indian IT firms" |

## Check the output

- A gap is not just "not studied in India". Make sure the rewritten version says why the context changes the theory or the answer.
- Find real citations for every [find support]; see [awesome-management-research](https://github.com/vijayphd/awesome-management-research) for scale sources.
