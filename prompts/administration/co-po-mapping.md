# CO-PO mapping and attainment notes for OBE files

**Use it for:** a first draft of the course outcome to programme outcome (CO-PO) mapping matrix, with a justification for each mapping, for NBA, NAAC or internal OBE documentation.
**Works with:** any chat assistant. For a reusable version, see the [`co-po-mapper` skill](../../skills/co-po-mapper/SKILL.md).

## Prompt

```text
Help me prepare CO-PO mapping for {{course}} in the {{programme}} programme.
Course outcomes:
{{paste COs with Bloom's levels}}
Programme outcomes (exactly as defined by my institution):
{{paste POs, and PSOs if any}}
Syllabus summary and assessment pattern:
{{paste}}

1. Produce a CO-PO matrix using 3 = strong, 2 = moderate, 1 = slight, "-" = no correlation.
2. For EVERY non-empty cell, give a one-line justification that names the syllabus content or assessment that creates the link. If you cannot justify a mapping from what I gave you, leave the cell empty.
3. Avoid over-mapping: a typical course maps strongly to only a few POs.
4. Add a row with the average strength for each PO.
5. List any PO that this course claims to address but has no assessment evidence for.
Follow the scale above unless my institution's rules (below) say otherwise:
{{paste institution rules, if any}}
```

## Fill in

| Placeholder | Example |
|---|---|
| `{{course}}` | HR Analytics |
| `{{programme}}` | MBA |
| POs | copy from your SAR or programme handbook; do not let the assistant invent them |

## Check the output

- **Every 3 must be defensible to an expert committee.** Over-mapping is the most common audit finding.
- PO text must be your institution's official wording.
- Attainment calculations (direct and indirect methods, target levels) follow your institution's approved rules; do not let the assistant choose thresholds.
