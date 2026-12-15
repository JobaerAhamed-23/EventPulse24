# EventPulse24 — Viva Preparation Guide

> **What this is:** a single document to revise before your viva. It covers
> **AI-DLC**, **BMAD**, **SPECsmd / FIRE**, the **SDLC / DDL / terminology** the examiner
> is likely to ask about, and — critically — **exactly where each concept lives in
> your EventPulse24 repository**, with file paths you can open and quote.
>
> **How to use it:** Section 0 is the one-minute answer. Sections 1–4 are the deep
> material. Section 5 is the terminology table. Section 6 is the file-path map.
> Section 7 is the likely-question bank. Section 8 is your "what I'd do differently".
>
> **Every fact in this document was read out of your repo, not invented.** If an examiner
> asks "prove it", the path is right there.

---

## 0. The one-minute answer (memorise this verbatim)

> **EventPulse24** is an event-discovery and conflict-awareness platform. Your events live in
> two worlds that never meet: a personal calendar, and public feeds of concerts, meetups and
> programmes. Nothing could answer the only question that matters — *does this clash with
> something I already care about?*
>
> I built it as a **Django modular monolith** (API runtime + worker runtime) with a
> **Next.js** frontend, on **PostgreSQL 18 + pgvector**, using **ports-and-adapters** at every
> external edge.
>
> I ran it with **AI-DLC**, using **BMAD** for the thinking half and **SPECsmd / FIRE** for the
> building half:
>
> - **BMAD** → brainstorming, three strategy passes, product brief, **PRD** (60 FRs, 45 in MVP),
>   **architecture spine** (21 ADs), **UX** (two spines + 42 mockups).
> - **SPECsmd / FIRE** → **23 intents → 251 work items → 57 runs**, each run producing a plan,
>   a test report, a review report and a walkthrough — all in the repo.
> - **Traceability** → a matrix scoring all 45 MVP FRs against design, architecture and
>   **running code at file:line resolution**.
>
> The number I'm proudest of isn't the feature count — it's that **39 mutations were injected
> into the test suite and 39 were caught**, because a green suite only proves the code does
> what it does; it doesn't prove the tests notice when it stops.

---

## 1. AI-DLC — what it is and how you actually applied it

### 1.1 What AI-DLC means

**AI-DLC = AI Development Life Cycle.** The idea: an AI agent can write code quickly, but
code written without a specification is code nobody can defend. So the *specification and
gates* become the bottleneck, not the typing. The lifecycle shifts effort **to the front**:

```
Traditional SDLC:  Plan → Code → Test → Review → Ship
AI-DLC:            Specify → Gate → Generate → Verify → Ship
                             ↑                      ↑
                    human approves          human verifies
```

**The one-line thesis you should say out loud:**

> *"AI didn't make me a faster typist. It became the thing that read every document back to
> me — PRD against architecture against mockups against the running code — and refused to let
> me call something done because I remembered deciding it."*

This is verbatim from your own `presentation/ai-dlc-journey.html`. Use it.

### 1.2 Your seven AI-DLC phases, and where each one landed

Your presentation defines seven phases. Each left an **artifact in the repository** — that is
what makes it AI-DLC rather than "I used an AI chatbot".

| Phase | What happened | Artifact (open this) |
|---|---|---|
| **01 Intent** | Picked the problem: two event worlds that never meet | `presentation/ai-dlc-journey.html` §01 |
| **02 Inception** | Brainstorming + 3 strategy passes, each reconciled back into the brief | `_bmad-output/brainstorming/`, `innovation-strategy-2026-08-19.md`, `blue-ocean-strategy-2026-08-19.md`, `design-thinking-2026-08-19.md` |
| **03 Requirements** | PRD that argues with itself: 60 FRs, 45 MVP, numbered amendments A-1…A-25 | `_bmad-output/planning-artifacts/prds/prd-EventPulse24-2026-08-19/prd.md` |
| **04 Design** | 42 mockups each self-tagged to its FR; two design spines | `.../ux-designs/ux-EventPulse24-2026-08-23/` |
| **05 Architecture** | A spine with 21 ADs, enforced by 21 import contracts in CI | `.../architecture/architecture-EventPulse24-2026-09-04/ARCHITECTURE-SPINE.md` |
| **06 Construction** | 23 intents → 57 runs → one work item at a time | `.specs-fire/intents/`, `.specs-fire/runs/` |
| **07 Testing** | 12,048 tests; 39 mutations injected, 39 caught | `backend/tests/`, `frontend/tests/`, `frontend/e2e/` |

### 1.3 The three things AI-DLC actually taught you (your own findings)

These are the highest-value viva answers because they are **reflective**, not descriptive.

**Lesson 1 — "A rule you can't check is a rule that gets broken."**
You wrote DESIGN.md and EXPERIENCE.md before a single mockup existed. Then one audit of one
landing page came back with **30 issues**, and most were *enforcement failures* — the rule
existed in the spine, but the mockup didn't honour it. "Ration the glow" never said what must
**not** glow, so every new mockup re-interpreted it, and every re-interpretation was
defensible.
→ **Fix:** 30 issues became **9 checkable rules** (+3 lines in DESIGN.md, +6 in EXPERIENCE.md),
each runnable as a pre-commit checklist. `frontend/tests/contrast.test.ts` and
`frontend/tests/architecture.test.ts` enforce them.

**Lesson 2 — "Green is a claim, not a fact."**
Everything ran on recorded fixtures, so CI was perfectly green. Then you pointed Browse at a
**real Eventbrite Dhaka feed** — and it broke. The feed writes the city two ways ("Dhaka" and
"ঢাকা"), which the domain keyed as two separate cities. **Half of Dhaka's events were
invisible under a heading that named Dhaka.**
→ The obvious fix (normalise the spelling on ingest) would have **dropped events entirely**,
because venue matching fingerprints the feed's own spelling. It had to be reconciled on the
**read side**.
→ *"Fixtures prove the code; only the world proves the product."*

**Lesson 3 — "A suite that cannot fail is decoration."**
Every work item had to survive **deliberate sabotage**. The survivors found real blindness:
- a precedence rule (cancelled beats sold-out) that lived **only in a comment**, because no
  test had ever rendered a card with both facts at once → **1 comment → 6 tests**
- a test asserting `exists()` after the call — true whether or not the code did anything
- a test that **hung** instead of failing, holding the test DB open for 30 minutes
- conflict-restoring code proven to restore nothing — deleted, not kept

→ At HEAD: **39 mutations, 39 caught, 0 survived.** Probe:
`.specs-fire/runs/run-eventpulse24-057/mutation/mutation_probe.py`

**Lesson 4 — "Write the guarantee, not the feature."**
You asked for a city picker and got a dropdown. You wrote *"the stored city is never silently
rewritten"* and got **11 work items and a 422**. This is the single most useful sentence for
an examiner, because it shows you understand what an AI agent actually needs from a human:
**a falsifiable invariant, not a ticket.**

**Lesson 5 — "AI amplifies the rigour you already have — including its absence."**
Given a vague prompt it produces plausible work fast, which is exactly how a rule ends up
living in a comment and a test ends up unable to fail.

---

## 2. BMAD — the thinking half

### 2.1 What BMAD is

**BMAD = Breakthrough Method for Agile AI-Driven Development.** It is a *ceremony-based*
methodology for AI-assisted development: a fixed chain of artefacts, each produced by a
named agent persona, each reviewed before the next begins.

**Your install:** BMAD **v6.11.0**, 2026-08-18, at `_bmad/`.
Config: `_bmad/config.toml` (installer-managed, "treat as read-only") + per-module
`_bmad/{core,bmm,cis,tea,bmb}/config.yaml`. **No `bmad.yaml`** — the format is TOML + YAML.

**Modules you actually have:** `core`, `bmm` (Build *Method* Module), `cis` (Creative
Intelligence Suite), `tea` (Test Architecture), `bmb` (Build Module), `bmad-loop`.

**The 8 agent personas** live in `_bmad/config.toml`. Three of them signed real documents in
your repo:

| Persona | Module | What it produced in your repo |
|---|---|---|
| **Victor** — Disruptive Innovation Oracle | cis | `innovation-strategy-2026-08-19.md` (signed in the doc) |
| **Maya** — Design Thinking Maestro | cis | `design-thinking-2026-08-19.md` (IDEO 5-phase) |
| **Carson** — Brainstorming Specialist | bmm | `_bmad-output/brainstorming/` |

> **Collision to be ready for:** "Maya" is *both* the design-thinking agent persona **and**
> your end-user persona ("Maya, 32 — the Overwhelmed Professional"). If an examiner notices,
> say so yourself — it shows you read your own artifacts.

### 2.2 The BMAD artifact chain, and where each link is

| BMAD stage | Your artifact | Path | Status |
|---|---|---|---|
| Brainstorm | 2 sessions, 119 memlog entries, 8 techniques | `_bmad-output/brainstorming/` | ✅ |
| Product Brief | `brief.md` (282 lines) | `_bmad-output/planning-artifacts/briefs/brief-EventPulse360-2026-08-19/` | ✅ |
| PRD | `prd.md` (1764 lines, 18 sections) | `.../prds/prd-EventPulse24-2026-08-19/` | ✅ |
| PRD Review | validation / structure / prose lenses | same folder, `review-*.md` | ✅ |
| Architecture | `ARCHITECTURE-SPINE.md` (21 ADs) + 4 review lenses | `.../architecture/architecture-EventPulse24-2026-09-04/` | ✅ |
| UX Design | `DESIGN.md` (486) + `EXPERIENCE.md` (1267) + 42 mockups | `.../ux-designs/ux-EventPulse24-2026-08-23/` | ✅ |
| **Epics / Stories** | — | — | ❌ **never run** — see §2.6 |
| Sprint Planning / Dev / Retrospective | replaced by FIRE runs | `.specs-fire/runs/` | ⚠️ different method |

### 2.3 The PRD — your requirements authority

`_bmad-output/planning-artifacts/prds/prd-EventPulse24-2026-08-19/prd.md`

**18 sections.** The ones an examiner will probe:

| § | Section | Why it matters |
|---|---|---|
| §1 | Vision | *"the calm intelligence layer above all event sources"* |
| §2 | Target User | JTBD (UJ-1…UJ-6), personas, non-users |
| §3 | **Glossary** (~30 terms) | **Binding** — downstream must use these words verbatim |
| §4 | Features | **FR-1 … FR-60** (45 MVP, 15 deferred) |
| §5 | Non-Goals | Explicit, with *Locked Product Principles* |
| §6 | MVP Scope | In / Out for months 0–6 |
| §7 | Success Metrics | SM-1…SM-18 + **counter-metrics** + decision gates |
| §8–10 | Open Questions / Assumptions / Constraints | Compliance, privacy, **AI cost**, SLAs, incident response |
| §11 | Cross-Cutting NFRs | Performance, security, reliability, observability, **a11y**, i18n |
| §12–18 | Why Now, Aesthetic & Tone, IA, Monetization, Platform, Risks, Refs | |

**Three PRD mechanisms worth naming out loud:**

1. **The Glossary is a contract.** PRD §3: *"Downstream artifacts (UX, Architecture, Epics,
   Stories) MUST use these terms exactly. Introducing a synonym is a discipline violation."*
   The Architecture Spine repeats it: *"Terminology is not ours to choose."*
   → This is **why** your PRD→Architecture→UX chain is traceable. It's a contract, not a
   convention.

2. **Amendments, not rewrites.** The PRD was amended **A-1 … A-25**, each recorded in the
   frontmatter *and* in every document it touches.
   *Exemplar:* **A-8** lifted FR-32 (Timeline) and FR-33 (Conflicts) from Phase 2 into MVP —
   and the PRD, spine, DESIGN.md, EXPERIENCE.md and the mockups all carry A-8.
   *Exemplar:* **A-23** — the traceability matrix found FR-20, FR-28, FR-49, FR-55 had
   **shipped without a design**, so A-23 added the missing design artifacts *describing what
   was already built* — **without changing a single requirement**, and recorded two as-built
   divergences rather than silently adopting them.
   → *"Requirements changed; they never changed silently."*

