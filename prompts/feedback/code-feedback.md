# Feedback on student code (R or Python)

**Use it for:** reviewing analytics assignments written in R or Python: correctness, clarity and statistical choices.
**Works with:** any chat assistant; best with ones that can run code.

## Prompt

```text
Review this {{language}} code submitted for the assignment below. The student is a {{cohort}} learner.
<assignment>
{{assignment brief}}
</assignment>
<code>
{{paste code}}
</code>

Report in four parts:
1. Does it answer the question? Point out any step that would produce a wrong or misleading result (for example, wrong test for the data type, leakage between train and test, misread coefficient).
2. Statistical or analytical judgement: choices that are defensible but could be better, with the reason.
3. Code clarity: naming, repetition, comments. Maximum three points.
4. One thing the student did well.
Quote line numbers or code snippets. Do not rewrite the whole solution; show at most one short corrected snippet per issue.
```

## Fill in

| Placeholder | Example |
|---|---|
| `{{language}}` | Python (pandas, statsmodels) |
| assignment | "Test whether overtime is associated with attrition and report the effect size" |

## Check the output

- Run the code yourself if the assistant cannot; confirm any claimed error actually occurs.
- Separate genuine errors from style preferences when grading.
