---
ruleId: RB-50-CAPABILITY-COMPLETION
stage: 50-prove-it-works
status: active
owner: rulebook-system
sourceProjects: [polymoly]
---

# How To Complete A Capability

## Purpose

Prove that a reusable capability is usable, testable, documented, diagnosable, and safe to compose into real flows.

## Completion Contract

A capability is complete only when it has:

1. a clear public contract;
2. a real implementation;
3. deterministic test support such as a fake or controlled adapter where appropriate;
4. validated configuration and safe defaults;
5. an explicit failure model;
6. timeout, cancellation, and retry behavior where external systems are involved;
7. observability and non-mutating diagnostics;
8. tests for behavior and documented failure paths;
9. flow-facing documentation;
10. evidence that a real caller can use it successfully.

## Composition Rules

- Flows orchestrate capabilities.
- Capabilities expose narrow contracts and avoid direct dependence on unrelated concrete capabilities.
- External mutation belongs behind an explicit execution or adapter boundary.
- Global mutable state is forbidden unless the architecture explicitly owns and controls it.

## Validation

Exercise the public contract through a real flow or representative integration path. Confirm behavior, errors, cancellation, configuration validation, diagnostics, documentation accuracy, and observable output.

A capability with code but no proof is incomplete. A capability with tests but no usable integration path is also incomplete.