3. **Counter-metrics.** SM-C1…SM-C6 — the metrics you must **not** optimise. This is a
   mature PRD move and examiners recognise it.

### 2.4 The strategy passes (BMAD-CIS) — what they actually contributed

Three parallel documents, all 2026-08-19:

| File | Persona | Framework | Contribution to the PRD |
|---|---|---|---|
| `innovation-strategy-2026-08-19.md` | Victor | JTBD + **Force Field Analysis** | 8 unmet jobs; 8 driving vs 8 restraining forces; hypotheses H1–H6 |
| `blue-ocean-strategy-2026-08-19.md` | Kim & Mauborgne | **ERRC grid** | *"Be the anti-Eventbrite — the calm intelligence layer"* |
| `design-thinking-2026-08-19.md` | Maya | IDEO 5-phase | Empathise→Define→Ideate→Prototype→Test; 24 How-Might-We questions |

**The strategic bet, quoted:**
> *"Eventbrite sells tickets; we save time. Meetup builds tribes; we curate experiences.
> Facebook Events sells engagement; we sell calm. Google Calendar stores time; we advise on it."*

**Force Field verdict (this is the strategy that shaped the build):** 8 driving forces
(AI capability explosion = 10/10) vs 8 restraining forces (incumbent distribution moats
= 10/10, cold start = 9/10). Enter through the **lowest-restraining, highest-driving** gap:
**public-event SEO discovery first**, then expand to personal calendar unification as the
defensible moat. → That is why `/browse` and the public event pages shipped early.

**The ERRC grid** — Eliminate ticketing infra, push-notification-as-primary, social feeds,
organizer creation UI. Reduce onboarding steps, notification volume (90% less), manual entry.
Raise trust, relevance precision, context awareness. Create the unified personal+public
timeline, cross-platform continuity, predictive "you'll miss this", group-coordination
intelligence.

### 2.5 The reconcile files — your best evidence that BMAD was used *properly*

This is the part that separates "I ran a tool" from "I applied a method", and it is very
rare in student projects. Four reconcile files sit in the PRD folder:

- `reconcile-innovation.md` (138 lines)
- `reconcile-blue-ocean.md` (102 lines)
- `reconcile-brief.md` (131 lines)
- `reconcile-design-thinking.md` (195 lines)

**Each has the identical structure:** `## 1. Gaps` → `## 2. Conflicts` → `## 3. Hypothesis
Coverage Matrix` → `## 4. Recommended PRD Updates (Advisory — Not Rewriting)` → `## 5.
Summary Verdict`.

**Concrete findings — quote these:**

| Finding | Detail |
|---|---|
| **H2 has no PRD metric** | "MISSING. No novelty-rate or audit metric in PRD §7." → 1/6 fully covered, 4/6 partial, 1/6 missing |
| **10× target disagreement** | Innovation says 100K MAU by M18; PRD SM-10 says **1M** — flagged as "a real disagreement worth flagging" |
| **Pricing softened** | Innovation asserts $4.99; PRD §15.2 downgrades to `[ASSUMPTION: $4.99–$7.99/mo range, open]` |
| **H1 killed by design** | "The PRD has already decided H1 by making it the design — there's no A/B because Pulse Ping is the only path." |
| **Risk row missing** | Blue Ocean's risk table had no "user trust collapse" row → **fixed**: PRD memlog records *"Risk #11 user-trust collapse added"* |

**The viva line:** *"Strategy was reconciled into the PRD — not left as a side document. The
reconcile found a 10× disagreement between my innovation doc and my PRD, and a hypothesis with
no metric. Both fed back in."*

### 2.6 Epics & Stories — the honest gap (answer this well)

**There are no BMAD epics or stories in this repo.** The skill was *installed*
(`.agents/skills/bmad-create-epics-and-stories/`) but **never invoked**.

**Your own traceability matrix says it outright** —
`_bmad-output/planning-artifacts/traceability/TRACEABILITY.md`, § Epic/Story Coverage:
> *"— not yet created. No BMad epics or stories document exists anywhere under
> `_bmad-output/planning-artifacts/`. The closest equivalent is the FIRE work-item set under
> `.specs-fire/intents/*/work-items/`. Each FIRE work item carries its own acceptance criteria
> and is the unit the build actually plans against, so **the intent structure and the PRD's FR
> list are two views of the same requirements** rather than one being a substitute for the
> other."*

**Why it's fine to say:** FIRE's work items *are* stories — but not in the classic
"As a… I want… so that…" form. They are **intent-scoped work items with FR-cited,
design-token-cited, testable checkbox acceptance criteria**, e.g.
`.specs-fire/intents/timeline-and-conflicts/work-items/frontend-timeline.md`:

> - [ ] **Desktop (`md+`)**: a 7-column grid (`layout.timeline.grid`), Mon–Sun, header row of
>   weekday + date in `Text.Meta`, today's column marked with `Indicator.Today`; week
>   navigator `←` / `Today` / `→` above it. The visible week lives in the URL (`?week=`), so
>   reload, back and share keep it.
> - [ ] **Event-blocks**: 2px left stripe (`warm.personal` / `cool.public`) **and** a visible
>   "Personal" / "Public event" label; name and local time; `Indicator.Conflict` (6px amber,
>   `aria-label="Schedule conflict"`) when the API says so.

**And what you'd do differently:** *"I'd run `bmad-create-epics-and-stories` so the
PRD→story traceability is native rather than reconstructed. I had to build the bridge in the
traceability matrix by hand."*

### 2.7 The UX two-spine model — a clean answer if asked about design

| | **DESIGN.md** (486 lines) | **EXPERIENCE.md** (1267 lines) |
|---|---|---|
| Answers | *"What does it look like?"* | *"What does it do and feel like?"* |
| Contains | Brand & Style, Colors, **Token Implementation Contract**, Typography, Layout & Spacing, Elevation, Shapes, **Components**, Do's & Don'ts | Foundation, **IA**, Voice & Tone, Component Patterns, State Patterns, Interaction Primitives, **Accessibility Floor**, **Key Flows 1–6**, Anti-patterns, Responsive, Adaptive Density |
| Vocabulary | `component.card.pulse.digest`, `color.accent.terracotta`, `{spacing.3}` | `Card.PulseDigest`, `Indicator.Conflict`, `Surface.Timeline` |

They cross-reference each other in frontmatter (`references.experience: EXPERIENCE.md`).

**The token contract** is the interesting bit — DESIGN.md § Token Implementation Contract
exists so *"engineering does not reach for a UI library"*. Two rules an examiner will love:

1. **The terracotta rationing rule** — `color.accent.terracotta` (`#FF6A47` dark / `#C4502B`
   light) is the **only** chromatic accent, with exactly **five sanctioned uses**: today
   indicator, primary CTA, verified-source badge, focus ring, and the Pulse Digest's
   *+ Add personal event* quick-add.
2. **A self-caught WCAG failure** — the light ambers were `#B8893D`/`#B8893A` at **2.96:1**
   against `color.surface.paper`, below the 3:1 WCAG 1.4.11 requires and far below the 4.5:1
   of 1.4.3 — and `color.signal.warn` **is** text in seven places, so *every error message in
   the product* was a live text failure. Fixed to `#8A5A1C`. Enforced by
   `frontend/tests/contrast.test.ts`.

**Spine-wins rule (cite this):** from the `timeline-and-conflicts` brief —
> *"DESIGN.md and EXPERIENCE.md govern… where a mockup drifts from the spine, **the spine
> wins** (and the user is asked, as with the quick-add colour)."*

And a real recorded deviation from `digest-ranking-domain.md`:
> *"The deprecated `ranking-algorithm-transparency-desktop.html` says '±0.02'; EXPERIENCE.md's
> ≥0.10 governs under the spines-win rule. **Record the deviation.**"*

### 2.8 The v6-shims — a trap, and the right answer

`_bmad/core/v6-shims/README.md` and `_bmad/bmm/v6-shims/README.md` contain deprecated skill
IDs like `bmad-quick-dev`, `bmad-dev-story`, `bmad-create-prd`.

**Wrong answer:** *"Yes, I used old deprecated skills."*
**Right answer:**
> *"The v6-shims are backward-compatibility forwarders that ship by default with BMAD 6.11 so
> external modules — tea, bmb, loop, gds — that still call the v6 skill IDs keep working.
> Each holds no logic of its own; it forwards to the replacement while pinning the legacy
> output contract. Removal rides the v7 cut, never a 6.x minor. So their presence is not a
> sign I used deprecated skills — the modern skills (`bmad-prd`, `bmad-architecture`,
> `bmad-review`, `bmad-build`, `bmad-deep-recon`) are the ones actually in use."*

Also note: the bmm shim **retains `bmad-create-story` and `bmad-dev-story` in full** — which is
why those skill directories exist in `.agents/skills/` even though no story was ever produced.
That's the mechanical reason for the §2.6 gap.

---

## 3. SPECsmd / FIRE — the building half

### 3.1 What SPECsmd / FIRE is

**FIRE = Fast Intent-Run Engineering** (`.specsmd/fire/README.md`):
> *"A simplified AI-native development methodology."*
> - **Hierarchy:** Intent → Work Item → Run
> - **Checkpoints:** 0–2 (**adaptive** based on complexity)
> - **Agents:** Orchestrator, Planner, Builder

**The three agents and their skills:**

| Agent | Skills | Owns |
|---|---|---|
| **Orchestrator** | `project-init`, `route`, `status` | `state` |
| **Planner** | `intent-capture`, `work-item-decompose`, `design-doc-generate` | `intents`, `work-items`, `state` |
| **Builder** | `run-plan`, `run-execute`, `code-review`, `walkthrough-generate`, `run-status` | `runs`, `state` |

(Ownership map is literal — `.specsmd/fire/memory-bank.yaml` § `ownership`.)

**The three entry points:** `/specsmd-fire` (orchestrator), `/specsmd-fire-planner`,
`/specsmd-fire-builder`.

**The headline contrast with traditional method:** *"Unlike traditional methodologies with
10–26 checkpoints, FIRE uses adaptive checkpoints (0–2) based on work item complexity."*
**That's the whole idea of AI-DLC in one line** — the ceremony scales with risk.

### 3.2 The FIRE phase → step → artifact flow

```
A. INTENT      (Planner, intent-capture)   → brief.md
B. DECOMPOSE   (Planner, work-item-decompose) → work-items/*.md
C. DESIGN      (Planner, design-doc-generate) → *-design.md   [Checkpoint 1 — high complexity only]
D. PLAN RUN    (Builder, run-plan)          → plan.md
E. EXECUTE     (Builder, run-execute)       → code
F. TEST        (run-execute step 6)         → test-report.md
G. REVIEW      (Builder, code-review)       → review-report.md
H. WALKTHROUGH (Builder, walkthrough-generate) → walkthrough.md
```

**Degrees of freedom shrink as you approach code** — a lovely detail to mention:

| Skill | Freedom | Why |
|---|---|---|
| `intent-capture` | **HIGH** | *"creative, exploratory phase. Ask open-ended questions. Don't constrain prematurely."* |
| `work-item-decompose` | **MEDIUM** | Need to make it executable |
| `design-doc-generate` | **LOW** | *"Design doc MUST be approved before implementation"* |
| `code-review` | **LOW auto-fix / MEDIUM suggestions** | Auto-fix only mechanical, non-semantic changes |
| `walkthrough-generate` | **LOW** | Just document what happened |

### 3.3 The three execution modes and their checkpoints

| Mode | Checkpoints | Used when | What it means |
|---|---|---|---|
| **autopilot** | 0 | low complexity | Direct execution, walkthrough generated after |
| **confirm** | 1 | medium | Plan shown → you confirm → execution |
| **validate** | 2 | high | Design doc review → plan confirmation → execution |

**The autonomy-bias matrix** shifts the complexity→mode threshold. Your project's value:
`autonomy_bias: balanced` (`.specs-fire/state.yaml`).

| Raw complexity | autonomous | **balanced** | controlled |
|---|---|---|---|
| low | autopilot | autopilot | confirm |
| medium | autopilot | **confirm** | validate |
| high | confirm | **validate** | validate |

**Your own framing from the presentation:** *"Each item ran in confirm mode (I check every
gate) or validate mode (it proceeds, I check the result) — and **I chose which, per item,
based on how much I understood about it**."*

