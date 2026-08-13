# .agents/AGENTS.md — Installed Rulebook Projection Contract

Version: 4.0.0-migration
Status: Normative / Compatibility Projection
Scope: `.agents/**`

The reusable authored source now lives in the Rulebook System root:

- `rulebook/`
- `shared-rules/`
- `profiles/`
- `registry/`
- `schemas/`
- `templates/`

Within an adopting project, `.agents/` remains the installed and project-local working surface. During migration, `.agents/.rules/` represents a frozen compatibility projection of reusable rules.

## Precedence In An Adopting Project

1. root `AGENTS.md` or equivalent project-local contract;
2. installed foundation and active lifecycle procedure;
3. installed shared safety, security, evidence, and integrity floors;
4. selected installed profiles;
5. project-local overrides under `.agents/`;
6. active management state and evidence;
7. supporting project documentation.

## Projection Law

- Do not manually treat `.agents/.rules/` as the upstream authored source.
- Reusable improvements must be promoted to Rulebook System canonical paths and then projected into adopting projects.
- Project-specific behavior remains local and must not be promoted without removing product-specific assumptions.
- Local overrides may narrow reusable behavior but may not silently weaken safety floors.
- Generated and authored artifacts must be clearly distinguishable.

## Current Compatibility State

Installer and compiler cutover to the new root registries is not yet complete. Until that work is proven, existing `.agents/.rules/` content is retained to prevent destructive compatibility loss.

See `.agents/README-RULEBOOK-PROJECTION.md` and `migrations/reports/migration-status.md` in the Rulebook System source repository.
