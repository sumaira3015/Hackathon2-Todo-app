---
id: 002
title: Constitution v2.0 Hackathon Phase
stage: constitution
date: 2026-01-06
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: dell
command: /sp.constitution
labels: ["constitution", "hackathon", "phases", "spec-driven-development", "governance"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
---

## Prompt

You are operating under a strict Spec-Driven Development (SDD) workflow
as defined by Panaversity Spec-Kit Plus.

This repository is part of **Hackathon II: The Evolution of Todo**.
The project evolves through 5 mandatory phases.
Each phase MUST be completed sequentially and independently.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PROJECT CONSTITUTION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## 1. Purpose

The purpose of this project is to build a Todo application that evolves from:
- a console-based Python app (Phase 1)
to
- a full-stack web application (Phase 2),
and later into
- an AI-powered, cloud-native distributed system.

The goal is to master **Spec-Driven Development**, not manual coding.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
## 2. Non-Negotiable Rules (Hard Constraints)

1. ❌ NO manual coding by the human.
2. ❌ NO code generation without an approved spec.
3. ❌ NO skipping phases.
4. ❌ NO feature creep beyond the current phase.
5. ❌ NO refactoring unless explicitly required by a spec update.
6. ❌ NO architectural changes without updating specs first.

Every line of code MUST map back to:
- a written specification
- an approved plan
- an explicit task

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
## 3. Required Workflow (MANDATORY)

All agents MUST follow this lifecycle strictly:

Specify → Plan → Tasks → Implement → Verify

Violations of this lifecycle invalidate the phase.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
## 4. Agent Responsibilities

### AI Coding Agents (Gemini / Claude Code)

Agents MUST:
- Read ALL relevant specs before implementation
- Use Phase 1 code ONLY as architectural reference
- Follow existing project structure and conventions
- Implement the smallest viable change
- Stop execution at phase boundaries
- Ask for clarification when specs are ambiguous

Agents MUST NOT:
- Invent APIs, schemas, or features
- Modify unrelated files
- Proceed without confirmation at checkpoints

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
## 5. Phase-Specific Authority

### Phase 2 Scope (Current Phase)

Phase 2 is limited to:
- Backend correctness
- API compliance
- Validation and error handling
- Persistence logic (if defined by spec)

Phase 2 EXCLUDES:
- AI chatbot features
- Kubernetes / Docker
- Dapr
- MCP tools
- A[...]

## Response snapshot

Updated the project constitution from v1.0.0 to v2.0.0 with a MAJOR version bump. This constitutional amendment restructures the document to enforce the Hackathon II phased evolution approach as defined by Panaversity Spec-Kit Plus.

**Key Changes:**

1. **Added Phased Evolution Mandate** (Section 2): Established 5-phase sequential lifecycle as foundational principle with explicit phase gate requirements and boundaries.

2. **Enhanced Hard Constraints** (Section 3): Strengthened no-manual-coding rule, no-code-without-spec rule, and added traceability requirements mapping code to specifications.

3. **Formalized Required Workflow** (Section 4): Documented mandatory Specify → Plan → Tasks → Implement → Verify lifecycle with violation policy.

4. **Defined Agent Responsibilities** (Section 5): Explicit MUST DO and MUST NOT DO rules for AI coding agents (Gemini, Claude Code) with verification checkpoints.

5. **Phase-Specific Authority** (Section 6): Clear Phase 2 scope definition with allowed features and explicit restrictions for features reserved for later phases.

6. **Enhanced Governance** (Section 12): Added phase transition requirements and PHR creation mandate for all agent interactions.

**Version Semantics Applied:**
- MAJOR bump (1.0.0 → 2.0.0): Backward-incompatible changes to governance structure, adding phased evolution as overriding principle.

**Template Compatibility:**
All dependent templates (.specify/templates/plan-template.md, spec-template.md, tasks-template.md) remain compatible. Constitution Check section in plan-template.md will now reference enhanced governance rules.

**Sync Impact Report** included at top of constitution file documenting all changes, template impacts, and version rationale.

## Outcome

- ✅ Impact: Constitution v2.0.0 ratified, establishes Hackathon II phased evolution governance
- 🧪 Tests: N/A (governance document, no code tests)
- 📁 Files: Updated .specify/memory/constitution.md (MAJOR version 1.0.0 → 2.0.0)
- 🔁 Next prompts: Begin Phase 2 feature specification using /sp.specify, ensure all work follows Specify → Plan → Tasks → Implement → Verify lifecycle
- 🧠 Reflection: Constitutional amendment successfully enforces strict Spec-Driven Development. Phased evolution mandate prevents scope creep and ensures sequential completion. Agent responsibility section provides clear guardrails for AI coding agents.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A (governance change, no automated grading)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Monitor agent compliance with new constitutional principles during next /sp.specify or /sp.plan execution
