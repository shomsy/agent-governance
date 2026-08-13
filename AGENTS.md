# AGENTS.md — Rulebook System Repository Contract

Version: 4.0.0
Status: Normative / Local
Scope: `./**`

This repository authors the reusable **Rulebook System**. Its canonical sources live at the repository root in `rulebook/`, `shared-rules/`, `profiles/`, `projects/`, `registry/`, `schemas/`, and `templates/`.

`.agents/` remains a compatibility and project-local operational surface during migration. It is not allowed to become a competing authored source of reusable rules.

## 0) Order Of Precedence

Workers in this repository MUST follow this order:

1. explicit user instruction;
2. this `AGENTS.md`;
3. `rulebook/00-foundation/how-to-use-the-rulebook.md`;
4. the active `rulebook/<stage>/README.md` and its primary `how-to-*` rules;
5. non-weakenable constraints selected from `shared-rules/**`;
6. explicitly selected `profiles/**`;
7. `projects/rulebook-system/project-profile.yaml` and local overrides;
8. active operational state and evidence under `.agents/management/**`;
9. supporting `docs/**`, templates, examples, and migration reports.

The precedence chain MUST NOT reference a path that does not exist.

## 1) Canonical Source Rules

1. Every active procedural rule named `how-to-*.md` MUST have one canonical SDLC home in exactly one of these forms:
   - universal: `rulebook/<numbered-stage>/how-to-*.md`;
   - profile-specific: `profiles/<category>/<profile>/rulebook/<numbered-stage>/how-to-*.md`;
   - project-specific: `projects/<project>/overrides/rulebook/<numbered-stage>/how-to-*.md`.
2. Cross-stage policies MUST live under `shared-rules/` and MUST NOT be named `how-to-*`.
3. Profiles and projects MUST mirror the canonical SDLC rather than inventing a second process taxonomy.
4. Project-specific deviations MUST live under the matching project override stage or in the adopting project.
5. A rule may be referenced many times but authored once.
6. `.agents/.rules/` is a compatibility projection until compiler cutover; it MUST NOT be edited as the new canonical truth.
7. Legacy paths MUST be mapped in `migrations/mappings/` before deletion or archival.

## 2) Structural Change Contract

A structural rule change is complete only when all affected surfaces agree:

- canonical source path;
- lifecycle ownership;
- registry entry;
- schema or template when relevant;
- migration mapping;
- compatibility projection or explicit compatibility status;
- README and adoption guidance;
- structural validation.

Broken links, stale precedence paths, and duplicate authored truth are governance bugs.

## 3) Validation

The canonical validation entrypoint is:

```bash
make validate
```

At minimum it MUST check lifecycle stages and order, canonical `how-to-*` placement, empty rule files, duplicate registry IDs, registry paths, and migration destinations.

No green claim may be made when the validation entrypoint was not executed successfully. A tooling outage must be reported as a blocker, not converted into assumed success.

## 4) Current Migration Constraints

- Repository identity is Rulebook System.
- The filesystem checkout directory may temporarily remain named `agent-harness`.
- `governance/`, `.agents/governance/`, and `.agents/.rules/` contain legacy or compatibility material that still requires classified migration.
- Existing evidence and management state remain operational history and must not be discarded during source reorganization.

## 5) Completion Criteria

A change is complete only when:

1. one canonical source exists for each active rule;
2. lifecycle placement is defensible;
3. shared and profile boundaries are not blurred;
4. project-specific content has not leaked into reusable law;
5. migration state is honest;
6. validation and evidence support every completion claim.

## 6) Offload Output Contract

Final user-facing responses must include one short offload note:

- either a concrete recommendation, or
- `No offload recommended for this step.`
