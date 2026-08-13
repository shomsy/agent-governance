---
ruleId: RB-00-USE
stage: 00-foundation
status: active
owner: rulebook-system
---

# How To Use The Rulebook

## Purpose

Resolve the smallest complete rule pack required for a task without duplicating rules or improvising governance.

## Procedure

1. Read the adopting repository's root `AGENTS.md` or equivalent local contract.
2. Classify the task by its primary lifecycle stage.
3. Read that stage's `README.md` and primary `how-to-*` rules.
4. Load referenced `shared-rules/` that constrain the work.
5. Load only profiles supported by explicit project configuration or strong repository evidence.
6. Load project-specific overrides last.
7. Record the resolved rule IDs and source paths before modifying the project.
8. Keep the resolved set stable for the execution unless a blocker proves that another rule is required.

## Precedence

From highest to lowest:

1. explicit user instruction;
2. project-local safety and product contract;
3. Rulebook System foundation and lifecycle procedure;
4. non-weakenable shared safety, security, and evidence floors;
5. selected profiles;
6. project overrides that do not weaken safety floors;
7. supporting documentation and examples.

## Completion Check

Before execution starts, the worker must be able to state:

- the active lifecycle stage;
- the primary procedural rules;
- the shared constraints;
- the selected profiles;
- the local overrides;
- the validation and evidence obligations.

If that set is unclear, rule resolution is incomplete.
