# Synthesise papers you have read

**Use it for:** turning your own notes or abstracts from a set of papers into a structured synthesis: themes, agreements, contradictions and gaps.
**Works with:** any chat assistant. Works only with papers **you provide**; it is not a literature search.

## Prompt

```text
Below are abstracts and my notes for {{n}} papers on {{topic}}. Each starts with an ID in square brackets.
<papers>
[P1] Author (Year). Title. Abstract... My notes...
[P2] ...
</papers>

Using ONLY these papers:
1. A synthesis matrix: Paper ID | Context (country, sector, sample) | Method | Key constructs | Main finding.
2. Three to five themes. For each, which papers support it, and where they disagree and why that might be (sample, measures, context).
3. Gaps: what is under-studied (for example, Indian context, SMEs, longitudinal designs, a missing moderator). Tie each gap to the papers that reveal it.
Cite paper IDs for every claim. If something is not in the papers, say "not covered" instead of filling in from general knowledge.
```

## Fill in

| Placeholder | Example |
|---|---|
| `{{topic}}` | performance pressure and unethical pro-organisational behaviour |
| papers | 10-25 abstracts with your reading notes |

## Check the output

- **Every claim must trace to a paper ID**, and every ID's content must match the original paper. Spot-check against the PDFs.
- Never cite a paper you have not read because a summary mentioned it.
- Use the synthesis to structure your own writing; do not paste it into a thesis.

## Variations

- "Group the papers by theoretical lens (for example, social exchange, conservation of resources) instead of by finding."