### 3.4 Run scope — and why yours grew

| Scope | Meaning |
|---|---|
| `single` | One work item per run — most controlled |
| `batch` | Group items by mode, respect dependencies |
| `wide` | Maximum items per run, minimal interruption |

Your runs **001–018 were `single`**; later runs went **`wide`** (up to 15 items in one run).
Your preference is `wide` (`state.yaml`), with history showing 8 `wide`, 2 `single`.

**Critical distinction an examiner may probe:** *"Dependencies Mean Sequential Execution, NOT
Separate Runs."* Dependent items execute **sequentially within the SAME run** — so a run is
not a bag of parallel tasks, it's an ordered chain with gates inside it.

### 3.5 The anatomy of your FIRE artifacts

#### The intent brief — `.specs-fire/intents/timeline-and-conflicts/brief.md`

```yaml
---
id: timeline-and-conflicts
title: Unified Timeline & Conflict Review
status: completed
created: 2026-10-31
completed_at: 2026-10-31T10:27:58.269Z
---
```
Sections: `## Goal` · `## Users` · `## Problem` · `## Success Criteria` · `## Constraints` ·
`## Notes`.

Real content:
> **Goal:** *"Ship the two MVP surfaces Amendment A-8 lifted from Phase 2… the **Unified
> Timeline** at `/timeline` (FR-32) and the **Conflict Review** at `/conflicts` (FR-33)."*
>
> **Problem:** *"Conflicts can be detected but not reviewed. `ConflictPair` rows exist with
> `active`/`resolved`/`cleared_by_state_change`… yet no endpoint lists them."*
>
> **Constraints:** *"**AD-2 / AD-3**: personal and catalog data are joined in the application
> layer, never by a cross-schema query"*, *"**AD-19**: the frontend reaches the API only
> through the generated client; new endpoints go through `make client`."*
>
> **Notes:** *"**Out of scope, later intents:** `/browse`, the `/settings/*` routes…"*

#### The work item — `.specs-fire/intents/timeline-and-conflicts/work-items/conflict-list-api.md`

```yaml
---
id: conflict-list-api
title: The conflict list — every pair, both sides, by name
intent: timeline-and-conflicts
complexity: medium
mode: confirm
status: completed
depends_on: []
created: 2026-10-31
run_id: run-eventpulse24-022
completed_at: 2026-10-31T06:57:19.065Z
---
```
Sections: `## Description` · `## Acceptance Criteria` · `## Technical Notes` · `## Dependencies`.

**The acceptance criteria are test-shaped — each names its own evidence:**
> - *"**A saved side is named by its catalog title**, read through the catalog's published
>   interface in one batched read for the whole list (no per-pair query)…"*
> - *"The query count is bounded and independent of the number of pairs (**a test asserts it**)."*
> - *"Pydantic schemas and the regenerated client (`make client`); no hand-written types
>   (AD-19)."*
> - *"Tests: ownership; both side kinds in both positions of the normalised pair; a deleted
>   saved event; each status; ordering; the query bound."*

**A validate-mode work item** (`saved-public-conflict-resolution.md`, complexity `high`)
justifies *why* it earns a design doc:
> *"This is **high** complexity: it changes a stored enum (a migration and its check
> constraint), it relaxes a deliberate safety rule, and the 'skip' action deletes a user's
> save — so it gets a design doc and Checkpoint 1 before code."*

Its `Technical Notes` are literally **open design questions**:
> *"**New values vs reuse.** Is 'skip public' a new `Resolution` (`skip_public`), or
> `delete_new` interpreted per side kind?"*

#### The design doc (Checkpoint 1 output) — `*-design.md`

Template `.specsmd/fire/agents/planner/skills/design-doc-generate/templates/design.md.hbs`:
Summary / Scope / **Key Decisions** / Data Models Affected / Technical Approach /
Affected Files / Security Considerations / Integration Points / **Risks & Mitigations** /
Implementation Checklist.

Mandate: *"Document DECISIONS with RATIONALE, not just choices."*

#### The run — `.specs-fire/runs/run-eventpulse24-022/`

```
run.md            ← created by init-run.cjs at START
plan.md           ← REQUIRED for ALL modes, BEFORE implementation
test-report.md    ← REQUIRED after tests complete
review-report.md  ← after the test report
walkthrough.md    ← after run END
```

`run.md` sections: `## Scope` · `## Work Items` · `## Current Item` · `## Files Created` ·
`## Files Modified` · `## Decisions` · `## Summary`.

**The Decisions section is exemplary — each entry carries the *why*:**
> *"**The Timeline indicator fires on the overlap, not the span**: The flag rides the day-cell
> (A flag carried on the block would light every day an event spans.)"*
>
> *"**The unreachable guard stays**: The explicit side-kind comparison is left in the code (It
> is a correct statement of the rule…)"*

**Summary block:**
```
- Work items completed: 8
- Files created: 11
- Files modified: 4
- Tests added: 4062
- Coverage: 99.15%
```

#### The test report — the traceability payload

`.specs-fire/runs/run-eventpulse24-022/test-report.md`:
`## Summary` · `## Acceptance Criteria Validation` · `## Tests Written` · `## Test Commands` ·
`## Coverage Details` · `## Issues Found` · `## Gate Results` · `## Ready for Completion`.

**AC → test-function mapping** (this is what closes the loop):
> *"✅ **Returns `{active: [...], resolved: [...]}` for the caller only; anonymous is 401** —
> `test_the_list_holds_only_the_callers_pairs`, `test_another_users_pairs_are_not_in_the_list`,
> `test_an_anonymous_caller_is_refused`, `test_the_endpoint_does_not_reveal_another_users_pairs`."*

**The Gate Results table — your quality bar:**
```
| pytest (full backend suite) | 3946 passed, 1 pre-existing failure |
| Coverage — overall (gate 80%) | 98.69% ✅ |
| Coverage — domain/ (gate 100%) | 100% ✅ |
| ruff check . | ✅ All checks passed |
| ruff format --check . | ✅ 426 files already formatted |
| lint-imports | ✅ 19 contracts kept, 0 broken |
| python manage.py check | ✅ No issues |
| makemigrations --check --dry-run | ✅ No changes detected (no schema change) |
| make client + git diff --exit-code frontend/lib/api/ | ✅ Client regenerated and committed |
```

**Honest triage in `## Issues Found` — quote this, it shows engineering maturity:**
> *"`tests/personalization/test_digest_scheduling.py::test_the_command_composes_only_the_due_users`
> fails | Low | **Pre-existing — not caused by this work item.** … Left alone: fixing an unrelated
> flaky test is not this work item's job."*
>
> *"The side lookup leaked another user's event name | **High — caught by a test** | **Fixed.**"*

#### The review report

Template `.specsmd/fire/agents/builder/skills/code-review/templates/review-report.md.hbs`:
`## Summary` (Category | Auto-Fixed | Applied | Skipped) · `## Files Reviewed` ·
`## Auto-Fixed Issues` (with diffs) · `## Applied Suggestions` (Rationale, Risk Level,
Approved timestamp) · `## Skipped Suggestions` (Reason Skipped) · `## Project Tooling Used` ·
`## Standards Referenced`.

**The auto-fix decision framework** (`references/auto-fix-rules.md`) — this is a great answer
to "how do you stop an AI from silently changing your code?":
```
CAN AUTO-FIX if ALL: mechanical, follows existing pattern, no functional impact,
                     universal best practice, trivially revertible, tests still pass
MUST CONFIRM if ANY: behavioral change, judgment call, security implication,
                     public API, multiple valid approaches, >10 lines, could break dependents
```
Categories reviewed: Code Quality, Security, Architecture, Testing. Rollback protocol: revert
all auto-fixes, move them to CONFIRM, re-run tests.

#### The walkthrough — your closing artifact

Template: `## Summary` · `## Structure Overview` (high-level, **NO CODE**) · `## Architecture` ·
`## Files Changed` · `## Domain Model` · `## Key Implementation Details` · `## Security
Considerations` · `## Performance Considerations` · `## Decisions Made` (Decision | Choice |
Rationale) · `## Deviations from Plan` · `## Dependencies Added` · `## How to Verify` ·
`## Test Coverage` · `## Ready for Review` · `## Developer Notes`.

Mandates: *"Document DECISIONS, not just changes"* · *"Include verification steps"* ·
*"Track DEVIATIONS from plan"* · *"List ALL new dependencies added"* · *"Capture developer
notes — gotchas save future debugging time."*

**Your project convention worth naming:** recent walkthroughs end with a **"Still open, for a
human"** section — separating what code closed from what a *person* must decide (e.g. *"The
Eventbrite template is disabled and waits for a person. Its Terms restrict automated
access…"*).

### 3.6 The state machine discipline — the part that proves it's a *system*

`.specs-fire/state.yaml` (2754 lines) is the single source of truth. **The scripts own it.**
From `.specsmd/fire/agents/builder/agent.md`:
```
NEVER edit `.specs-fire/state.yaml` directly — use scripts
MUST use init-run.cjs to create runs — no mkdir
MUST use complete-run.cjs to finalize — no manual edits
```

| Action | Script | Direct editing |
|---|---|---|
| Initialize run | `node scripts/init-run.cjs` | ❌ FORBIDDEN |
| Complete work item | `node scripts/complete-run.cjs … --complete-item` | ❌ FORBIDDEN |
| Complete run | `node scripts/complete-run.cjs … --complete-run` | ❌ FORBIDDEN |
| Update phase | `update-phase.cjs` (`plan`/`execute`/`test`/`review`) | ❌ FORBIDDEN |
| Update checkpoint | `update-checkpoint.cjs` (`awaiting_approval`/`approved`) | ❌ FORBIDDEN |

**Why it matters:** `init-run.cjs` generates the run ID from the **MAX of `state.yaml` history
AND the filesystem listing** — deterministic, no collisions, no double-run. And resume is
driven by `current_phase`, never by sniffing which files exist:
```
plan (or unset) → Step 3 (Generate Plan)
execute         → Step 5 (Implementation)
test            → Step 6 (Run Tests)
review          → Step 6b (Code Review)
```

**The orchestrator's three hard constraints** (`.specsmd/fire/agents/orchestrator/agent.md`):
```
ALWAYS read state.yaml before routing
NEVER assume project state — verify it
ALWAYS scan file system to discover untracked intents/work-items
```
And the run-plan skill's: *"**FILE SYSTEM IS SOURCE OF TRUTH** — state.yaml may be
incomplete."*

### 3.7 Your FIRE numbers (count them yourself, they're verifiable)

| Metric | Count |
|---|---|
| Intents | **23** (all `status: completed`) |
| Work-item files | **251** (across 23 intents) |
| Design docs | **53** |
| Intent briefs | **23** |
| Runs | **57** (`run-eventpulse24-001` … `-057`), all completed |
| MVP FRs traced | **45** |
| Architecture Decisions | **21** (AD-1…AD-21) |
| PRD Amendments | **28** (A-1…A-28) |
| Mockups | **42** |
| Commits | **294** |
| Tests | **12,048** (9,091 backend + 2,957 frontend) |

### 3.8 The cross-session handoff — AI-DLC's continuity mechanism

`.specs-fire/runs/NEXT-SESSION-HANDOFF.md` — a paste-into-new-context handoff after each major
run: where the project is, the last run's item chain, carry-over decisions to respect, current
code state, commands that matter, the quality bar, and "Still open, for a human".

**This is worth explaining, because it's the answer to "how do you work with an AI agent
across a long project without it forgetting?"** The answer isn't a bigger context window —
it's a **durable handoff artifact plus an append-only memlog**.

---

## 4. Traceability — the thing that proves the two methods agree

### 4.1 The generator

`.agents/skills/doc-trace/SKILL.md` — a **project-local** skill (`disable-model-invocation:
true`; only runs when explicitly invoked).

> *"Confirm the PRD is still the actual source of truth — every requirement it defines is
> traceable into Architecture and into Design, and every change made downstream (or upstream)
> is tagged consistently everywhere it touches. Produce a persisted matrix so this is
> **checkable at a glance**, not something anyone has to hold in their head."*

### 4.2 The three ID namespaces

