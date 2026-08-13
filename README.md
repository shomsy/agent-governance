# Deprecated: Agent Harness / Rulebook Migration Prototype

> **This repository is deprecated.** The canonical project is now `/home/shomsy/projects/rulebook-system`. See [`DEPRECATED.md`](DEPRECATED.md). Preserve this repository as read-only migration history.

## Historical README

# Rulebook System

Rulebook System is a reusable, project-agnostic source of engineering procedures, shared constraints, contextual profiles, project overrides, and machine-verifiable rule indexes.

Its main purpose is to make software work understandable and repeatable. It can govern production work, but it also supports learning-by-doing: the rules can require diagrams, plain explanations, runtime stories, failure paths, and self-checks while a system is being built.

> The repository identity is now **Rulebook System**. The current checkout directory is temporarily still `/home/shomsy/projects/agent-harness`; the physical directory rename is a separate atomic Git-preserving operator action.

## Core Model

```text
rulebook/       how a specific SDLC stage is performed
shared-rules/   constraints that apply across stages
profiles/       specialization by purpose, stack, architecture, or work mode
projects/       project adoption manifests and local deviations
registry/       machine-readable map of lifecycle, rules, profiles, and projects
schemas/        validation contracts
docs/           examples and explanations; never hidden canonical truth
.agents/        compatibility and installed-project projection during migration
```

## Canonical SDLC

Folder numbers define execution order, not importance. Increments of ten leave room for future stages.

```text
rulebook/
├── 00-foundation/
├── 10-what-we-want/
├── 20-see-the-system/
├── 30-make-a-plan/
├── 40-code-by-the-rules/
├── 50-prove-it-works/
├── 60-review-the-code/
├── 70-fix-the-problem/
├── 80-improve-the-code/
├── 90-secure-the-code/
├── 100-prepare-to-ship/
├── 110-ship-the-code/
└── 120-save-the-proofs/
```

Start with [`rulebook/00-foundation/how-to-use-the-rulebook.md`](rulebook/00-foundation/how-to-use-the-rulebook.md).

## Placement Law

- Every active procedural `how-to-*.md` rule has one canonical home under one `rulebook/<stage>/` directory.
- A rule may be referenced by several stages but is authored once.
- Cross-stage policies do not use `how-to-*` names and belong in `shared-rules/`.
- Language, framework, architecture, purpose, project-type, and work-mode specialization belongs in `profiles/`.
- Project-specific deviations belong in `projects/<project>/overrides/` or the adopting project's local contract.
- `.agents/.rules/` is a compatibility projection, not a competing authored source.

## Learning-By-Doing

Select [`profiles/purposes/learning.md`](profiles/purposes/learning.md) when the goal is to learn the system while building it. This profile requires simple explanations, real triggers, ordered flows, state changes, Mermaid where useful, failure paths, debugging entry points, and self-checks.

The success test is that the learner can redraw and explain the system independently—not that a document reached a word count.

## Known Project Records

- `projects/homer/`: source of the canonical lifecycle ordering.
- `projects/polymoly/`: known source of learning and architecture-documentation rules.
- `projects/avax/`: rule inventory still pending.
- `projects/rulebook-system/`: this repository's own adoption contract.

## Validation

```bash
make validate
```

The validator checks required lifecycle stages, ordering, canonical rule placement, empty rules, registry IDs, registry paths, and migration destinations.

## Migration State

The new canonical tree and first rule migration slice are present. Compatibility surfaces, installer/compiler path changes, frozen-profile promotion, full duplicate cleanup, and the physical root-directory rename remain explicit follow-up work.

See [`migrations/reports/migration-status.md`](migrations/reports/migration-status.md) for the exact proven and unproven scope.
