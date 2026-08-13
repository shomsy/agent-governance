---
ruleId: RB-50-DOGFOOD-PRODUCT
stage: 50-prove-it-works
status: active
owner: rulebook-system
sourceProjects: [polymoly]
---

# How To Dogfood A Product

## Purpose

Validate a feature, fix, or improvement through the same public surface and workflow used by a real user.

Dogfooding complements tests. It does not replace them.

## Procedure

1. Identify the real user job and supported public entrypoint.
2. Create or select a representative real project or dataset.
3. Perform the complete user journey through the shipped surface.
4. Observe output, errors, latency, help, exit status, and recovery guidance.
5. Exercise at least one failure and rollback or containment path.
6. Capture evidence through the product's canonical evidence mechanism.
7. Compare documentation and help against observed behavior.
8. Record every hidden prerequisite, confusing step, boundary leak, or documentation mismatch.

## Boundary Rules

The public surface receives and delegates. Decision owners decide. External mutation boundaries mutate. Evidence owners record. Dogfooding must not bypass these layers merely to obtain a green result.

## Completion Check

A real user can complete the intended job without tribal knowledge, the documented commands behave as written, failure is understandable, recovery works, and retained evidence supports the claim.