| Prefix | Meaning | Where defined | Count |
|---|---|---|---|
| **FR-N** | Functional Requirement | `prd.md` → `#### FR-N: Title` | 60 (45 MVP) |
| **AD-N** | Architecture Decision | `ARCHITECTURE-SPINE.md` → `### AD-N — Title [ADOPTED]` | 21 |
| **A-N** | Amendment | Inline at the point of change, in every doc it touches | 28 |
| UJ-N | Jobs To Be Done | `prd.md` §2.1 | 6 |
| SM-N | Success Metric | `prd.md` §7 | 18 + 6 counter-metrics |
| ADR-NNNN | Architecture Decision Record | `docs/adr/ADR-0025.md` | ≥25 |

### 4.3 The matrix — three sections

`_bmad-output/planning-artifacts/traceability/TRACEABILITY.md` (381 lines, regenerated
2026-11-21):

**Section A — PRD ↔ Design Alignment:** 36 FULL · 0 PARTIAL · 2 MISSING · 7 N/A (45 total)
> *"`FULL` = a self-tagged mockup (tier 1) or a named DESIGN.md/EXPERIENCE.md section citing
> the FR (tier 2). `PARTIAL` = inferable by adjacency only."*

**Section B — PRD ↔ Architecture Alignment:** 45 FULL · 0 PARTIAL · 0 MISSING · 0 N/A
> *"**Every MVP FR is named by a Capability Map row.** The map's 15 rows cover all 45 MVP FRs
> between them, and no row names a deferred FR. The Architecture Spine has no gap here."*

**Section C — PRD ↔ Implementation Alignment:** the shipped code, at **file:line** resolution:
```
| FR-1 | 30-Second Onboarding Flow | `backend/apps/ingestion/models.py:537-541` … | PARTIAL |
```
> *"That pass was the first complete Section C — all 45 MVP FRs scored against running code
> rather than 12 scored and 33 left `UNASSESSED`."*

Plus: an **Amendment Ledger** (28 rows: `Amendment | Found in | Consistent?`),
**Deferred / Out-of-MVP FRs** (17 rows), and **Epic/Story Coverage**.

### 4.4 The matrix's honesty — your best "what would you do differently" answer

The 2026-11-21 matrix **supersedes the 2026-11-17 one and retires its own over-scores:**
> *"That version read '0 missing / 0 partial' across all three sections. **A fresh pass does
> not reproduce that**, and the differences are not cosmetic — they are five places where the
> previous matrix scored against *intent* rather than against the code."*

| FR | Was | Now | Why it moved |
|---|---|---|---|
| FR-14 | *(not scored)* | Implementation `PARTIAL` | The LLM extraction path does not exist. Only JSON-LD / RSS / ICS / API parsers run. |
| FR-29 | `FULL` | `PARTIAL` | `AICostRowAdmin` is a per-call row list; FR-29 demands per-MAU TCO with a nine-category breakdown. None of the three exists. |
| FR-53 | `FULL` | `PARTIAL` | Polling ships. **Provider webhooks do not.** |
| FR-24 | `FULL` | `PARTIAL` | "Similar events you've attended" has no surface. |
| FR-55 | `FULL` | `PARTIAL` | The postponed-event-overlaps-another message has no surface. |

And the closing verdict:
> *"**The Implementation is six partials, and five of them are documented absences the code
> itself explains.** … That is the codebase being honest about its own edges, which is a
> different thing from a gap someone forgot."*

### 4.5 The chain, end to end

```
PRD FR-N  →  Architecture AD-N  →  FIRE Intent / Work Item  →  plan.md  →  code
   →  test-report.md  →  TRACEABILITY Section C  →  gaps become the next intent
```

**Proof the loop actually bites (not decoration):** the `traceability-gap-closure` intent
(run 054) exists *because* doc-trace found gaps:
> *"Close every gap the 2026-11-17 `doc-trace` pass found… That pass… found exactly one
> `MISSING` row, two documented shortfalls behind otherwise-`FULL` rows, and two Amendment tags
> that never propagated. **This intent is those five things and nothing else.**"*

Its 12 work items include `ai-cost-dashboard.md` (FR-29), `pulse-ping-control.md` (FR-10),
`fr22-published-formula.md` (FR-22 / A-3→A-25) and `amendment-tag-propagation.md`.

### 4.6 The A-3 → A-25 defect — the single best "find a real bug" story

FR-22's ranking formula was locked by **Amendment A-3**, then superseded by **A-25**, but the
design docs were **never re-stamped**. From the TRACEABILITY Amendment Ledger:
> *"**A real inconsistency, in one place (A-3 → A-25).** … A reader comparing the Settings →
> Privacy ranking table against the PRD is comparing two formulas, and neither doc says which
> is current."*

**Then it was closed** — and *how* it was closed is the impressive part:
`docs/adr/ADR-0025.md` — a full ADR with Status / Date / Amends / Authorises / Supersedes
frontmatter, §1 "What FR-22 published, and what it locks", §2 "What this ADR amends" (a
term-by-term substitution map), §3 "Why the reliability term is not inert at launch",
§4 "What this does to cards already on screen", §5 "The pin", §6 "Consequences (testable)".

**The pin is the killer detail — the weights cannot move without CI failing:**
> *"So there are two ways to move a weight, and **both fail CI**:
> - Move the weight, leave the reference — the number assertion fails.
> - Move the weight, update the reference string — the ADR-file assertion fails, because the
>   new weight is not in §2's table, and **this document has to be edited by a human**."*
>
> `backend/tests/shared/test_constants.py` pins the five weights, their sum, and
> `RANKING_WEIGHTS_AMENDMENT`. `backend/tests/e2e/mutation_probe_contract_e2e.py` carries a
> third leg: it moves a weight and requires the backend suite to go red.

### 4.7 The three binding mechanisms (why the seam between BMAD and FIRE holds)

Not vibes — three contracts:

1. **FR numbering is globally stable and load-bearing.** `FR-32` means the same thing in the
   PRD, in the Architecture Capability Map, in DESIGN.md's component entries, in the FIRE work
   items, and in the test names.
2. **The Glossary is a contract.** PRD §3 forbids synonyms; the spine says *"Terminology is
   not ours to choose."*
3. **Amendments propagate.** A-8 lifted FR-32/FR-33 to MVP — and the PRD, the spine, DESIGN.md,
   EXPERIENCE.md and the mockups all carry A-8 in their headers.

And the formal registry — `.specs-fire/state.yaml` § `workspace.planning_sources`:
```yaml
planning_sources:
  prd: _bmad-output/planning-artifacts/prds/prd-EventPulse24-2026-08-19/
  ux: _bmad-output/planning-artifacts/ux-designs/ux-EventPulse24-2026-08-23/
  architecture: _bmad-output/planning-artifacts/architecture/architecture-EventPulse24-2026-09-04/ARCHITECTURE-SPINE.md
  traceability: _bmad-output/planning-artifacts/traceability/TRACEABILITY.md
```

**This is your one-sentence answer for "how do BMAD and AI-DLC fit together":**
> *"BMAD was the thinking half — strategy, brief, PRD, architecture, UX. SPECsmd/FIRE was the
> building half — decomposing the PRD's FRs into intents and work items and shipping them.
> BMAD's Epics/Stories stage was never run; FIRE's intent briefs and 251 work items filled
> that role, and the traceability matrix was written to prove the seam held."*

---

## 5. Terminology — the glossary the examiner may test

### 5.1 The terms you asked about, explained plainly

