# Critique a methods section before a reviewer does

**Use it for:** finding weaknesses in a quantitative methods section (sampling, measures, common method bias, analysis) while there is still time to fix them.
**Works with:** any chat assistant.

## Prompt

```text
Act as a journal methods reviewer and find weaknesses in my quantitative methods section while I can still fix them.

Before you start, ask me for the following in one short numbered list. Suggest a default where you can, so I can reply "ok". Skip anything I have already told you or attached.
- the methods section
- target journal and its ranking
- whether data collection is finished
If something is still unclear and would change the result, ask once more. Otherwise go ahead and state your assumptions.

Check and quote my text for each issue:
1. Sampling: frame, method, response rate, non-response bias, sample-size justification.
2. Measures: scale sources, adaptations, translation, reverse-coded items.
3. Common method bias: remedies and tests.
4. Measurement model: alpha, CR, AVE, HTMT, fit indices with cut-offs and sources.
5. Structural analysis: estimator, non-normality, bootstrapped indirect effects, controls.
6. Anything missing that a reader needs to replicate the study.
For each issue give severity (major or minor), why a reviewer would care and a concrete fix. End with the most important change.

Mark any cut-off or source you are not certain of with [verify].
```

## Have ready

Your methods section and the journal you are aiming at.

## Check the output

- Check any cut-off the assistant cites against the original source (for example, Hu & Bentler, 1999 for fit indices; Henseler et al., 2015 for HTMT). Sources are listed in [awesome-management-research](https://github.com/vijayphd/awesome-management-research).
- A worked example of every analysis step is in [sem-in-r](https://github.com/vijayphd/sem-in-r).
