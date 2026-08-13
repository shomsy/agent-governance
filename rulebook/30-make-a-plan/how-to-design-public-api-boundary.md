---
ruleId: RB-30-PUBLIC-API-BOUNDARY
stage: 30-make-a-plan
status: active
owner: rulebook-system
sourceMigration: .agents/governance/architecture/how-to-architecture-extension.md
---

# How To Design A Public API Boundary

## Purpose

Create a small, stable external surface that protects internal ownership and allows implementation details to evolve safely.

## Required Shared Rule

- `shared-rules/architecture/public-api-boundary-standard.md`

## Procedure

1. Identify the external consumers and the compatibility promise they need.
2. Prove that a dedicated public boundary improves discoverability, safety, or versioning. Do not create one decoratively.
3. List the minimum public entrypoints, contracts, DTOs, value objects, factories, or aliases consumers require.
4. Keep real behavior inside internal flows and capabilities. The public surface receives, normalizes, and delegates.
5. Prevent runtime internals, mutable request state, infrastructure details, service registration, and generic helpers from leaking outward.
6. Define validation, errors, lifecycle guarantees, and compatibility behavior.
7. Define which changes are breaking and how they are versioned or migrated.
8. Document what is public, what is intentionally hidden, and which internal owners perform the work.
9. Review whether the surface can be made smaller without harming usability.
10. Add contract tests or equivalent proof for the supported external behavior.

## Failure Conditions

The boundary is invalid when it owns business logic, exposes internal implementation details, retains request-local state, becomes a dumping ground, or is too broad to document simply.

## Completion Check

An external user can identify the supported entrypoints and guarantees, while an internal maintainer can change implementation details without accidental public breakage.
