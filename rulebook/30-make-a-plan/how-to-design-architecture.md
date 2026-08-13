---
ruleId: RB-30-DESIGN-ARCHITECTURE
stage: 30-make-a-plan
status: active
owner: rulebook-system
sourceMigration: .agents/governance/architecture/how-to-architecture.md
---

# How To Design Architecture

## Purpose

Turn an understood system and explicit goal into a target structure with clear ownership, boundaries, flows, dependencies, migration steps, and validation criteria.

## Required Shared Rules

- `shared-rules/architecture/fractal-flow-architecture-standard.md`
- `shared-rules/coding/naming-standard.md`
- `shared-rules/governance/quality-gates.md`

Load security, delivery, data, and stack profiles when the target surface requires them.

## Procedure

1. Restate the problem, goal, scope, constraints, and non-goals.
2. Map the current entrypoints, flows, state owners, side effects, and failure boundaries.
3. Identify the smallest architectural change that makes ownership clearer and change safer.
4. Define the target reading path from system root to flow, owner, unit, and exact action.
5. Separate flow slices, genuinely shared capabilities, configuration, stable public surfaces, and tiny foundational primitives.
6. Keep behavior local until reuse is proven.
7. Define dependency direction and forbidden crossings.
8. Define state ownership, lifecycle, persistence, concurrency, and recovery behavior.
9. Define public contracts and compatibility obligations.
10. Record major tradeoffs in an ADR when alternatives or consequences matter.
11. Plan migration, rollback, validation, evidence, and removal of obsolete structures.
12. Review the target against simplicity, security, operability, and future change cost.

## Architecture Questions

The design must answer:

- What does the system do?
- Which flow owns each behavior?
- Which capability is truly shared?
- Where does state live and who mutates it?
- Which boundaries receive external input?
- What is public and what is internal?
- What fails closed?
- How is the change introduced and reversed?

## Failure Conditions

The design is incomplete when it relies on generic buckets, hidden orchestration, duplicate owners, speculative abstractions, undefined state, or diagrams that do not match the proposed implementation.

## Validation

Prove the design by walking at least one success flow and one failure flow from trigger to visible result. Verify that every proposed folder and unit has one explainable owner and that migration steps preserve a usable system.

## Completion Check

A new engineer must be able to explain the target structure, dependency direction, state ownership, public surface, failure posture, and migration order without guessing.
