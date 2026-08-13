---
ruleId: RB-90-SECURE-BOUNDARIES
stage: 90-secure-the-code
status: active
owner: rulebook-system
sourceProjects: [polymoly]
---

# How To Secure System Boundaries

## Purpose

Identify and harden every place where data, authority, code, identity, secrets, or state crosses between trust zones.

## Procedure

1. Identify external actors and protected assets.
2. Draw the trust boundary and every allowed entrypoint.
3. Define accepted input, identity, authorization, and integrity checks.
4. Define what the boundary may read, write, execute, or forward.
5. Apply least privilege and safe defaults.
6. Define timeout, rate, size, and resource limits.
7. Define explicit failure and refusal behavior.
8. Prevent secret leakage in output, logs, errors, and evidence.
9. Test malformed, unauthorized, replayed, oversized, and unavailable-dependency cases.
10. Record residual risk and evidence.

## Rules

- Validate before crossing inward.
- Fail closed when identity, policy, or mandatory configuration is missing.
- Keep mutation and privilege escalation explicit.
- Do not mix product decision logic into low-level boundary adapters.
- Do not let trusted internal naming substitute for actual authorization.

## Completion Check

The boundary diagram, code, tests, runtime permissions, logs, and recovery behavior agree on what is trusted, what is rejected, and what happens when validation fails.