---
ruleId: RB-30-DESIGN-PATTERNS
stage: 30-make-a-plan
status: active
owner: rulebook-system
sourceProjects: [polymoly]
---

# How To Choose Design Patterns

## Purpose

Choose the smallest pattern that relieves a demonstrated design pressure without hiding the system's real behavior.

## Procedure

1. Name the concrete pressure: sequencing, lifecycle transitions, retries, construction, external translation, or runtime variation.
2. Describe the simplest implementation without a named pattern.
3. Use a pattern only when the simple implementation is materially weaker.
4. State the complexity cost introduced by the pattern.
5. Define its ownership boundary and how it composes with surrounding flows.
6. Record alternatives and consequences when the decision affects several modules or public behavior.
7. Define evidence that will show whether the pattern helped.

## Common Decisions

- Pipeline: ordered, independently testable stages.
- State machine: explicit lifecycle states and valid transitions.
- Idempotency: retriable operations that converge on the same state.
- Builder: construction with many optional inputs and validation at build time.
- Adapter: translation across an external interface boundary.
- Strategy: multiple explicit implementations selected at runtime.

## Rejection Rules

Do not add a pattern because it is fashionable, because a framework encourages it, or because it makes the tree look sophisticated. Reject patterns whose boundary is unclear, whose cost exceeds the pressure, or whose behavior can be expressed more honestly with direct code.

## Validation

The reviewer must be able to answer what pressure the pattern relieves, why a simpler shape is insufficient, what complexity was added, and what test or operational evidence proves the choice.