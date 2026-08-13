---
ruleId: RB-10-PRODUCT-LANGUAGE
stage: 10-what-we-want
status: active
owner: rulebook-system
sourceProjects: [polymoly]
---

# How To Define Product Language

## Purpose

Create a stable vocabulary that connects user intent, system ownership, commands, evidence, and failure behavior.

## Procedure

For each important term, define:

1. what it means;
2. where it is valid;
3. who owns it;
4. what it does not own;
5. which user action or command uses it;
6. which flow or capability implements it;
7. which invariant depends on it;
8. which evidence proves its state or result.

## Rules

- One concept uses one canonical name.
- Do not introduce terms that have no owner or observable behavior.
- Public help, errors, documentation, APIs, evidence, and code should use the same vocabulary where they refer to the same concept.
- A project-specific vocabulary remains in the project profile or glossary; only the method is universal.

## Validation

A new contributor can explain each term, locate its owner, identify where it appears publicly, and distinguish it from neighboring concepts without relying on synonyms or tribal knowledge.