---
ruleId: PROFILE-GO-40-SCREAMING-STRUCTURE
stage: 40-code-by-the-rules
status: active
owner: rulebook-system
sourceProjects: [polymoly]
---

# How To Use Screaming Go Structure

## Purpose

Shape Go code so the tree says what the system does rather than which technical pattern or framework is used.

## Rules

- Package directory names are lowercase and describe flows or capabilities.
- Multi-word directories and files use `snake_case`.
- Package declarations match their directories.
- File names state one responsibility.
- Functions use explicit action-and-object names.
- Generic buckets such as `helpers`, `utils`, `common`, `manager`, `logic`, and vague `service` folders are rejected unless the name is genuinely precise.
- Packages have one clear responsibility and form an acyclic dependency graph.
- Conventional Go names such as `main.go`, `doc.go`, and `*_test.go` remain valid.
- Compatibility shims identify themselves with names such as `_compat`, `_bridge`, or `_legacy_adapter`.

## Naming Test

A reader should understand the flow from folder, responsibility from file, and exact action from function without opening the implementation.

## Change Contract

When structure or names change, update package declarations, imports, tests, flow documentation, Mermaid participants, and public references in the same change.

## Review Check

Confirm the tree communicates product behavior, names are honest, no generic buckets remain, package responsibilities are narrow, dependencies are acyclic, and all affected tests and documentation agree.