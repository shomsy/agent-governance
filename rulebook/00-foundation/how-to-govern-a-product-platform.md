---
ruleId: RB-00-PRODUCT-PLATFORM-GOVERNANCE
stage: 00-foundation
status: active
owner: rulebook-system
sourceProjects: [polymoly]
---

# How To Govern A Product Platform

## Purpose

Define how public surfaces, product flows, system decisions, reusable capabilities, mutation boundaries, and evidence owners relate across a product platform.

## Procedure

1. List every public surface and its input contract.
2. Assign one owner for interpreting the user job.
3. Assign one owner for each system decision.
4. Identify reusable capabilities used by several flows.
5. Put host, filesystem, network, Git, runtime, and other external mutation behind explicit boundaries.
6. Define one canonical evidence owner and format.
7. Define the stable product language used by help, errors, docs, code, and evidence.
8. Define proof requirements for production-ready claims.
9. Review significant changes against the as-built flow and ownership map.

## Non-Negotiable Boundaries

- Public surfaces receive and delegate; they do not silently own business policy.
- Decision flows do not bypass mutation boundaries.
- Mutation boundaries do not invent product decisions.
- Durable or externally visible changes leave evidence.
- Duplicate owners for the same decision or state are architecture defects.

## Completion Check

For every major user journey, another person can point to the receiving surface, decision owner, mutation boundary, evidence artifact, failure behavior, and validation gate.