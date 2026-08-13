---
ruleId: RB-00-PROJECT-RULEBOOK
stage: 00-foundation
status: active
owner: rulebook-system
sourceMigration: .agents/templates/how-to-write-project.md
---

# How To Write A Project Rulebook

## Purpose

Create the project-local contract that selects reusable Rulebook System procedures and profiles, then declares only genuine project-specific constraints and deviations.

## Core Rule

A project rulebook extends the reusable Rulebook System. It must not copy the reusable rule corpus or silently weaken shared safety floors.

## Required Inputs

- project name and repository path;
- project type and delivery shape;
- active languages, frameworks, and runtimes;
- architecture model and system boundaries;
- canonical development, validation, release, and recovery commands;
- project-specific risks, evidence paths, and exceptions.

## Procedure

1. Create `projects/<project>/project-profile.yaml` in Rulebook System, or the equivalent local profile in the adopting repository.
2. Select the required lifecycle stages from `registry/lifecycle.yaml`.
3. Select purpose, language, framework, architecture, project-type, work-mode, role, and overlay profiles by stable IDs.
4. Create a small project-local contract such as root `AGENTS.md`.
5. Declare the exact canonical development, test, validation, release, rollback, and recovery entrypoints.
6. Declare project-specific architecture, naming, runtime, security, testing, and evidence constraints.
7. Put detailed local deviations under `projects/<project>/overrides/` or the adopting project's local rule directory.
8. Reference reusable rule IDs and paths instead of copying their text.
9. Record explicit exceptions using `shared-rules/governance/exception-policy.md`.
10. Validate that every referenced rule, profile, and command exists.

## Project Contract Shape

The project-local contract should state:

1. project identity and purpose;
2. applied Rulebook System version;
3. selected lifecycle stages;
4. selected profiles and overlays;
5. project architecture and ownership boundaries;
6. local naming and structure rules;
7. runtime and execution constraints;
8. validation and release entrypoints;
9. evidence locations;
10. explicit exceptions and their expiry conditions.

## Precedence

```text
explicit user instruction
→ project-local contract
→ active Rulebook System lifecycle procedure
→ shared non-weakenable floors
→ selected reusable profiles
→ project-local overrides
→ supporting documentation
```

A project override may narrow reusable behavior. It may not silently weaken security, integrity, destructive-operation, or evidence floors.

## Anti-Duplication Rules

- Do not copy complete reusable rules into the project.
- Do not create local synonyms for existing rule IDs.
- Do not put product-specific commands or paths into global reusable rules.
- Do not use a project profile to hide an unresolved conflict with shared law.
- Do not retain an installed projection as the only editable source.

## Validation

A project rulebook is valid only when:

- all declared IDs and paths resolve;
- selected profiles are actually relevant to the repository;
- local commands exist;
- project-specific constraints are concrete rather than placeholders;
- no required safety floor is weakened silently;
- generated or installed rule projections identify their canonical source.

## Completion Check

Another worker must be able to determine the active lifecycle stage, applicable rules, project-specific differences, validation command, and evidence destination without guessing.