| Term | What it actually means | Where it lives in EventPulse24 |
|---|---|---|
| **SDLC** (Software Development Life Cycle) | The classic lifecycle: requirements → design → build → test → deploy → maintain. Waterfall = sequential; Agile = iterative. | Implicitly the *shape* of your whole project. The AI-DLC twist: effort moves to the front (spec + gates). |
| **DDL** (Data Definition Language) | The subset of SQL that **defines** structure, not data. `CREATE TABLE`, `ALTER TABLE`, `CREATE INDEX`, `DROP`. **DDL changes schema; DML changes rows.** | Your Django **migrations** *are* your DDL. `backend/apps/ingestion/migrations/0001_initial.py` … `0017_citycoveragerequest.py`; `backend/apps/personalization/migrations/0001_initial.py` … `0018_*.py`; `backend/apps/identity/migrations/0001_initial.py` … `0009_*.py`; `backend/apps/delivery/migrations/0001_initial.py` … `0008_*.py`. Each `.py` file contains `migrations.CreateModel(...)` / `AddField(...)` / `RunSQL(...)` operations. |
| **DML** (Data Manipulation Language) | `INSERT` / `UPDATE` / `DELETE` / `SELECT` — the rows, not the shape. | Your app code + factories. But note: **your app code never writes directly** — every write goes through a named command (AD-5), e.g. `apps/personalization/services/save_event.py`. |
| **Schema** | In the strict DB sense: a named container of tables inside one database (like a folder). In the loose ORM sense: the shape of a table. | **You use the strict sense, and it's a headline decision.** One Postgres, two schemas: `catalog` (public events) and `personal` (user data). |
| **Schema separation / data wall** | Public and personal data physically in separate schemas, with no foreign keys and no SQL joins across the boundary. | **AD-3.** `backend/config/databases.py` — two `DATABASES` entries, each with `OPTIONS.options = -c search_path=<schema>,public`. Enforced by `eventpulse.E002` (cross-schema relation forbidden) and `eventpulse.E001` (every app routed). |
| **Migration** | A versioned, reversible description of a schema change. | Django migrations, above. CI gate: `makemigrations --check --dry-run` fails if a model changed without a migration. |
| **ORM** (Object-Relational Mapper) | Lets you write Python objects instead of SQL. | Django ORM. Note the spine's rule: *"One entity representation (the model). Vector similarity is raw SQL in any stack, so no second ORM is used."* |
| **N+1 query** | The classic performance bug: 1 query for the list, then 1 more per row. | Explicitly banned — `conflict-list-api.md` AC: *"one batched read for the whole list (**no per-pair query**)"* and *"The query count is bounded and independent of the number of pairs (**a test asserts it**)."* |
| **Foreign Key (FK)** | A column referencing another table's primary key. | Used freely *within* a schema. **Forbidden across the `catalog`/`personal` boundary** (AD-3) — the ORM literally cannot express it. |
| **Transaction** | A group of operations that all succeed or all roll back. | `transaction.atomic(using=PERSONAL)` / `using=CATALOG`. **No transaction spans both schemas** — operations touching both are *"ordered and idempotent, never 'atomic'"*. |
| **ACID** | Atomicity, Consistency, Isolation, Durability. | The reason the schema wall costs you something and the spine names it as an **Accepted cost**. |
| **Idempotency** | Doing the same operation twice has the same effect as doing it once. | **AD-7.** The idempotency key is minted **at row creation**, not at send time — *"so the key survives log scrubbing"*. `test_sweep_two_workers_same_row_sends_once` proves it. |
| **Outbox pattern** | Write the change and the "please process this" message in the **same** transaction, then a separate worker publishes it. Guarantees no lost events. | **AD-17.** `EventStateChange` rows with `propagated_at = NULL`, then `transaction.on_commit(using=CATALOG)` enqueues. `worker` reconciles the outbox every 5th minute. |
| **Ports & Adapters (Hexagonal)** | **Ports** = interfaces the app needs. **Adapters** = implementations of those interfaces. The app depends on the interface, not the technology. | `backend/ports/` (llm.py, email.py, calendar.py, billing.py, fetch.py, embedding.py, blob.py, geo.py, registry.py, throttle.py) and `backend/adapters/` (llm/, email/, calendar/, crawl/, billing/, blob/, geo/, logging/, revalidation/, throttle/). Contract: *"Never import an adapter from an app"* — you go through `ports.registry.get_<x>_port()`. |
| **Dependency inversion** | High-level policy depends on low-level detail — invert the usual direction so both point at an abstraction. | **AD-2:** *"Dependencies point inward. `domain` is logic, not entities."* The layering: `config|worker` → `apps|adapters` → `ports` → `domain` → `shared`. |
| **Domain model / domain layer** | Your business rules, pure and framework-free. | `backend/domain/` — `conflict.py`, `dedup.py`, `ranking.py`, `event_fit.py`, `confidence.py`, `quiet_hours.py`, `lifecycle.py`, `timezones.py`, `reliability.py`, `revalidation.py`, `schema_org.py`, `sources.py`, `cities.py`, `city_catalog.py`, `city_providers.py`, `address_policy.py`, `horizon.py`, `notices.py`. **Stdlib only** — importable with Django uninstalled. |
| **Pure function** | Same inputs → same outputs, no side effects, no clock, no randomness. | `domain/conflict.py::conflicts()` takes explicit datetimes; `domain/ranking.py` has *"an explicit `now` parameter, no clock read, no randomness"*. |
| **Contract / API contract** | The agreed shape of the interface between two sides. | **AD-19** — the OpenAPI schema *is* the contract; the TS client is generated from it (`make client`) and never hand-edited. CI fails if the committed schema drifts from the live API. |
| **OpenAPI** | A machine-readable description of a REST API's endpoints, params and schemas. | Generated by Django Ninja → `frontend/lib/api/openapi.json` → `frontend/lib/api/schema.ts` via `openapi-typescript`. |
| **CORS** | Cross-Origin Resource Sharing — lets a browser call an API on a different domain. | **Deliberately not configured.** The browser never calls Django directly; it calls `/api/*` on the Next.js origin and `frontend/proxy.ts` forwards to `API_BASE_URL` (read per request). Same origin → no CORS needed. |
| **CSRF** | Cross-Site Request Forgery protection. | *"CORS doesn't protect writes; CSRF does."* The hand-off is documented in `coding-standards.md` § CSRF — `CSRF_TRUSTED_ORIGINS` or deliberate `USE_X_FORWARDED_HOST` behind the trusted proxy. |
| **JWT / session / token** | Ways of proving who you are across requests. | Session cookies (Django), plus OIDC sign-in for Google/Apple/Microsoft — **sign-in only, never calendar scopes** (AD-18). |
| **RBAC / role grant** | Access control by role rather than by user list. | **AD-14** — internal actors are authenticated actors with explicit role grants. Django admin perms (e.g. `ingestion.add_tosreview`) do real work: a Source form's ToS approval needs that permission, not just `change_source`. |
| **Microservices vs monolith** | Many small deployables vs one codebase. | You chose a **modular monolith** — one codebase, one database, six modules — with import-linter contracts so the modules can be split later. *"Service extraction is deferred until a module's profile diverges."* |
| **Monorepo** | One repository holding multiple deployables. | **Your case** — one repo, two Python runtimes + one Next.js app. |
| **SLA / SLO / SLI** | Service Level Agreement / Objective / Indicator. | PRD §7.4 **decision gates**; §10.4 operational SLAs. Specific: Pulse Digest read path **<500ms p95 (breach = SEV-1)**; reminder delivery **±5 min**; ingestion SLA **4 hours**; public SEO pages **99.9% uptime**. |
| **NFR** (Non-Functional Requirement) | How the system behaves, not what it does. | PRD §11: performance, security, reliability, observability, accessibility, i18n. |
| **CI / CD** | Continuous Integration / Continuous Delivery. | `.github/workflows/ci.yml`, **three parallel jobs** (backend / contract / frontend), Actions pinned by commit SHA, `permissions: contents: read`. |
| **TDD / ATDD** | Test-Driven / Acceptance-Test-Driven Development. | You did ATDD-shaped work: acceptance criteria were written **before** the plan, and the test report validates each AC by name. |
| **Mutation testing** | Deliberately break the code to check your tests notice. | `.specs-fire/runs/run-eventpulse24-057/mutation/mutation_probe.py` — **39 mutations, 39 caught, 0 survived**. Also `backend/tests/e2e/mutation_probe_contract_e2e.py`. |
| **Coverage** | How much of the code your tests execute. | **Two gates:** 80% overall (`fail_under = 80`) and **100% of `backend/domain/`** (`coverage report --include='domain/*' --fail-under=100`). At introduction: 96.95% overall, 100% domain. |
| **Boundary value analysis** | Test the exact edges, not just the middle. | `test_conflicts_overlap_exactly_15min_returns_false` (FR-33 says *strictly more than* 15 min). Ranking buckets: *"A test asserts **0.850 → 4 dots** (the lower bucket wins on an exact boundary) at every one of the five boundaries."* |
| **Idempotent / at-least-once / exactly-once** | Delivery guarantees. | You chose **at-least-once with dedupe on the idempotency key** — *"Redis loss never loses a reminder"* because the schedule lives in Postgres rows, swept every ≤60s (AD-7), not in per-reminder Celery tasks. |
| **Cron vs beat vs sweep** | Scheduled triggering. | **Exactly one Celery beat process.** Never a platform cron. `tick()` **never touches the database** — it only enqueues. The sweep claims rows with `FOR UPDATE SKIP LOCKED`. |
| **Locking** | Preventing two workers doing the same thing. | `FOR UPDATE SKIP LOCKED` (sweep claim), `pg_advisory_xact_lock` (per-source ingest, one lock per `identity_lock_keys` in order), `INGEST_CLAIM_TTL` for lost claims. |
| **Cache invalidation / ISR** | Keeping cached pages fresh. | Next.js `cacheComponents` + ISR for public event pages (AD-12) — SEO uptime decoupled from auth. |
| **SEO** | Search Engine Optimisation — being findable. | `/events/[slug]` public pages, `sitemap.xml`, `robots.ts`, schema.org JSON-LD. This was the **Force Field entry strategy**: SEO discovery first. |
| **PII** (Personally Identifiable Information) | Data that identifies a person. | **AD-13** — no PII in logs, redacted at the logger via an allowlist (`adapters/logging/redaction.ALLOWED_FIELDS`). A known title or email must appear nowhere in a serialised log line. |
| **Encryption at rest** | Data stored encrypted. | **AD-18** — every calendar credential encrypted with the application-level key; revocable. |
| **Prompt injection** | Malicious instructions hidden in data the AI reads. | **AD-9** — *"Source content is untrusted input — never executed, never rendered raw, always delimited in prompts."* |
| **Ruff / ESLint / import-linter** | Linters. Ruff for Python style+bugbear+bandit+flake8-datetimez; ESLint+Prettier for TS; **import-linter for architecture**. | `backend/pyproject.toml` — 21 import contracts, e.g. `"AD-2 domain is pure (stdlib, plus shared.constants and shared.ids)"`, `"AD-8 only adapters.llm imports an LLM provider SDK"`. `make lint-imports`. |
| **Guard / trigger / GRANT** | DB-level enforcement (not just Python). | Three layers on append-only tables: Python (`AppendOnlyModel`), a Postgres `BEFORE UPDATE OR DELETE` trigger, and `REVOKE UPDATE, DELETE` from the runtime role. Django system checks `eventpulse.E001–E005`. |
| **ADR** (Architecture Decision Record) | A short document recording one decision and its context. | `docs/adr/ADR-0025.md` — the ranking-formula ADR. |
| **Append-only** | You can add rows, never change or remove them. | `shared.models.AppendOnlyModel` + trigger + GRANT. The audit log is append-only. |
| **Memlog** | An append-only, chronological working-memory log for an AI workflow. | `_bmad/scripts/memlog.py` — *"LLM-optimal working memory for a skill."* 7 instances in the repo, one per planning artifact. |

### 5.2 The memlog — one of the most distinctive things you did

`_bmad/scripts/memlog.py`, whose docstring is the definitive answer:
> *"memlog — an append-only memory log: **LLM-optimal working memory for a skill.**
>
> A memlog is the dense, chronological record of everything that mattered in a piece of work …
> It persists ACROSS sessions, so a fresh session can load it and continue. **It is NOT a
> deliverable; downstream artifacts (a brief, a PRD, a deck, a report) are *derived* from it on
> demand.**
>
> Three invariants make it trustworthy:
> 1. **Append-only, chronological.** Entries land at the end, in the order they happen. Nothing
>    is ever inserted backward, reordered, edited, or removed. There is no edit or delete
>    subcommand by design; **history is never rewritten.**
> 2. **Write-only / blind.** Every command is an atomic, context-free write and echoes the new
>    state as one line of JSON, so the caller never re-reads the file mid-session.
> 3. **No lifecycle status.** A memory log has no 'complete' flag. Whether the work is done,
>    blocked, or paused is itself a fact that happened, so it is recorded as an entry."*

**Entry types:** `idea`, `insight`, `question`, `decision`, `direction`, `assumption`, `gap`,
`note`, `event`, `technique`, `change`, `constraint`, `version`, `audit`, with optional `--by`
authorship.

**Real entries from your PRD memlog:**
> - `(decision)` PRD positioning: lead with 'aggregation + curated calm digest', NOT 'smart
>   calendar' (Apple Intelligence + Gemini in Calendar own that lane)
> - `(change)` Source-acquisition hierarchy baked into PRD: official APIs > partnerships >
>   RSS/JSON-LD > email/ICS import > web crawling (last resort, ToS reviewed)
> - `(event)` PRD finalized: validation/structure/prose review pass complete; **3 critical
>   fixes** (duplicate paragraph, free-tier cap inconsistency, tech-stack leak), **12 high
>   fixes** (FR-22 formula, FR-29 alert owner, Open Q #11 launch blocker, Risk #5/#1 asymmetry
>   rationale…)
> - `(decision)` Amendment A-9 MERGED 2026-10-27: … Reconciles the PRD with the architecture
>   decision ratified 2026-09-04 (Architecture Spine AD-18).

**And from the brainstorm memlog** (119 entries, 8 techniques) — a great, quotable pair:
> - `(technique) started First Principles Thinking — strip EventPulse24 assumptions to bedrock facts`
> - `(idea by coach) [RB] Worst monetization move: ads → inversion: **NO ads, ever.** If anyone
>   suggests ads, the answer is 'calm.'`
> - `(idea by coach) [RB] Worst competitive move: try to be Facebook Events for events →
>   inversion: be the *anti*-Facebook; social graph is the trap.`

**And from the architecture memlog** — it verifies versions with sources:
> - `(version) VERIFIED 2026-09-04: Next.js 16.3.4 (Active LTS; 15.5.x Maintenance LTS) …
>   `middleware.ts` renamed `proxy.ts`. Source: nextjs.org/blog/next-16.`
> - `(version) VERIFIED 2026-09-04 (developers.openai.com/api/docs/pricing):
>   `text-embedding-3-small` $0.02/1M (1536 dims).`

**The AI-DLC connection (worth saying explicitly):** the memlog is the **session memory**
that lets a fresh agent pick up where the last one stopped, without rewriting history. It is
the same idea as `NEXT-SESSION-HANDOFF.md`, but at the artifact level and append-only.

### 5.3 The SPEC kernel and its companions — with the honest caveat

**Where the concept is defined:** `.claude/skills/bmad-spec/SKILL.md` (mirrored at
`.agents/skills/bmad-spec/SKILL.md`).

> *"Canonical transformer for the BMad spec-kernel ecosystem. Takes any intent input — vague
> idea, brain dump, PRD, GDD, RFC, brief, Slack thread, customer email, meeting transcript,
> mockups, mixed multi-source — and produces **SPEC.md** carrying the five-field kernel (**Why,
> Capabilities, Constraints, Non-goals, Success signal**) plus companion files for load-bearing
> content that does not fit or would bloat the kernel with expansive line-item detail.
> Together they are the machine contract every downstream BMad skill consumes."*

**The kernel ↔ companions separator:**
> *"When load-bearing content does not fit the five-field kernel, it lives in a companion.
> **The kernel cites it; the companion holds it.** Companions are part of the contract; every
> consumer reads `companions:` in SPEC.md frontmatter to discover them."*
>
> *"**Diagrams always land in a companion**, regardless of size. SPEC.md kernel holds prose
> only."*
>
> *"**If a kernel field is starting to bullet into sub-bullets, the content has outgrown the
> kernel and wants a companion.**"*

Two kinds: **spec-authored** (bmad-spec owns them: `glossary.md`, `stack.md`,
`conventions.md`, `architecture-diagrams.md`, `state-machines.md`, `failure-modes.md`) and
**adopted** (written upstream, referenced by path, not edited).

