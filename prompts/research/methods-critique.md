# Critique a methods section before a reviewer does

**Use it for:** finding weaknesses in a quantitative methods section (sampling, measures, common method bias, analysis) while there is still time to fix them.
**Works with:** any chat assistant.

## Prompt

```text
You are a methods reviewer for a {{journal tier, e.g. ABDC A-ranked}} management journal.
Here is my methods section:
<methods>
{{paste}}
</methods>

Review it against this checklist and quote my text for each issue:
1. Sampling: frame, method, response rate, non-response bias check, power or sample-size justification.
2. Measures: source of each scale, adaptations, back-translation if applicable, reverse-coded items.
3. Common method bias: procedural remedies and statistical tests used; are they adequate?
4. Measurement model: reliability (alpha, CR), convergent (AVE) and discriminant validity (HTMT), fit indices with cut-offs and sources.
5. Structural analysis: estimator, handling of non-normality, bootstrapping for indirect effects, controls and why.
6. Reporting: anything a reader needs to replicate the study that is missing.
For each issue: severity (major/minor), why a reviewer would care, and a concrete fix.
End with the single most important change.
```

## Fill in

| Placeholder | Example |
|---|---|
| journal tier | Scopus Q1 HR journal |
| methods | your draft methods section |

## Check the output

- Check any cut-off the assistant cites against the original source (for example, Hu & Bentler, 1999 for fit indices; Henseler et al., 2015 for HTMT). Sources are listed in [awesome-management-research](https://github.com/vijayphd/awesome-management-research).
- A worked example of every analysis step is in [sem-in-r](https://github.com/vijayphd/sem-in-r).
