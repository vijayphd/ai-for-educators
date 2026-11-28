# Course outline from a syllabus

**Use it for:** turning a university syllabus (often just unit titles and topics) into a session-by-session course plan with outcomes, activities and readings.
**Works with:** any chat assistant (Claude, ChatGPT, Gemini, Copilot).

## Prompt

```text
You are an experienced curriculum designer for {{programme}} students in India.

Here is the official syllabus for the course "{{course_title}}":
<syllabus>
{{paste the syllabus units and topics}}
</syllabus>

Constraints:
- {{number_of_sessions}} sessions of {{session_length}} minutes each.
- Students: {{describe the cohort: background, class size, prior courses}}.
- Assessment already fixed by the university: {{e.g. 40% internal, 60% end-semester exam}}.

Produce a course plan as a table with one row per session and these columns:
Session | Unit | Topic | Learning outcome (one measurable verb from Bloom's taxonomy) | Teaching method | In-class activity | Pre-reading.

Rules:
1. Cover every syllabus topic; list any topic you could not fit at the end.
2. Spread higher-order outcomes (analyse, evaluate, create) across the course, not only at the end.
3. Use Indian cases or data where a real example helps; name the company or source so I can check it.
4. Suggest readings only if you are confident they exist; mark any you are unsure of with [verify].
After the table, list three places where the course could use a live dataset or tool.
```

## Fill in

| Placeholder | Example |
|---|---|
| `{{programme}}` | first-year MBA |
| `{{course_title}}` | Business Analytics |
| `{{number_of_sessions}}`, `{{session_length}}` | 30, 60 |
| cohort | 60 students, mixed engineering and commerce backgrounds, no programming |

## Check the output

- Every syllabus topic appears, and the session count is right.
- Outcomes use observable verbs ("calculate", "compare", "recommend"), not "understand" or "know".
- Readings marked [verify] (and any you do not recognise) are checked before they go into the course file.
- The pacing is realistic for your students; assistants tend to overpack sessions.

## Variations

- Ask for a version for a **one-week intensive** or an **executive** cohort.
- Add a column for **CO mapping** and use it with [CO-PO mapping](../administration/co-po-mapping.md).