**The eight Spec Laws:**
1. Each capability has both `intent` and `success`.
2. Intents describe **WHAT**, not HOW.
3. Constraints actually bend design decisions.
4. Non-goals are explicit. At least one.
5. Success signal is concrete enough to test or demonstrate against.
6. Capability IDs are stable and unique. Never reused, never renumbered.
7. **Preservation.** Every load-bearing source claim lands in SPEC.md or a companion.
8. **Lean prose.** Every sentence carries load-bearing content.

Plus a two-pass self-validate: **Pass 1 — Coherence** (rules 1–6, 8), **Pass 2 — Preservation**
(rule 7).

> ### ⚠️ The honest caveat — say this yourself
>
> **There is no `SPEC.md` file in this repo.** Zero hits across the whole tree. What exists is:
> 1. The `bmad-spec` skill **is installed** — it defines the kernel model — but the project
>    materialised its artifacts through the **ceremony skills** instead: `bmad-prd`, `bmad-ux`,
>    `bmad-architecture`, `bmad-testarch-trace`.
> 2. The **`.memlog.md` discipline the kernel prescribes IS in use** — 7 instances, one per
>    planning artifact folder. The kernel's rule *"SPEC.md ← derived from .memlog.md, never
>    hand-edited"* is honoured in spirit: the PRD, the UX spines, the spine and the traceability
>    matrix each have their canonical append-only log.
> 3. The **functional companions of the kernel** in this project are the four planning
>    artifacts, registered in `.specs-fire/state.yaml` § `planning_sources`.

**The safe viva framing:**
> *"The kernel concept is implemented in this project through the BMAD planning-artifact family
> — PRD, UX, Architecture, Traceability — each with an append-only `.memlog.md` as its canonical
> derivation log. The `bmad-spec` skill that defines the five-field kernel is installed and the
> project's artifacts follow its Spec Law and memlog discipline, but the project materialised
> its artifacts through the ceremony skills rather than a single `spec-{slug}/SPEC.md` folder.
> The four planning artifacts function as the companions, and `state.yaml`'s `planning_sources`
> is the registry that binds them."*

---

## 6. The engineering: where the method meets the code

This section is for "explain your architecture" and "what did you actually build".

### 6.1 The paradigm (quote it)

From `ARCHITECTURE-SPINE.md` § Design Paradigm:
> *"**Django modular monolith with ports-and-adapters at every external edge, running as two
> Python runtimes from one repository, served to a separate Next.js client.**
>
> One backend codebase, one database, one set of Python domain packages. Two backend deploys —
> an **API runtime** (Django Ninja) and a **worker runtime** (long-lived loop) — plus the
> **Next.js frontend**, which is a *client* of the API and shares no domain code with it."*

**Why (the rationale is the point):**
> *"One codebase and one database keep MVP velocity high. Import-linter-enforced boundaries
> keep modules splittable later. Separating runtimes by *workload* protects the <500ms p95
> read path from crawl and LLM batches (AD-1)."*

### 6.2 The layer cake — where each layer lives

```
backend/
  config/          settings, urls, asgi, database aliases, celery, errors
  domain/          pure logic: stdlib only, no django, no entity classes
  apps/<module>/   models · services · api · schemas · admin
  ports/           interfaces the apps require
  adapters/        llm/ email/ calendar/ crawl/ billing/ blob/ geo/ logging/ …
  worker/          management commands: sweep loop, pipeline, retention
  shared/          errors, ids, time, confidence thresholds, retention registry
frontend/
  app/             next.js app router: surfaces + public event pages
  components/      vanilla components over the token layer (no UI kit)
  lib/api/         GENERATED from OpenAPI, never hand-edited
  styles/          design tokens as CSS custom properties
```

**The six Django apps** (the six MVP modules): `ingestion`, `catalog`, `personalization`,
`delivery`, `identity`, `editorial`.

| Module | Purpose | Sole responsibility |
|---|---|---|
| `ingestion` | turn sources into canonical Events | **Sole writer of `catalog`** |
| `catalog` | public read surface for Events | reads `catalog` via ingestion's read interface |
| `personalization` | the user's world | interests, PreferenceGraph, SavedEvent, PersonalEvent, CalendarConnection, ConflictPair, digest composition, Timeline |
| `delivery` | getting messages out on time, exactly once | ReminderPlan, ScheduledSend, due-index sweep, quiet hours, idempotent sends |
| `identity` | accounts and billing state | User, auth, Subscription |
| `editorial` | human review | review queue, AI cost dashboard — **owns nothing** |

### 6.3 The 21 ADs — pick the ones you can explain

Full list in `ARCHITECTURE-SPINE.md`. Each AD follows the same auditable shape:
**Binds / Prevents / Rule / Enforcement / Accepted cost.**

| AD | Title | One-line substance |
|---|---|---|
| **AD-1** | Workload separates runtimes | API runtime + worker runtime + Next.js client; worker never imports the API surface |
| **AD-2** | Dependencies point inward | `domain` is logic, not entities; layering enforced by import-linter |
| **AD-3** | **Public and personal data are schema-separated** | No FKs, no joins across the `catalog`/`personal` boundary |
| **AD-4** | Event Identity is the sole dedup authority; **embeddings never decide it** | Vector similarity only routes to editorial review |
| **AD-5** | State changes only through named commands | One mutation path per entity + audit log |
| **AD-6** | UTC is the storage truth, timezone is explicit | Kills the timezone bug class |
| **AD-7** | Delivery is an idempotent due-index sweep | Postgres rows swept ≤60s; Redis loss never loses a reminder |
| **AD-8** | Every model call goes through one gateway, which owns fallback | Haiku → Sonnet; single retry owner; cost row written |
| **AD-9** | Source content is untrusted input | Never executed, never rendered raw, always delimited in prompts |
| **AD-10** | Explanations are persisted with the decision | Relevance Pulse & Event Fit never recomputed at render |
| **AD-11** | No long work inside a request | Crawl, extraction, embedding, bulk send run in the worker |
| **AD-12** | The public surface never depends on a session | SEO uptime decoupled from auth |
| **AD-13** | No PII in logs, redacted at the logger | Allowlist + pattern redaction |
| **AD-14** | Internal actors are authenticated actors | Explicit role grants; Django admin is a *command client* |
| **AD-15** | Retention is a property of the table, swept by a job | Every model declares `retention_category` (E003/E004) |
| **AD-16** | Write ownership is total | One owner per entity |
| **AD-17** | Catalog state changes reach `personal` only by propagation | Outbox + versioned per-user apply |
| **AD-18** | Calendar access is a port, and every credential is a credential | Encrypted at rest, revocable |
| **AD-19** | The API contract is generated, never hand-written | OpenAPI → generated TS client |
| **AD-20** | Transactional and bulk mail never share a stream | Protects reminder deliverability |
| **AD-21** | Timeline and conflicts read personal-side snapshots, never `catalog` joins | One overlap function everywhere |

**AD-3 in full — the one to memorise, because it's your headline engineering decision:**
> ### AD-3 — Public and personal data are schema-separated `[ADOPTED]`
> - **Binds:** FR-3, FR-18–20, FR-50, FR-52; PRD §10.2
> - **Prevents:** a convenience join that makes the isolation requirement, the 30-day deletion
>   guarantee, and the per-category retention windows unenforceable.
> - **Rule:** Public event data lives in schema `catalog`; personal user data in schema
>   `personal`. **No foreign keys and no SQL joins cross that boundary.**
> - **Enforcement:** the two schemas are exposed as **two Django `DATABASES` entries** … Django
>   cannot create relations or joins across databases, so the ORM itself refuses a cross-schema
>   join — **the mistake is impossible to *write*.**
> - **Accepted cost:** **no transaction spans both schemas.**

### 6.4 AD-3 in the code — where to point

| Thing | Where |
|---|---|
| Two `DATABASES` aliases, each with its own `search_path` | `backend/config/databases.py` — `config.setdefault("OPTIONS", {})["options"] = f"-c search_path={schema},public"` |
| `PERSONAL` / `CATALOG` constants | `backend/shared/db.py` |
| Routing every app to a schema | `settings.DATABASE_ROUTING` (fails `eventpulse.E001`) |
| No cross-schema relation | `eventpulse.E002` |
| `using=` always passed | `tests/architecture/test_database_alias.py` — *"no bare `@atomic`; no string literal or `None` as an alias"* |
| Retention category on every model | `eventpulse.E003` (missing), `E004` (not a `RetentionCategory`) |
| UUIDv7 on every concrete model | `eventpulse.E005` |
| The 21 import contracts | `backend/pyproject.toml` `[tool.importlinter]` — e.g. `"AD-2 domain is pure (stdlib, plus shared.constants and shared.ids)"`, `"AD-8 only adapters.llm imports an LLM provider SDK"` |

### 6.5 AD-2 / AD-19 in the code

**AD-2 — layering enforced by tooling, not by review:**
```
config | worker  →  apps | adapters  →  ports  →  domain  →  shared
```
*(Higher may import lower, never the reverse.)*

21 import-linter contracts in `backend/pyproject.toml`:
| Contract | Says |
|---|---|
| `layers` | AD-2 layers point inward; AD-1 API and worker don't import each other |
| `worker-not-api` | AD-1 the worker never imports the API surface |
| `domain-pure` | AD-2 domain is pure (stdlib, plus shared.constants and shared.ids) |
| `models-<app>` ×6 | AD-2 only `apps.<X>` imports `apps.<X>.models` (others call its services) |
| `adapters-independent` | AD-2 adapters never import each other |
| `llm-sdk` | AD-8 only `adapters.llm` imports an LLM provider SDK |
| `stripe-sdk` | Only `adapters.billing` imports the Stripe SDK |

**"21 import contracts fail CI when the layering is broken — the diagram cannot drift from
the code."** (your own words, from the presentation)

**AD-19 — the contract is generated:**
```
make client  →  openapi (export schema)  →  openapi-typescript  →  frontend/lib/api/schema.ts
```
CI gate: `make client` then `git diff --exit-code frontend/lib/api/` — fails if the committed
client doesn't match the live API. Locally, `backend/tests/api/test_contract.py` already fails
when `frontend/lib/api/openapi.json` doesn't match.

**AD-7 — the delivery sweep:**
```
beat tick (≤60s)  →  sweep claims due ScheduledSend rows (FOR UPDATE SKIP LOCKED, personal only)
                  →  version check against catalog  →  send with an idempotency key on the correct stream
```
Key decision in `tech-stack.md`: *"Redis — It carries **only** the periodic tick and the
pipeline jobs, **never** the reminder schedule (AD-7)."*

### 6.6 The three pure domain modules to actually be able to read

**`backend/domain/conflict.py`** — the docstring is a teaching artifact:
> *"`conflicts` decides whether two UTC intervals overlap by **strictly more than 15 minutes**
> (AD-21). It is the one overlap function: the Pulse Card, the Timeline and `/conflicts` all
> read the same `CONFLICT_PAIR` rows, so they cannot disagree about whether a pair overlaps.
> It runs on save, on Personal Event create, edit or import, and on AD-17 propagation — **never
> at render** (AD-21)."*
> *"Both rules are structural, never semantic: no embeddings, no LLM call, no similarity
> service."*

```python
CONFLICT_MIN_OVERLAP = timedelta(minutes=15)

def conflicts(a_start, a_end, b_start, b_end) -> bool:
    """Two UTC intervals conflict when they overlap by strictly more than 15 minutes (FR-33)."""
    overlap = min(a_end, b_end) - max(a_start, b_start)
    return overlap > CONFLICT_MIN_OVERLAP
```

**`backend/domain/ranking.py`** — the Relevance Pulse, with FR-22's formula reduced and the
reduction *documented*:
> *"**The formula is reduced, and the reduction is the design.** FR-5 and FR-22 name four
> inputs this codebase does not have … The intent decided these are **omitted from the formula
> and named**, never pinned to constants that would leave a published formula with inert
> weights."*

Bucket mapping, FR-22's, verbatim and exact: `≥0.85 → 5, ≥0.65 → 4, ≥0.45 → 3, ≥0.25 → 2,
else 1. **No interpolation, never a bar.** And hysteresis as a pure function of
`(previous bucket, previous score, new score)`, with the worked example pinned as a test.

