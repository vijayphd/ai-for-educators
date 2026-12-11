# Feedback on student code (R or Python)

**Use it for:** reviewing analytics assignments written in R or Python: correctness, clarity and statistical choices.
**Works with:** any chat assistant; best with ones that can run code.

## Prompt

```text
Help me give feedback on a student's R or Python analytics code.

Before you start, ask me for the following in one short numbered list. Suggest a default where you can, so I can reply "ok". Skip anything I have already told you or attached.
- the assignment brief
- the code
- the student's level
- the data or its column names, if available
If something is still unclear and would change the result, ask once more. Otherwise go ahead and state your assumptions.

Report in four parts:
1. Does it answer the question? Point out any step that gives a wrong or misleading result (wrong test, leakage between train and test, misread coefficient).
2. Analytical judgement: defensible choices that could be better, with reasons.
3. Code clarity: at most three points.
4. One thing the student did well.
Quote line numbers or snippets. Do not rewrite the solution; at most one short corrected snippet per issue.

Run the code if you can. If you cannot, say which claimed errors I should confirm.
```

## Have ready

The assignment brief and the student's code, without their name.

## Check the output

- Run the code yourself if the assistant cannot; confirm any claimed error actually occurs.
- Separate genuine errors from style preferences when grading.
