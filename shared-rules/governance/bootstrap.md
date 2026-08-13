---
ruleId: SR-GOV-BOOTSTRAP
category: governance
status: active
owner: rulebook-system
---

# Rulebook Bootstrap Contract

## Purpose

Define the mandatory startup sequence before a worker performs software work under Rulebook System governance.

## Bootstrap Sequence

1. Read the project's root contract (`AGENTS.md` or declared equivalent).
2. Read `rulebook/00-foundation/how-to-use-the-rulebook.md` from the installed or referenced Rulebook System version.
3. Classify the task into one primary lifecycle stage.
4. Resolve the stage path through `registry/lifecycle.yaml`.
5. Load the stage README and registered primary `how-to-*` rules.
6. Load required non-weakenable constraints from `shared-rules/`.
7. Load only explicitly declared or strongly evidenced profiles from `profiles/`.
8. Load project-specific overrides last.
9. Read current project management state and known blockers.
10. Freeze and record the resolved rule IDs and paths for the execution.
11. Perform the work.
12. Validate, review, and save evidence according to the active lifecycle path.

## Missing Context

If project declarations are incomplete:

- do not invent profiles;
- apply the generic lifecycle procedure and non-weakenable safety floors;
- classify the state as incomplete or yellow;
- record the missing declaration as project governance debt;
- stop when the missing context prevents a safe decision.

## Projection Rule

In an adopting project, reusable rules may be installed under `.agents/.rules/` or resolved from an external Rulebook System checkout. The installed path is a projection. The canonical authored path and version must remain traceable.

## Completion Check

Bootstrap is complete only when the worker can state the active stage, primary rules, shared constraints, profiles, overrides, validation entrypoint, and evidence obligation without guessing.
