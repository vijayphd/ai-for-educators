# Tighten an abstract

**Use it for:** making an abstract clear, complete and within the word limit without changing its claims.
**Works with:** any chat assistant.

## Prompt

```text
Edit this abstract for {{journal or conference}}, limit {{word_limit}} words, structure {{e.g. Purpose / Design / Findings / Originality, or unstructured}}.
<abstract>
{{paste}}
</abstract>

Rules:
- Do not add any finding, number or claim that is not in my text.
- Keep my key terms and construct names exactly.
- Each section must answer its question in plain language; cut background to one sentence.
- Report the main result with its direction and, if I gave them, effect sizes.
Return: the revised abstract, its word count, and a list of what you cut or changed and why.
```

## Fill in

| Placeholder | Example |
|---|---|
| journal | Emerald structured abstract format |
| `{{word_limit}}` | 250 |

## Check the output

- Compare old and new versions line by line for changes in meaning, especially hedging ("may", "is associated with") turning into causal claims.
- Recount the words.
