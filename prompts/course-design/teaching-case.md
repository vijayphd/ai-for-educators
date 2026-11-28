# Teaching case with an Indian setting

**Use it for:** a short, realistic teaching case with a decision point, exhibits and discussion questions.
**Works with:** any chat assistant. Longer outputs work best with models that have large context windows.

## Prompt

```text
Write an original teaching case of about {{word_count}} words for {{course}} on the concept of {{concept}}.

Setting: a fictional {{industry}} company in {{city/state}}, India. Do NOT use real company names or real people.
Protagonist: a manager facing a decision with a deadline.
Structure:
1. Opening paragraph: the decision, who must make it, and by when.
2. Company and industry background (fictional but plausible, with realistic Indian figures in ₹ lakh or crore).
3. The problem in detail, with at least two reasonable options and the trade-offs between them.
4. Two exhibits as tables (for example, sales by region, survey results, cost comparison) with numbers that are internally consistent.
5. End without revealing what the protagonist chose.
Then, separately:
- 5 discussion questions moving from understanding to recommendation.
- A teaching note: learning objectives, a suggested 75-minute board plan, and an analysis of each option using the exhibits.
```

## Fill in

| Placeholder | Example |
|---|---|
| `{{course}}` | Compensation Management |
| `{{concept}}` | internal equity versus market competitiveness |
| `{{industry}}`, `{{city/state}}` | mid-sized IT services firm, Coimbatore |
| `{{word_count}}` | 1,500 |

## Check the output

- **Recompute every number in the exhibits.** Generated tables often have totals or percentages that do not add up.
- Make sure no real company, brand or person slipped in.
- Check that both options are genuinely defensible; a case with an obvious answer does not generate discussion.

## Variations

- "Rewrite the case at a simpler reading level for undergraduate students."
- "Add a data file (CSV) consistent with Exhibit 2 so students can analyse it."
