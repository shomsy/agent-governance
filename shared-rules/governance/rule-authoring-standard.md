---
ruleId: SR-GOV-AUTHORING
category: governance
status: active
owner: rulebook-system
---

# Rule Authoring Standard

## Purpose

Define how reusable Rulebook System artifacts are written, placed, changed, and retired without duplicate truth.

## Placement Matrix

| Need | Canonical location |
|---|---|
| step-by-step procedure owned by one SDLC stage | `rulebook/<stage>/how-to-*.md` |
| cross-stage policy, invariant, or vocabulary | `shared-rules/<category>/` |
| purpose, language, framework, architecture, project-type, work-mode, role, or overlay specialization | `profiles/<category>/` |
| known project adoption and deviations | `projects/<project>/` |
| machine-readable identity and path map | `registry/` |
| validation contract | `schemas/` |
| authoring blueprint | `templates/` |
| migration source, decision, mapping, or report | `migrations/` |
| retired authored material | `archive/` |
| installed or project-local projection | `.agents/` in the adopting project |

## One Canonical Home

- Every active rule has one canonical path and one stable ID.
- A rule may be referenced from several stages but must not be copied.
- A project-local rule is promoted only after project names, paths, and product assumptions are removed without making the rule vague or false.
- Generated output must identify its authored source and must not become the hidden editable truth.

## Naming

- Procedures use `how-to-<exact-action>.md`.
- Shared constraints use policy, standard, contract, model, or vocabulary names rather than `how-to-*`.
- Names must describe the owned behavior, not the document's prestige.
- One concept uses one name across rules, registry entries, diagrams, templates, and tooling.

## Authoring Rules

- Start with purpose and scope.
- State when the rule applies.
- Name required inputs and outputs.
- Use deterministic steps for procedures.
- Use observable constraints for policies.
- Explain failure, recovery, validation, evidence, and completion.
- Use `MUST`, `SHOULD`, and `MAY` only when enforcement intent is real.
- Reference real paths, commands, artifacts, and IDs.
- Separate normative law from examples and teaching analogies.

## Change Contract

When a rule path or ID changes, update in the same change:

- registry entries;
- lifecycle or profile references;
- project manifests;
- templates and schemas when affected;
- installer, resolver, compiler, and projection paths;
- migration mapping;
- README and architecture docs;
- validation tests.

A path change hidden inside prose is a governance bug.

## Anti-Duplication Test

Before creating a rule, answer:

1. Does an existing rule already own this behavior?
2. Can the existing rule absorb the change without becoming incoherent?
3. Is this genuinely cross-stage, or does it have one primary lifecycle owner?
4. Is the difference reusable, profile-specific, or project-local?
5. What automated check prevents the new truth from drifting?

Prefer subtraction and consolidation over adding another near-duplicate file.

## Retirement

A rule may be deprecated or archived only when its replacement or retirement decision is registered, live references are migrated, consuming projections can be rebuilt, and validation proves no required path is broken.
