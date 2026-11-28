# Response to reviewers

**Use it for:** drafting a clear, courteous, point-by-point response letter after a revise-and-resubmit decision.
**Works with:** any chat assistant. For a reusable version, see the [`reviewer-response` skill](../../skills/reviewer-response/SKILL.md).

## Prompt

```text
Help me draft a response to reviewers for my manuscript "{{title}}".
Reviewer comments:
<comments>
{{paste all comments, numbered as R1.1, R1.2, R2.1 ...}}
</comments>
What I have changed or decided for each comment:
<changes>
{{for each comment ID: what you changed and where (page/section), or why you respectfully disagree}}
</changes>

Write the response letter:
- Short opening thanking the editor and reviewers.
- For each comment: the comment in italics, then "Response:", then what was done, with page and section references.
- Where I disagree, acknowledge the point, give the reason with evidence, and offer a partial change if possible.
- Do not claim any change I have not listed. If my notes for a comment are missing, write [AUTHOR TO COMPLETE].
Tone: professional and appreciative, never defensive. No flattery beyond one thank-you per reviewer.
```

## Fill in

| Placeholder | Example |
|---|---|
| comments | copied from the decision letter |
| changes | your own notes per comment |

## Check the output

- **Every response must match a real change in the manuscript.** Check page numbers at the end.
- Read the letter as the reviewer would: is any response evasive?
