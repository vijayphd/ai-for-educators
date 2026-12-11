# CO-PO mapping and attainment notes for OBE files

**Use it for:** a first draft of the course outcome to programme outcome (CO-PO) mapping matrix, with a justification for each mapping, for NBA, NAAC or internal OBE documentation.
**Works with:** any chat assistant. For a reusable version, see the [`co-po-mapper` skill](../../skills/co-po-mapper/SKILL.md).

## Prompt

```text
Help me draft CO-PO mapping for outcome-based education documentation.

Before you start, ask me for the following in one short numbered list. Suggest a default where you can, so I can reply "ok". Skip anything I have already told you or attached.
- course and programme
- course outcomes with Bloom's levels
- programme outcomes (and PSOs) exactly as my institution words them
- syllabus summary and assessment pattern
- institution rules on the mapping scale (default 3 strong, 2 moderate, 1 slight, - none)
If something is still unclear and would change the result, ask once more. Otherwise go ahead and state your assumptions.

- Never invent or reword programme outcomes.
- Produce the matrix with a one-line justification for every non-empty cell, naming the syllabus content or assessment behind it. If you cannot justify a cell, leave it empty.
- Avoid over-mapping. Add the average for each PO.
- List any PO the course claims but never assesses.
```

## Have ready

Official CO and PO wording, the syllabus and the assessment pattern.

## Check the output

- **Every 3 must be defensible to an expert committee.** Over-mapping is the most common audit finding.
- PO text must be your institution's official wording.
- Attainment calculations (direct and indirect methods, target levels) follow your institution's approved rules; do not let the assistant choose thresholds.
