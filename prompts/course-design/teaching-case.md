# Teaching case with an Indian setting

**Use it for:** a short, realistic teaching case with a decision point, exhibits and discussion questions.
**Works with:** any chat assistant. Longer outputs work best with models that have large context windows.

## Prompt

```text
Help me write an original teaching case with a decision point, set in India.

Before you start, ask me for the following in one short numbered list. Suggest a default where you can, so I can reply "ok". Skip anything I have already told you or attached.
- course and the concept the case should teach
- industry and city or state
- level of students
- length in words (default 1,500)
If something is still unclear and would change the result, ask once more. Otherwise go ahead and state your assumptions.

Use a fictional company and fictional people, never real ones.
1. Open with the decision, who must make it and by when.
2. Give company and industry background with realistic figures in ₹ lakh or crore.
3. Set out the problem with at least two reasonable options and their trade-offs.
4. Add two exhibits as tables with internally consistent numbers.
5. End without revealing the choice.
Then, separately: 5 discussion questions moving from understanding to recommendation, and a teaching note with learning objectives, a 75-minute board plan and an analysis of each option using the exhibits.

Before you show me, recompute every total and percentage in the exhibits.
```

## Have ready

The concept you want taught, and an industry and place.

## Check the output

- **Recompute every number in the exhibits.** Generated tables often have totals or percentages that do not add up.
- Make sure no real company, brand or person slipped in.
- Check that both options are genuinely defensible; a case with an obvious answer does not generate discussion.

## Variations

- "Rewrite the case at a simpler reading level for undergraduate students."
- "Add a data file (CSV) consistent with Exhibit 2 so students can analyse it."
