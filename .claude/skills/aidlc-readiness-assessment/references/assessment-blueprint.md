# Assessment blueprint

Select questions based on the participant's explanations and the remaining time. These are prompt ideas, not a fixed exam. Ask in your own conversational wording and use a concrete work scenario when useful.

## Foundations (all modes)

1. Intent and acceptance: A generated feature works but solves the wrong problem. What should have been clarified, and how would you know the outcome is right?
2. Context: What project context would you give an agent for a bounded change, and how would you decide what is irrelevant?
3. Human judgment: Which decisions should stay with accountable people, and how do you handle uncertain or conflicting requirements?
4. Decomposition: Explain how you would split a cross-cutting feature into reviewable units and order dependencies.
5. Verification: An agent says “done.” What evidence do you need at unit, integration, and user-outcome levels? What does a passing check not prove?
6. Feedback loop: Describe what happens when a relevant check fails. How do you prevent a false success report?
7. Guardrails: How would you bound access and side effects while still letting an agent do useful work?
8. Quality gates: Give an example of a gate, its evidence, owner, and PASS/HOLD/REVISE decision.
9. Shared domain: How would you resolve different meanings of the same business term across teams?
10. Reflection: Which AI-DLC practice would most improve the participant's current workflow, and why?

## AWS AI-DLC extension (`aws`)

1. Explain the lifecycle at a high level: Initialization, Ideation, Inception, Construction, and Operation. What decisions/evidence belong at a phase boundary?
2. Scenario: a stakeholder proposes a campus notice service. How do you clarify intent, scope, assumptions, feasibility, and approval before building?
3. For an existing undocumented service, what would reverse engineering establish, and what would it not decide?
4. Explain how requirements/design become Units of Work. What makes a unit ready and verifiable?
5. How should human review/approval work when AI proposes requirements or design?
6. What is the difference between using AWS AI-DLC and deploying the resulting classroom application to AWS?
7. Give a construction example with a tight feedback loop and evidence for completion.
8. What operational readiness, monitoring, or learning should happen after release?

## SpecsMD AI-DLC extension (`specsmd`)

1. Explain the roles of Master, Inception, Construction, and Operations agents in the SpecsMD flow. What remains a human responsibility?
2. Where do intent, requirements, and system context help later work stay aligned? Describe how you would review AI-proposed requirements.
3. Explain a Bolt/Work Unit style breakdown (use the installed project's terminology if known): outcome, dependencies, boundaries, and completion evidence.
4. Distinguish an agent instruction entered in chat from a shell command run in a project terminal. Give an example of each.
5. How would you use build/test/verify steps and report evidence without treating agent confidence as proof?
6. SpecsMD vs Spec Kit: what would you check before using commands or artifacts from either ecosystem?
7. In an operations or release scenario, which actions need an accountable human decision and why?
8. Given a generated change, explain how you would trace it to approved intent and acceptance criteria.

## Optional short quiz

Use at most one set of 3–5 items, then ask the participant to explain their choices. Prefer creating new scenario-based items from the blueprint. Never include the answer key before the participant responds. A quiz supplements, but does not replace, open-ended evidence.