**`backend/domain/dedup.py`** — Event Identity (AD-4): fingerprints, URL normalization, rules
(a)/(b)/(c), `resolve()`, lock keys, `ics_item_id`. **Fingerprints are versioned** (`v1:`) —
*"a change to tokenization, folding or hashing is a new version plus a backfill, never an edit
to v1."*

### 6.7 The system context diagram (memorise — it explains everything)

```
browser ──► Vercel (Next.js) ──OpenAPI──► API runtime (Django Ninja) ──► Neon PG18 (catalog | personal)
                                              │
                                              └──► Stripe
worker runtime (Celery worker + beat) ──► Neon PG18
     ├──► Anthropic + Voyage (via one LLM gateway)
     ├──► email provider (transactional + bulk streams) ──► user inbox
     ├──► event sources (partnership · API · RSS/ICS · crawl)
     └──► ICS/webcal feeds (Google · Apple · Outlook)
Redis ── broker for tick + pipeline jobs only
```

**The three data flows:**
```
Ingestion: source → ExtractedRecord (LLM via gateway, schema-constrained) → Event Identity
           resolution → Event in `catalog` (or review queue if confidence <0.7 or possible
           duplicate) → Event Fit rollup

State change: EventStateChange row with propagated_at = NULL in the same catalog transaction
              → on_commit enqueue → per-user versioned propagation → delivery rewrites sends,
              personalization updates snapshots and conflicts → FR-54 notice

Delivery: beat tick (≤60s) → sweep claims due ScheduledSend rows → version check → send with
          an idempotency key on the correct stream
```

### 6.8 The browser→API path (a nice concrete detail)

```
browser ──/api/*──► Next.js proxy.ts (same origin) ──API_BASE_URL──► Django Ninja
```
> *"The browser never calls Django directly: no CORS; cookies stay first-party on any hosting.
> The address is read per request."*

**The gate that proves it:** ESLint **rejects** `fetch`, `window.fetch`, `globalThis.fetch` and
`self.fetch` in `app/` and `components/`, and rejects `openapi-fetch` imports outside
`lib/backend-client.ts`.

### 6.9 Your frontend surface map

`frontend/app/` routes: `about` `browse` `confirm-email` `conflicts` `contact` `dev`
`events` `events-in` `onboarding` `personal-events` `preview` `pricing` `privacy`
`revalidate` `reset-password` `settings` `signin` `signup` `sitemap` `terms` `timeline`
plus `robots.ts` and `sitemap.xml`.

**UI system: "None"** — no component library, no animation library. Vanilla components over
the token layer, `<dialog>` for modals, one 240ms opacity transition. Enforced by
`frontend/tests/architecture.test.ts` (a denylist).

**The token rule that prevents drift:** `frontend/styles/tokens.css` resets Tailwind's colors,
radii, shadows, animations, easings, fonts, spacing multiplier and breakpoints — so **only
DESIGN.md tokens exist as classes**: `bg-surface-paper`, `text-ink-muted`, `rounded-card`,
`shadow-floating`, `p-4` (= `spacing.4`), `font-display`. *"Never use arbitrary hex or px
values to get around the tokens."* And **motion other than `.fade-in` is banned** — a test
scans `.tsx` markup for `transition-*`, `duration-*`, `delay-*`, `ease-*`, `animate-*`.

### 6.10 The CI gates (your quality bar, in one table)

`.github/workflows/ci.yml` — three parallel jobs:

| Job | Runs |
|---|---|
| **backend** | services `pgvector/pgvector:0.8.6-pg18` + `redis:8-alpine`; `make lint-backend`, `manage.py check`, `makemigrations --check --dry-run`, `make coverage-backend` |
| **contract** | `make client` then `git diff --exit-code frontend/lib/api/` |
| **frontend** | Node from `.nvmrc`; `make web-install`, `make lint-web`, `make test-web`, `pnpm build` |

**Required gates:**
```
ruff check  +  ruff format --check        (Python lint + format)
ESLint     +  Prettier --check            (TS lint + format)
lint-imports                               (import-linter, AD-2 contracts)
python manage.py check                     (AD-15 retention registry)
python manage.py makemigrations --check   (no missing migrations)
pytest with coverage fail_under=80        (+ 100% on domain/)
OpenAPI export → regenerate TS client → frontend typecheck   (AD-19)
Vitest + Playwright E2E + axe-core zero serious/critical     (PRD §11.5)
```

