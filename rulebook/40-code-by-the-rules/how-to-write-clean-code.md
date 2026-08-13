---
ruleId: RB-40-WRITE-CLEAN-CODE
stage: 40-code-by-the-rules
status: active
owner: rulebook-system
sourceMigration: .agents/governance/standards/coding/how-to-clean-code.md
---

# How To Write Clean Code

## Purpose

Implement the smallest correct change so its intent, ownership, side effects, contracts, and failure behavior remain easy to understand and change.

## Required Shared Rules

- `shared-rules/coding/clean-code-canon.md`
- `shared-rules/coding/coding-standard.md`
- `shared-rules/coding/naming-standard.md`

Load the selected language, framework, architecture, and project profiles before writing code.

## Procedure

1. Identify the real owner of the requested behavior.
2. State the observable behavior, invariants, inputs, outputs, side effects, and failure cases.
3. Write or identify the test or proof that protects the behavior.
4. Implement the smallest safe delta in the owning flow or capability.
5. Use names that reveal responsibility and exact action.
6. Keep orchestration visible and isolate external effects at clear boundaries.
7. Avoid speculative abstractions, generic buckets, hidden state, magic fallbacks, and unrelated refactoring.
8. Preserve public contracts unless an explicit migration changes them.
9. Refactor locally only when the result is easier to read and remains protected by proof.
10. Run the relevant validation and inspect the final diff for accidental scope expansion.

## Decision Rules

- Prefer correctness over elegance.
- Prefer explicit code over clever code.
- Prefer local duplication over a false shared abstraction.
- Prefer a slightly longer readable flow over fragmented micro-functions.
- Prefer project conventions unless they create a proven safety or clarity problem.
- Measure before adding performance complexity.

## Failure Conditions

The implementation is not clean when it hides important mutation, creates a second owner, introduces a vague abstraction, changes behavior silently, or requires comments to explain confusing structure.

## Completion Check

A reviewer can identify what changed, why it belongs there, which behavior proves it, what can fail, and what future change surface was affected without reconstructing the whole repository.
