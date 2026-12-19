<div align="center">

# AI for Educators

**A prompt library, ready-to-install agent skills and practical guides for teachers and researchers who want to use AI well: to save time on routine work and spend it on teaching.**

Course design · Assessment · Feedback · Research writing · OBE documentation · Responsible use

[![check](https://github.com/vijayphd/ai-for-educators/actions/workflows/check.yml/badge.svg)](https://github.com/vijayphd/ai-for-educators/actions/workflows/check.yml)
[![Prompts](https://img.shields.io/badge/prompts-23-2b4c7e.svg)](#prompt-library)
[![Skills](https://img.shields.io/badge/agent%20skills-6-e08e45.svg)](#agent-skills)
[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-lightgrey.svg)](LICENSE)

</div>

Written by a management professor for colleagues in higher education, with the Indian context in mind: semester systems, outcome-based education (OBE) and NBA/NAAC documentation, large classes, and research supervision. Every prompt works with any chat assistant (Claude, ChatGPT, Gemini, Copilot) and says what to check before you use the output.

## What's inside

| | What it is | Start here |
|---|---|---|
| **Prompt library** | 23 copy-paste prompts that ask you for what they need, each with a "check the output" list | [Prompt library](#prompt-library) |
| **Agent skills** | 6 reusable skills in the open [Agent Skills](https://agentskills.io) format, for Claude and other agents that support it | [Agent skills](#agent-skills) |
| **Guides** | Responsible use, course AI policies, disclosure in publications, assessment design | [Guides](#guides) |

## How to use a prompt

1. Open a prompt and copy the text inside the box.
2. Paste it into your assistant as it is. There is nothing to fill in.
3. Answer its questions, and attach files (syllabus, notes, draft) where it asks. Reply "ok" to accept its suggestions, then say what to change if the result is not right.
4. Go through **Check the output** before you use anything. Assistants are fluent, not infallible.

**Never paste personal data** (student names, roll numbers, marks, contact details, identifiable survey responses) into a general-purpose AI tool. Anonymise first. See [responsible use](guides/responsible-use.md).

## Prompt library

### Course design

| Prompt | Use it for |
|---|---|
| [Course outline from a syllabus](prompts/course-design/course-outline.md) | Turning a university syllabus (often just unit titles and topics) into a session-by-session course plan with outcomes, activities and readings. |
| [Course outcomes with Bloom's taxonomy](prompts/course-design/learning-outcomes.md) | Writing or repairing course outcomes (COs) so they are measurable and cover the right cognitive levels. |
| [Lesson plan for one session](prompts/course-design/lesson-plan.md) | A detailed, minute-by-minute plan for one class, with an active-learning activity and an exit check. |
| [Teaching case with an Indian setting](prompts/course-design/teaching-case.md) | A short, realistic teaching case with a decision point, exhibits and discussion questions. |

### Assessment

| Prompt | Use it for |
|---|---|
| [Redesign an assignment for the age of AI](prompts/assessment/ai-resilient-assignment.md) | Reworking an existing assignment so that it still measures learning when students have access to AI assistants. |
| [Multiple-choice questions with distractor rationale](prompts/assessment/mcq-generator.md) | MCQs that test understanding, not recall, with plausible wrong options and an explanation for each. |
| [Question paper with a blueprint](prompts/assessment/question-paper-blueprint.md) | An end-semester or internal question paper that covers the syllabus evenly and matches the required Bloom's distribution. |
| [Analytic rubric](prompts/assessment/rubric-builder.md) | A clear, fair rubric for an assignment, project, presentation or case analysis. |
| [Viva and oral-defence questions](prompts/assessment/viva-questions.md) | Preparing questions for a project viva, internship presentation or thesis defence that check whether the student understands their own work. |

### Feedback

| Prompt | Use it for |
|---|---|
| [Feedback on student code (R or Python)](prompts/feedback/code-feedback.md) | Reviewing analytics assignments written in R or Python: correctness, clarity and statistical choices. |
| [Peer-review coach for students](prompts/feedback/peer-review-coach.md) | Teaching students to give useful peer feedback, by having them improve their own draft comments. |
| [Feedback on student writing against a rubric](prompts/feedback/written-feedback.md) | First-draft feedback on an essay, report or case analysis that you then review and personalise. |

### Research

| Prompt | Use it for |
|---|---|
| [Tighten an abstract](prompts/research/abstract-polish.md) | Making an abstract clear, complete and within the word limit without changing its claims. |
| [Synthesise papers you have read](prompts/research/literature-synthesis.md) | Turning your own notes or abstracts from a set of papers into a structured synthesis: themes, agreements, contradictions and gaps. |
| [Critique a methods section before a reviewer does](prompts/research/methods-critique.md) | Finding weaknesses in a quantitative methods section (sampling, measures, common method bias, analysis) while there is still time to fix them. |
| [Review a questionnaire before piloting](prompts/research/questionnaire-review.md) | Catching problems in survey items (double-barrelled questions, leading wording, jargon, response-scale issues) before data collection. |
| [Sharpen a research gap and research questions](prompts/research/research-gap.md) | Stress-testing a proposed research gap and turning it into precise research questions and hypotheses. |
| [Response to reviewers](prompts/research/reviewer-response.md) | Drafting a clear, courteous, point-by-point response letter after a revise-and-resubmit decision. |

### Administration and OBE

| Prompt | Use it for |
|---|---|
| [CO-PO mapping and attainment notes for OBE files](prompts/administration/co-po-mapping.md) | A first draft of the course outcome to programme outcome (CO-PO) mapping matrix, with a justification for each mapping, for NBA, NAAC or internal OBE documentation. |
| [Recommendation letter from your own notes](prompts/administration/recommendation-letter.md) | A first draft of a recommendation letter for a student applying for a job, internship, PhD or scholarship. |

### For students

| Prompt | Use it for |
|---|---|
| [Explain a concept three ways](prompts/student-support/concept-explainer.md) | A clear explanation of a difficult concept at three levels, with an Indian business example and a self-check, for students or for your own lecture preparation. |
| [Exam revision plan (for students)](prompts/student-support/revision-plan.md) | A realistic day-by-day revision plan that prioritises weak topics and includes active recall and past papers. |
| [Socratic tutor (for students)](prompts/student-support/socratic-tutor.md) | A study assistant that guides students to the answer with questions instead of giving it away. Share this prompt with students. |

## Agent skills

Skills package a task's instructions, checks and helper files so an AI agent can do it consistently, every time, without you pasting a long prompt. They follow the open [Agent Skills specification](https://agentskills.io/specification).

| Skill | What it does |
|---|---|
| [`case-study-writer`](skills/case-study-writer/SKILL.md) | Writes original teaching cases for management courses set in fictional Indian organisations, with a decision point, internally consistent data exhibits, discussion questions and a teaching note. |
| [`co-po-mapper`](skills/co-po-mapper/SKILL.md) | Drafts course outcome (CO) to programme outcome (PO and PSO) mapping matrices with a written justification for every mapped cell, for outcome-based education documentation such as NBA SAR, NAAC criteria and course files in Indian higher education. |
| [`mcq-generator`](skills/mcq-generator/SKILL.md) | Writes multiple-choice questions from course material, with one correct answer, misconception-based distractors, a rationale for every option and a Bloom's level label. |
| [`question-paper-setter`](skills/question-paper-setter/SKILL.md) | Sets university question papers from a syllabus and course outcomes, starting with a blueprint that balances marks across units, course outcomes and Bloom's levels, then writes questions and an answer scheme. |
| [`reviewer-response`](skills/reviewer-response/SKILL.md) | Drafts point-by-point response letters to journal reviewers and editors after a revise-and-resubmit or major or minor revision decision, using only the changes the author reports. |
| [`rubric-builder`](skills/rubric-builder/SKILL.md) | Builds analytic rubrics for assignments, projects, presentations, case analyses and theses, with weighted criteria tied to course outcomes and observable descriptors at each performance level. |

### Install a skill

**Claude apps (web and desktop):** download the skill folder, compress it as a ZIP, then in Claude go to **Customize → Skills**, choose **+ → Create skill → Upload a skill**, and select the ZIP. Code execution must be enabled in your settings. See Anthropic's [guide to using skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) for the current steps.

**Claude Code:** copy the folder into your personal skills directory, or into `.claude/skills/` inside a project:

```bash
git clone https://github.com/vijayphd/ai-for-educators.git
mkdir -p ~/.claude/skills
cp -r ai-for-educators/skills/rubric-builder ~/.claude/skills/
```

Then just ask, for example, "build a rubric for this assignment", and the skill loads when relevant. See the [Claude Code skills documentation](https://code.claude.com/docs/en/skills).

**Other agents:** any tool that supports the Agent Skills format can load these folders as they are.

## Guides

- [Using AI responsibly in teaching and research](guides/responsible-use.md): five rules and a checklist.
- [Course AI policy template](guides/ai-course-policy.md): three ready-to-paste policies, from "not permitted" to "expected and assessed", plus a student AI-use statement.
- [Disclosing AI use in research and publications](guides/ai-disclosure.md): what to disclose, where, and templates.
- [Designing assessment when students use AI](guides/assessment-with-ai.md): six strategies with the effort each needs.

## Principles behind this library

- **The teacher stays in charge.** Prompts produce drafts and second opinions, never final grades or unverified facts.
- **Grounded in your material.** Prompts ask the assistant to work from what you give it, and to flag what it is unsure of.
- **Built-in checks.** Every prompt ends with what to verify, because that is where AI use goes wrong.
- **Tool-neutral.** No prompt depends on one vendor.

## Related

- [analytics-labs](https://github.com/vijayphd/analytics-labs): 26 hands-on analytics labs in Python and R for your courses
- [awesome-management-research](https://github.com/vijayphd/awesome-management-research): curated methods, scales, data sources and journal checks
- Free open textbooks at [yuvijen.com](https://yuvijen.com)

## Contributing

Have a prompt that saves you time every week? Please [open an issue](https://github.com/vijayphd/ai-for-educators/issues) or a pull request. New prompts should follow the existing format (title, **Use it for**, a `text` prompt block that asks for its inputs instead of using placeholders, **Have ready**, **Check the output**); `python scripts/check.py` validates the structure.

## License

Prompts, skills and guides are licensed under [CC BY 4.0](LICENSE): use and adapt them freely, including in your institution's training material, with attribution.

---

<sub>Made by [Dr. Vijayakumar P](https://vijayphd.com) · Ph.D. (Management), MBA, UGC JRF · free open textbooks at [yuvijen.com](https://yuvijen.com) · [YouTube](https://www.youtube.com/@profvijayphd) · [LinkedIn](https://www.linkedin.com/in/vijaymbaphd)</sub>