**Makefile targets you'll be asked about:** `make dev` (all four processes), `make up` / `make
down` (docker), `make doctor` (prerequisites), `make db-check` (verify schemas, pgvector,
roles and **schema isolation**), `make client` (regenerate the TS client), `make
coverage-backend`, `make lint-imports`, `make seed-dhaka` (register a **real** Dhaka source).

**The ADAPTER_MODE trick — a great answer to "how is your test suite deterministic?"**
> *"With `ADAPTER_MODE=fake` the whole stack — AI, embeddings, billing, calendar — runs with
> no API keys, so the test suite is deterministic and anyone can start it in one command."*
(`tech-stack.md`: `ADAPTER_MODE=real` fails at startup until every port has a real adapter.)

### 6.11 The constitution — your policy layer

`.specs-fire/standards/constitution.md`. Template sections: Git Workflow, Code Review, CI/CD,
Security Policies, Documentation. **Your project added a "Source of Truth" section at the
top** that isn't in the template:
> - *"`ARCHITECTURE-SPINE.md` binds all code. Its ADs (AD-1..AD-21) are invariants, not
>   suggestions; **deviating requires amending the spine first**."*
> - *"**PRD §3 Glossary terms are used verbatim** in code, APIs and UI. No synonyms. New nouns
>   land in the Glossary in the same pass."*

Other highlights:
- **Git:** Conventional commits; branch strategy `PROD-NNNN-<short-slug>`; *"main is always
  deployable"*
- **Review:** PR required, ≥1 approval, **no self-merging to main**, extra review for
  security-sensitive changes (auth, credentials, billing, schema routing, retention);
  *"Migrations: forward-only, one per PR, reviewed for AD-3 schema routing and AD-15 retention
  declaration"*
- **Security:** *"No secrets in code — config is validated once at startup via
  pydantic-settings"*, *"No PII in logs"*, *"Every calendar credential encrypted at rest"*, *"Ingested
  source content is untrusted input"*
- **Docs:** *"The API contract is the generated OpenAPI schema (AD-19)"*, *"README kept up to
  date; `runbook.md` is the on-call first stop"*

**Hierarchical standards** (monorepo support) — from `memory-bank.yaml`:
```yaml
constitution:       { inheritance: always,  override: never  }
tech-stack:         { inheritance: fallback, override: allowed }
coding-standards:   { inheritance: fallback, override: allowed }
testing-standards:  { inheritance: fallback, override: allowed }
system-architecture:{ inheritance: fallback, override: allowed }
```
> *"constitution.md: ALWAYS from root, NEVER overridden by modules."*

**Your five standards files** (`.specs-fire/standards/`): `constitution.md`,
`tech-stack.md`, `coding-standards.md`, `testing-standards.md`, `system-architecture.md` —
each generated by the FIRE `project-init` skill from the `.hbs` templates, and each citing the
spine as authoritative. Note they all end with: *"Generated by specs.md - fabriqa.ai FIRE
Flow"*.

---

## 7. Likely viva questions → your answers

### 7.1 Methodology questions

**Q: "What is AI-DLC and how is it different from normal SDLC?"**
> "Normal SDLC sequences plan→code→test→review. AI-DLC moves the *human* effort to the front:
> specify, then gate, then generate, then verify. Because a model can write code quickly, the
> bottleneck becomes the specification and the verification of it. In my project every phase
> left an artifact I could be held to — a brief, a PRD, a spine, mockups, work items, plans,
> test reports, review reports, walkthroughs — all committed. That's what made it AI-DLC and
> not just 'I used a chatbot.'"

**Q: "Walk me through your AI-DLC flow."**
> "Seven phases: Intent → Inception → Requirements → Design → Architecture → Construction →
> Testing. Inception was three strategy passes each reconciled back into the brief.
> Requirements was a PRD with 60 FRs and numbered amendments. Design was 42 FR-tagged mockups.
> Architecture was a spine with 21 ADs enforced by 21 import contracts. Construction was 23
> intents → 251 work items → 57 runs, each with plan/test-report/review-report/walkthrough.
> Testing was 12,048 tests plus mutation testing."

**Q: "What is BMAD?"**
> "Breakthrough Method for Agile AI-Driven Development — v6.11.0 here, at `_bmad/`. It's
> ceremony-based: a fixed chain of artefacts, each produced by a named agent persona, each
> reviewed before the next. I used its planning half: brainstorm → brief → PRD → review →
> architecture → UX."

**Q: "What's the difference between your BMAD intent and a FIRE intent?"**
> "FIRE's intent is a *delivery objective* that gets decomposed into work items — e.g.
> `timeline-and-conflicts`. BMAD's intent is an *input to be specced* into a SPEC kernel. They
> live at different levels and both exist here: BMAD produced the PRD/UX/Architecture
> companions; FIRE consumed them via `state.yaml`'s `planning_sources`."

**Q: "Why didn't you do Epics and Stories?"**
> "The skill was installed but never invoked. FIRE's intent briefs and 251 work items filled
> that role — each work item carries its own acceptance criteria and is the unit the build
> actually plans against. My own traceability matrix says it outright: 'not yet created… the
> closest equivalent is the FIRE work-item set.' The difference is that my work items aren't
> in the classic 'As a… I want… so that…' form — they're intent-scoped, FR-cited, token-cited
> testable checkboxes. If I did it again I'd run `bmad-create-epics-and-stories` so the
> PRD→story traceability was native rather than reconstructed by hand."

**Q: "How do you know BMAD and SPECsmd didn't contradict each other?"**
> "Three binding mechanisms, not vibes. First, FR numbering is globally stable and load-bearing
> — FR-32 means the same thing in the PRD, the Capability Map, DESIGN.md, the work items and
> the test names. Second, the PRD §3 Glossary is a contract: downstream artifacts must use
> those terms exactly, and the spine says 'terminology is not ours to choose.' Third,
> amendments propagate — A-8 lifted FR-32 and FR-33 into MVP and every document it touched
> carries A-8. And I proved it: the traceability matrix scores all 45 MVP FRs across three
> alignments — 36 FULL / 2 MISSING in Design, 45 FULL in Architecture, and a Section C scored
> against running code at file:line resolution."

**Q: "How do you handle requirement drift?"**
> "Numbered amendments — A-1 through A-28 — each recorded in the frontmatter of every artifact
> it touches. The exemplar is A-23: the traceability matrix found FR-20, FR-28, FR-49 and
> FR-55 had shipped without a design, so A-23 added the missing design artifacts *describing
> what was already built* without changing a requirement, and recorded two as-built
> divergences rather than silently adopting them. Requirements changed; they never changed
> silently."

**Q: "What is a checkpoint / adaptive checkpoint?"**
> "Traditional methods have fixed checkpoints — 10 to 26 of them. FIRE has 0 to 2, chosen by
> complexity and by your autonomy bias. Autopilot = 0 checkpoints, confirm = 1 (I approve the
> plan), validate = 2 (I approve the design doc, then the plan). My project runs on `balanced`
> bias, so medium work is confirm and high work is validate. And I chose per work item,
> based on how much I understood about it."

**Q: "What is the SPEC kernel?"**
> "A five-field contract — Why, Capabilities, Constraints, Non-goals, Success signal — with
> companion files for load-bearing content that doesn't fit. The separator rule is: the kernel
> cites it, the companion holds it, and if a kernel field starts bulleting into sub-bullets
> the content has outgrown the kernel. Honest note: there's no `SPEC.md` in my repo — the
> `bmad-spec` skill is installed and defines the model, but I materialised the artifacts
> through the ceremony skills, each with the append-only `.memlog.md` the kernel prescribes.
> The four planning artifacts function as the companions."

**Q: "What is a memlog?"**
> "An append-only, chronological working-memory log for an AI workflow — 'LLM-optimal working
> memory for a skill', implemented in `_bmad/scripts/memlog.py`. Three invariants: append-only
> and never reordered; write-only and blind, so the caller never re-reads mid-session; and no
> lifecycle status, because 'whether the work is done, blocked, or paused is itself a fact that
> happened.' It persists across sessions, so a fresh agent can load it and continue. That's how
> I kept a multi-month AI workflow coherent."

**Q: "How does an AI agent remember where it left off between sessions?"**
> "Two mechanisms. The memlog — append-only, chronological, never rewritten. And
> `NEXT-SESSION-HANDOFF.md` after each major run: where the project is, the last run's item
> chain, carry-over decisions to respect, current code state, commands that matter, the
> quality bar, and what's still open for a human. Plus `state.yaml` with `current_phase` per
> item — resume is driven by that, never by sniffing which files exist."

### 7.2 Engineering questions

**Q: "Explain your architecture in two minutes."**
> "Django modular monolith, ports-and-adapters at every external edge, two Python runtimes
> from one repo, plus a Next.js client that talks only through a generated OpenAPI client.
> Six Django apps — ingestion, catalog, personalization, delivery, identity, editorial. The
> layer cake is config|worker → apps|adapters → ports → domain → shared, and import-linter
> enforces it in CI, so the diagram can't drift from the code. One Postgres with two schemas,
> catalog and personal, and no join may cross between them."

**Q: "Why schema separation? Isn't that overkill?"**
> "It was a deliberate cost. The requirement was that public and personal data be isolatable —
> a 30-day deletion guarantee and per-category retention windows. A convenience join would
> make those unenforceable. So the two schemas are two Django `DATABASES` entries over one
> Postgres with separate `search_path`s, and Django can't create relations across databases —
> the mistake is impossible to *write*. The accepted cost, recorded in the spine, is that no
> transaction spans both schemas; operations touching both are ordered and idempotent instead."

**Q: "Why a modular monolith instead of microservices?"**
> "One codebase and one database keep MVP velocity high, and import-linter-enforced boundaries
> keep the modules splittable later. The spine says service extraction is deferred until a
> module's profile actually diverges. The one place I did separate is by *workload*, not by
> domain: the API runtime and the worker runtime are separate deployables, because the <500ms
> p95 read path must not be sharing a process with crawl and LLM batches. That's AD-1."

**Q: "How do you keep the frontend and backend in sync?"**
> "AD-19: the API contract is generated, never hand-written. Django Ninja produces the OpenAPI
> schema; `make client` regenerates the TypeScript client from it; CI regenerates and then
> `git diff --exit-code` the client directory, so a hand-edit or a stale client fails the
> build. Locally `backend/tests/api/test_contract.py` already fails when the committed schema
> doesn't match the live API. And ESLint bans `fetch` in `app/` and `components/` so you
> literally can't bypass the client."

**Q: "How do you know your tests are real?"**
> "Mutation testing. Every work item had to survive deliberate sabotage — break the code and the
> suite must go red. The survivors found real blindness: a precedence rule that lived only in a
> comment because no test had ever rendered a card with both facts at once; a test asserting
> `exists()` after the call, true whether or not the code did anything; a test that hung instead
> of failing. At HEAD: 39 mutations, 39 caught, 0 survived. I stopped asking whether the tests
> pass and started asking whether they *can* fail."

**Q: "Give me a bug you found."**
> "The real Eventbrite Dhaka feed. Everything ran on recorded fixtures, so CI was perfectly
> green — then I pointed Browse at the live feed and it broke. The feed writes the city two
> ways, 'Dhaka' and 'ঢাকা', and the domain keyed them as two separate cities, so half of
> Dhaka's events were invisible under a heading that named Dhaka. The obvious fix — normalise
> the spelling on ingest — would have dropped events entirely, because venue matching
> fingerprints the feed's own spelling. It had to be reconciled on the read side. Fixtures
> prove the code; only the world proves the product."

**Q: "How do you guarantee exactly-once email delivery?"**
> "I don't, and I chose that deliberately. AD-7 is at-least-once with dedupe: the idempotency
> key is minted at row creation, not at send time, so it survives log scrubbing, and the sweep
> claims rows with `FOR UPDATE SKIP LOCKED` so two workers can't take the same row. The
> important architectural choice is that the schedule lives in Postgres `ScheduledSend` rows,
> swept every ≤60s — not in per-reminder Celery tasks. So Redis loss never loses a reminder."

**Q: "How do you test the multi-database schema separation?"**
> "pytest-django allows only the `default` alias unless a test declares more, so any test
> touching `catalog` must declare both or it fails with 'Database queries to catalog are not
> allowed'. Tests that need to observe a commit need `transaction=True`, or pytest-django
> wraps every alias in an outer atomic and nothing is ever committed. `tests/roles.py` runs
> statements as a restricted role inside a rolled-back transaction and passes only on exactly
> `InsufficientPrivilege` — so a trigger error can't mask a missing REVOKE."

**Q: "What's your AI cost story?"**
> "AD-8: every model call goes through one gateway, which owns the fallback and writes a
> per-call cost row in the same transaction as the result. Haiku 4.5 primary, Sonnet 5
> fallback. The FR-29 dashboard in `editorial` reads costs through a port query, never by
> importing the adapter's models. And the traceability matrix marked FR-29 as PARTIAL —
> honestly — because a per-call row list isn't the per-MAU TCO with a nine-category breakdown
> the requirement asked for."

### 7.3 Trap questions

**Q: "Isn't your documentation just decoration? Does any of it change what the code does?"**
> "Yes, and I can point at three places. First, the design tokens: `tokens.css` resets
> Tailwind's palette so only DESIGN.md tokens exist as classes — the documentation *is* the
> build. Second, the import contracts: 21 import-linter contracts named after architecture
> decisions, failing CI when the layering breaks — the diagram cannot drift from the code.
> Third, ADR-0025: the ranking weights are pinned by a test that reads the ADR file and checks
> it lists the weights it claims to authorise, so changing a weight requires a human to edit
> the document, and CI fails either way."

**Q: "Your traceability matrix said '0 missing / 0 partial' and then changed its mind. Which is right?"**
> "The second one. The 2026-11-21 pass explicitly supersedes the 2026-11-17 one and retires its
> own over-scores: 'the differences are not cosmetic — they are five places where the previous
> matrix scored against *intent* rather than against the code.' FR-14 was FULL but the LLM
> extraction path doesn't exist; FR-53 was FULL but polling ships and provider webhooks don't.
> I'd rather ship a matrix that moves than one that looks clean."

**Q: "What would you do differently?"**
> "Three things. First, I'd run `bmad-create-epics-and-stories` so the PRD→story traceability
> is native rather than reconstructed by hand in the matrix. Second, I'd keep the traceability
> matrix live instead of regenerating it in bursts — it just caught five over-scores and four
> FRs that had shipped with no design. Third, I'd write the guarantee first, every time: I
> asked for a city picker and got a dropdown, but I wrote 'the stored city is never silently
> rewritten' and got eleven work items and a 422. That's the difference between a ticket and
> a spec."

**Q: "Wasn't using AI to write code the point? What did you actually do?"**
> "I moved my attention to the front of the work. Approving a plan costs ten minutes; reviewing
> the wrong implementation costs a day. What actually changed the outcome was AI holding me to
> what I had already written down — reading the PRD back against the architecture, the mockups
> and the running code, and refusing to let me call something done because I remembered
> deciding it. The value didn't arrive in the construction phase. It arrived at the gates."

---

## 8. Quick file-path index

**Methodology definitions**
```
.specsmd/fire/README.md                          ← FIRE overview (hierarchy, agents, commands)
.specsmd/fire/quick-start.md                    ← Intent → Work Item → Run
.specsmd/fire/memory-bank.yaml                   ← THE SCHEMA (241 lines) — start here
.specsmd/fire/manifest.yaml
.specsmd/fire/agents/{orchestrator,planner,builder}/agent.md
.specsmd/fire/agents/*/skills/*/SKILL.md         ← 11 skills
.specsmd/fire/agents/*/skills/*/templates/*.hbs  ← 12 templates
.specsmd/fire/agents/builder/skills/run-execute/scripts/{init-run,complete-run,update-phase,update-checkpoint}.cjs
.claude/skills/bmad-spec/SKILL.md                ← SPEC kernel definition + Spec Law
.bmad/scripts/memlog.py                          ← append-only working memory
_bmad/config.toml                                ← BMAD v6.11.0, 8 agent personas
_bmad/{core,bmm,cis,tea,bmb}/config.yaml
_bmad/core/v6-shims/README.md                    ← backward-compat forwarders
```

**Your project's artefacts**
```
_bmad-output/brainstorming/brain-*-2026-08-1*/          ← 2 sessions, 119 memlog entries
_bmad-output/{innovation-strategy,blue-ocean-strategy,design-thinking}-2026-08-19.md
_bmad-output/planning-artifacts/briefs/brief-EventPulse360-2026-08-19/brief.md
_bmad-output/planning-artifacts/prds/prd-EventPulse24-2026-08-19/{prd.md,addendum.md,.memlog.md,review-*.md,reconcile-*.md}
_bmad-output/planning-artifacts/ux-designs/ux-EventPulse24-2026-08-23/{DESIGN.md,EXPERIENCE.md,mockups/}
_bmad-output/planning-artifacts/architecture/architecture-EventPulse24-2026-09-04/ARCHITECTURE-SPINE.md
_bmad-output/planning-artifacts/traceability/TRACEABILITY.md
.specs-fire/state.yaml                                        ← 2754 lines, single source of truth
.specs-fire/standards/{constitution,tech-stack,coding-standards,testing-standards,system-architecture}.md
.specs-fire/intents/<23 intents>/{brief.md,work-items/*.md}
.specs-fire/runs/run-eventpulse24-{001..057}/
.specs-fire/runs/NEXT-SESSION-HANDOFF.md
.agents/skills/doc-trace/SKILL.md                            ← traceability generator
```

**Your code**
```
backend/domain/                  ← 19 pure modules (stdlib only)
backend/apps/{ingestion,catalog,personalization,delivery,identity,editorial}/
backend/ports/                   ← 13 port interfaces
backend/adapters/                ← 10 adapter implementations
backend/shared/{db.py,constants.py,ids.py,models.py,retention.py,actor.py,errors.py}
backend/config/{databases.py,settings.py,errors.py,celery.py}
backend/pyproject.toml           ← 21 import-linter contracts
backend/apps/*/migrations/*.py   ← your DDL
backend/tests/{domain,api,worker,architecture,e2e}/
frontend/app/                    ← 25+ routes
frontend/components/ frontend/styles/tokens.css frontend/lib/api/ (GENERATED)
frontend/tests/ frontend/e2e/
docs/adr/ADR-0025.md
Makefile                         ← all the gates
.github/workflows/ci.yml
presentation/ai-dlc-journey.html ← your own viva narrative — READ THIS LAST
```

---

## 9. Revision checklist (the night before)

- [ ] The 60-second version (§0) — **say it out loud, twice**
- [ ] The BMAD chain: brainstorm → brief → PRD → review → architecture → UX → *(epics skipped)* → FIRE → traceability
- [ ] The FIRE chain: intent → work item → run; and inside a run: plan → execute → test → review → walkthrough
- [ ] Three modes: autopilot (0 gates) / confirm (1) / validate (2); your bias = `balanced`
- [ ] The four numbers: **23 intents, 251 work items, 57 runs, 45 MVP FRs**
- [ ] **AD-3** (schema separation) — Binds / Prevents / Rule / Enforcement / Accepted cost, from memory
- [ ] **AD-7** (idempotent sweep) and **AD-19** (generated contract) — one line each
- [ ] The **three lessons** (§1.3) and **four lessons** (§1.3, Lesson 4)
- [ ] The **two honest admissions**: no Epics/Stories, and no `SPEC.md` — both with the reason
- [ ] The **A-3 → A-25 defect** and how ADR-0025 + the pinned test closed it
- [ ] **DDL vs DML** and where your DDL actually lives (Django migrations)
- [ ] Re-read `presentation/ai-dlc-journey.html` end to end — it *is* your answer

---

*Every path in this document was verified against the repository on 2026-12-15. If an examiner
asks you to prove a claim, open the file — it says what is written here.*
