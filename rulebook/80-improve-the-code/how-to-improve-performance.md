---
ruleId: RB-80-PERFORMANCE
stage: 80-improve-the-code
status: active
owner: rulebook-system
sourceProjects: [polymoly]
---

# How To Improve Performance

## Purpose

Improve measured latency, throughput, resource use, or scalability without guessing and without weakening correctness or clarity.

## Procedure

1. Define the user-visible or operational performance problem.
2. Establish a reproducible baseline with representative inputs.
3. Locate the real bottleneck using profiling, tracing, metrics, or controlled experiments.
4. State the target and acceptable regression boundaries.
5. Make the smallest change that addresses the measured cause.
6. Re-run the same benchmark and correctness checks.
7. Test degraded, concurrent, and resource-pressure behavior when relevant.
8. Record the before/after evidence and added complexity.

## Rules

- Do not optimize from intuition alone.
- Do not trade correctness, security, or recoverability for an unproven speed claim.
- Isolate specialized hot-path complexity.
- Keep benchmarks deterministic enough to compare.
- Distinguish latency, throughput, memory, CPU, I/O, startup, and scale limits.

## Completion Check

The result demonstrates a repeatable improvement against the original baseline, no unacceptable regression, and an explicit explanation of the complexity cost.