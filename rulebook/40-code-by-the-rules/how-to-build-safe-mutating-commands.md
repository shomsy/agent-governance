---
ruleId: RB-40-SAFE-MUTATING-COMMANDS
stage: 40-code-by-the-rules
status: active
owner: rulebook-system
sourceProjects: [polymoly]
---

# How To Build Safe Mutating Commands

## Purpose

Implement commands that change external or durable state without surprising the user or leaving the system unrecoverable.

## Required Safety Shape

A mutating command must explicitly address:

1. **Preview:** show the intended change without mutation.
2. **Confirmation:** require deliberate approval for risky actions; default to refusal.
3. **Rollback or containment:** create a durable restoration or containment path before mutation.
4. **Evidence:** record inputs, timing, result, exit status, and artifacts without secrets.
5. **Failure model:** return a clear non-zero failure, preserve diagnostic state, and provide recovery guidance.

## Implementation Rules

- Preview and apply must use the same decision source.
- Non-interactive execution must require explicit approval input.
- Rollback state must survive process failure when durable mutation occurs.
- Timeouts and cancellation must be explicit for external operations.
- Partial failure must not be silently treated as success.
- Unsafe bypasses must be explicit, visible, recorded, and prohibited for ordinary production use.
- Secrets and sensitive values must not appear in logs or evidence.

## Validation

Test preview purity, default refusal, explicit approval, successful mutation, rollback, timeout, partial failure, evidence on success and failure, and secret redaction.

Other stages reference this rule for focused security review, release readiness, shipment, and evidence preservation.