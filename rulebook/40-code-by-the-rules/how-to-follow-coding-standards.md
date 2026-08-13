---
ruleId: RB-40-FOLLOW-CODING-STANDARDS
stage: 40-code-by-the-rules
status: active
owner: rulebook-system
sourceMigration: .agents/governance/standards/coding/how-to-coding-standards.md
---

# How To Follow Coding Standards

## Purpose

Resolve and apply the full coding contract for one change without loading irrelevant rules or inventing conventions.

## Required Shared Rules

- `shared-rules/coding/coding-standard.md`
- `shared-rules/coding/naming-standard.md`
- `shared-rules/governance/quality-gates.md`

## Procedure

1. Resolve the active lifecycle stage, project contract, language profiles, framework profiles, architecture profiles, and overlays.
2. Identify the owning flow, capability, public surface, configuration boundary, or foundation primitive.
3. State the behavior, invariants, state ownership, side effects, error posture, and compatibility obligations.
4. Apply the shared coding standard and then the more specific selected profiles.
5. Keep dependencies, configuration, state, and effects inside their declared boundaries.
6. Keep generated artifacts separate from authored truth.
7. Add or update tests and machine checks proportional to the risk.
8. Run formatter, linter, static analysis, tests, and project-specific validation.
9. Review the final change against naming, ownership, public-contract, security, and evidence rules.
10. Record any explicit exception rather than silently violating the standard.

## Conflict Rule

Project-local rules may narrow reusable coding rules. Language and framework profiles may specialize syntax and runtime behavior. None may silently weaken shared safety, integrity, security, or evidence floors.

## Completion Check

The implementation obeys the resolved project stack, keeps one owner per responsibility, exposes no accidental behavior change, and has reproducible validation evidence.
