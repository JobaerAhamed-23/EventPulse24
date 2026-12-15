# Scoring and HTML report

## Evidence dimensions

Rate each assessed dimension 0–4 based on demonstrated reasoning:

- **0 — No evidence / materially unsafe:** no usable explanation, or a serious misconception remains after a neutral follow-up.
- **1 — Emerging:** recognizes terms but cannot explain application; needs substantial prompting.
- **2 — Developing:** partly sound application, with a notable gap or weak evidence.
- **3 — Capable:** sound explanation and practical application with relevant trade-offs.
- **4 — Strong:** clear, independent, transferable reasoning; identifies limits, uncertainty, and evidence.

Record dimensions as `not assessed` rather than zero when no response was given. A lucky quiz choice without reasoning can earn at most 1 for that item. A self-correction after feedback should be noted as coached evidence, not independent mastery.

### Dimensions and weighting

Foundation mode:

- Intent and acceptance criteria: 20%
- Context and decomposition: 20%
- Human judgment and risk boundaries: 20%
- Verification and feedback loops: 25%
- Quality gates, shared domain, and reflection: 15%

AWS mode:

- Foundations: 50% (use the foundation groups above)
- AWS lifecycle and phase purpose: 15%
- Ideation/Inception and human approval: 15%
- Unit generation and Construction feedback: 15%
- Operation and release learning: 5%

SpecsMD mode:

- Foundations: 50%
- SpecsMD roles and artifacts: 15%
- Intent-to-work traceability and work-unit breakdown: 15%
- Agent/chat vs terminal/tool distinction and verification: 15%
- Operations and human decision boundaries: 5%

Score each dimension from the evidence mapped to it. Calculate weighted mean across dimensions that have evidence, then multiply by 2.5 and round to one decimal for a score out of 10. Disclose coverage: assessed weight / total weight. If less than half of the blueprint's weighted scope has evidence, label the numeric result **provisional** and use a conservative estimate; state the limited coverage prominently. Do not present a score as precise measurement.

### Readiness marks

- **Ready:** 8.0–10.0, at least 70% weighted coverage, and no core dimension below 2.
- **Semi-ready:** 5.0–7.9, or a higher score with insufficient coverage / any core dimension below 2.
- **Needs practice:** below 5.0, or a critical unresolved misconception that could undermine safe and accountable use.

When less than 50% coverage is assessed, the mark must be `Semi-ready (provisional)` unless clear critical evidence warrants `Needs practice (provisional)`. Never issue `Ready` from a short or quiz-only assessment.

## Required report content

Create a readable, self-contained HTML report with accessible semantic headings and responsive styling. Include:

1. Title, participant's full name and employee ID as provided, experience, technology stack, optional project description, assessment mode, date, estimated elapsed duration, and note that it is formative rather than certification. Preserve the participant's wording for intake details; if any is unavailable, label it not provided.
2. Overall readiness score `/10`, readiness mark, provisional/confidence note, and weighted coverage.
3. Number of attempted questions. Also list unanswered items separately; attempted means a response was provided.
4. Dimension score table showing weight, evidence rating, and brief evidence rationale; identify dimensions not assessed.
5. Every question asked and each answer provided verbatim. Include follow-ups as their own entries, feedback/gap note, and unanswered questions clearly labelled. Do not omit quiz items.
6. Feedback and gap analysis grounded in recorded answers.
7. Prioritized improvement areas with practical actions or exercises.
8. Summary and recommendation, including suitable next learning/practice steps and any human oversight needed.

Escape participant content before placing it into HTML. Keep answer text unaltered aside from safe HTML encoding. Inline all CSS. Avoid external fonts, scripts, trackers, or network requests. Use a print stylesheet. If a participant gave no role/name, omit the field rather than inventing it.

