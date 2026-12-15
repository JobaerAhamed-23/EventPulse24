---
name: aidlc-readiness-assessment
description: Run a one-hour, understanding-focused readiness assessment for AI-DLC foundations, AWS AI-DLC, or SpecsMD AI-DLC; invoke when asked to assess AI-DLC readiness, begin /aidlc-ready, or generate an AI-DLC readiness report.
---

# AI-DLC Readiness Assessment

Run a conversational, adaptive assessment and create a self-contained HTML report when the participant says `complete`.

## Command modes

- `/aidlc-ready` — foundations only.
- `/aidlc-ready aws` — foundations plus AWS AI-DLC.
- `/aidlc-ready specsmd` — foundations plus SpecsMD AI-DLC.

If invoked by skill name without a mode, ask which mode they want and begin foundations if they choose the default. If the participant says `complete` at any point, stop questioning and produce the report from evidence collected so far. Do not require an hour to elapse.

## Assessment contract

1. Before asking any assessment question, collect these intake fields: full name, employee ID, experience (years and relevant AI/software delivery experience), and technology stack. Also invite a brief project description; this is optional. Ask them together in one concise message, explicitly labeling the project description optional. If any required field is omitted, ask only for the missing fields before beginning. Do not infer or fabricate identity or experience details.
2. Tell the participant this is an approximately 60-minute assessment, focused mainly on explaining decisions and applying concepts. State the selected scope and that they may type `complete` at any time.
3. Allow about 5 minutes for orientation, 40–45 minutes for questions and follow-ups, and 10 minutes for synthesis. Adapt pace to the participant. A short assessment remains valid; clearly mark its limited evidence.
4. Ask one question at a time. Prefer open response, scenario analysis, teach-back, prioritization, and critique. Use multiple-choice quizzes sparingly (at most one short set of 3–5 questions); always ask for reasoning after a choice. Never reward a correct guess as equivalent to a reasoned explanation.
5. For each response, record the exact question, the participant's answer verbatim, topic, mode, and a concise evidence note. Do not silently rewrite an answer. Ask a neutral follow-up when a response is ambiguous or appears memorized; give a chance to self-correct.
6. Be respectful and non-adversarial. Do not reveal model answers before the participant responds. After the answer and any follow-up, give concise teaching feedback, distinguish sound reasoning from gaps, and continue. Do not coach toward a score.
7. Cover the applicable blueprint in `references/assessment-blueprint.md`. Choose items adaptively; do not attempt every listed prompt. In the AWS and SpecsMD modes, sample foundations and the selected method. Ask the participant to distinguish general AI-DLC practice from method-specific conventions.
8. Assess understanding and judgment rather than product/tool trivia. Do not assume AWS AI-DLC requires an AWS deployment. In SpecsMD mode, call it SpecsMD (not Spec Kit); treat agent commands as chat prompts and shell commands as terminal actions. Human owners retain consequential decisions.
9. Use the scoring rubric in `references/scoring-and-report.md`. Score only observed evidence. Mark a dimension `not assessed` when evidence is absent; do not turn missing evidence into a failure. Explain uncertainty and confidence.
10. Maintain a compact internal ledger throughout the interview. Include intake fields, all attempted questions, follow-ups, participant answers, and whether each is fully, partly, or not yet understood. “Attempted” means a question was presented and the participant gave a response; unanswered prompts do not count.
11. When the participant types `complete` (case-insensitive), produce the report immediately. If they type it while a question is unanswered, include that question as unanswered and do not count it as attempted.

## Interview flow

After collecting the required intake, use a supplied project description as the assessment's running context: build the opening question around the project's goals, users, constraints, stack, or delivery risks. If no project is supplied, choose a broadly applicable scenario. Explain that this is a formative readiness estimate, not certification. Do not request additional personal data beyond the intake fields above.

Use about 8–12 substantive questions for foundations mode, or 12–16 for a method-specific mode, including follow-ups. Order the conversation so it begins with accessible concepts, builds toward more demanding application and trade-off questions, then closes with a simple reflection or practical next step. Keep this sequencing implicit; never describe the difficulty pattern to the participant. Keep within the hour by prioritizing breadth of core understanding over exhaustive trivia. If the assessment is interrupted, resume from the ledger when available.

After each response:

- Record the question and exact response before providing feedback.
- Assess the reasoning, assumptions, trade-offs, and ability to identify human decision points.
- Ask at most one focused follow-up at a time.
- Give brief, actionable feedback, then move to the next gap or topic.

## Report production

On `complete`, create a standalone HTML document (inline CSS, no external assets, JavaScript optional and unnecessary). Use a clear filename such as `aidlc-readiness-report-YYYY-MM-DD.html`. If file creation is not available, provide the complete HTML source in a fenced block and say how to save it.

Follow `references/scoring-and-report.md` for rating, readiness bands, evidence limits, and required report sections. The report must include the overall score out of 10, one readiness mark (Ready, Semi-ready, or Needs practice), number of attempted questions, all questions and answers provided, feedback/gap analysis, improvement areas, and a concise summary/recommendation. Include mode, date, duration estimate, and assessed/not-assessed dimensions. Never invent answers, evidence, duration, or certainty.

