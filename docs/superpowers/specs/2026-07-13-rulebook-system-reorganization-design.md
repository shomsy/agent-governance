# Rulebook System Reorganization Design

Date: 2026-07-13
Status: Approved by the user in conversation

## Purpose

Rename the product identity from **Agent Harness** to **Rulebook System** and reorganize reusable rules around the canonical Homer SDLC.

The repository becomes the authored source of truth for reusable engineering rules. Projects consume a resolved projection of those rules and add only local overrides.

## Core Model

```text
SDLC stage       = when a procedure is used
how-to rule      = how the stage is performed
shared rule      = constraint that applies across stages
profile          = contextual specialization
project override = local deviation or extension
```

## Canonical Lifecycle

Folder numbers express execution order, not priority. Gaps of ten are intentional so future stages can be inserted without renaming existing paths.

```text
00-foundation
10-what-we-want
20-see-the-system
30-make-a-plan
40-code-by-the-rules
50-prove-it-works
60-review-the-code
70-fix-the-problem
80-improve-the-code
90-secure-the-code
100-prepare-to-ship
110-ship-the-code
120-save-the-proofs
```

## Canonical Repository Surfaces

- `rulebook/`: all procedural `how-to-*` rules, each with one primary SDLC home.
- `shared-rules/`: cross-stage policies, standards, invariants, and vocabulary.
- `profiles/`: language, framework, architecture, project-type, purpose, work-mode, and overlay specialization.
- `projects/`: project manifests and explicit local override maps.
- `registry/`: machine-readable lifecycle, rule, profile, project, alias, and migration indexes.
- `schemas/`: JSON schemas for registry and project contracts.
- `templates/`: authored templates for new rules and project adoption.
- `tooling/`: validation, resolution, compilation, installation, and migration tools.
- `docs/`: system architecture and adoption documentation.
- `migrations/`: source inventories, old-to-new mappings, duplicate decisions, and migration reports.
- `archive/`: deprecated or superseded authored material that must remain historically inspectable.
- `.agents/`: compatibility and installed-project projection, not the new authored source of truth.

## Placement Rules

1. Every `how-to-*.md` has exactly one canonical path under `rulebook/<stage>/`.
2. A rule may be referenced by several stages but may not be duplicated.
3. Policies that constrain several stages belong under `shared-rules/` and must not use `how-to-*` naming.
4. Stack-specific material belongs under `profiles/`.
5. Project-specific material belongs under `projects/<project>/overrides/` or in the adopting repository.
6. `.agents/.rules/` is a generated or compatibility projection and must not become a competing authored truth.
7. Legacy paths must be mapped before removal. Broken precedence links are migration failures.

## Migration Strategy

The migration is staged to avoid destroying reusable knowledge:

1. Establish the new canonical tree, lifecycle registry, schemas, templates, and validation tooling.
2. Move existing authored `how-to-*` rules into their primary SDLC stages.
3. Promote stable cross-stage rules into `shared-rules/`.
4. Move profile material into root `profiles/`.
5. Record every old path in `migrations/mappings/old-to-new-rules.yaml`.
6. Retain `.agents/` as a compatibility projection until installers and consuming projects resolve the new source directly.
7. Remove duplicate and obsolete surfaces only after validation proves no required path is unresolved.

## Compatibility Decision

The filesystem checkout may temporarily remain at `/home/shomsy/projects/agent-harness` while the repository identity, authored source tree, and documentation become Rulebook System. The final directory rename to `/home/shomsy/projects/rulebook-system` is an atomic operator action and must preserve `.git` history.

## Validation Contract

Validation must fail when:

- a lifecycle directory is missing;
- a canonical `how-to-*` rule exists outside `rulebook/`;
- two canonical rules share the same rule ID;
- a registry path does not exist;
- an SDLC order is duplicated or not strictly increasing;
- a project profile references an unknown profile;
- a migrated old path has no destination or explicit archive decision;
- a canonical rule file is empty.

## Success Criteria

- Repository identity is Rulebook System.
- The complete numbered lifecycle exists.
- Existing reusable `how-to-*` rules have one canonical SDLC home.
- Cross-stage rules have a clear shared location.
- The lifecycle and rule indexes are machine-readable.
- A local validation command checks the structural contract.
- Migration state is explicit; no fake claim of complete content migration is made.
