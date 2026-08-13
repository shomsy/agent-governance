# Rulebook System Migration Status

Date: 2026-07-13
Branch: `refactor/rulebook-system`
Checkout path: `/home/shomsy/projects/agent-harness`
Canonical product identity: `rulebook-system`

## Implemented In This Slice

- The repository-facing product identity is Rulebook System.
- The canonical SDLC tree exists from `00-foundation` through `120-save-the-proofs` in increments of ten.
- All nine authored `how-to-*` files discovered under the active local `.agents/governance` and `.agents/templates` surfaces were moved into one primary lifecycle stage.
- Two documentation procedures were promoted from the frozen baseline into `20-see-the-system`.
- Static filename inspection found 12 canonical `how-to-*` files under `rulebook/`.
- Static filename inspection found no `how-to-*` files under active `shared-rules/`, `profiles/`, `tooling/`, or `docs/` surfaces.
- Essential cross-stage governance, naming, review, evidence, and execution rules were promoted into `shared-rules/`.
- PolyMoly's reusable learning doctrine was inspected from its actual source and promoted into:
  - `shared-rules/documentation/architecture-documentation-standard.md`;
  - `shared-rules/documentation/mermaid-standard.md`;
  - `shared-rules/documentation/learning-by-doing-standard.md`;
  - `profiles/purposes/learning.md`.
- PolyMoly-specific commands, CI codes, mandatory colors, English-only policy, universal 400-word threshold, and universal 14-heading enforcement were deliberately not promoted as global law.
- Existing local Node.js, MCP example, and reviewer profiles were promoted into root `profiles/`.
- Lifecycle, rule, shared-rule, profile, project, alias, and migration registries exist.
- Initial JSON schemas and authoring templates exist.
- Homer, PolyMoly, AvaX, and Rulebook System have explicit migration or adoption records.
- A standard-library Python structural validator, unit tests, and `make validate` entrypoint were written.
- The checkout was moved off `main` onto `refactor/rulebook-system` by updating Git refs after command execution repeatedly timed out.

## Static Evidence

The repository tree confirms the numbered lifecycle, shared-rule categories, profile categories, project records, registries, schemas, templates, migration files, architecture docs, and validator sources exist at their declared paths.

Static inspection is not equivalent to executing the validator or test suite.

## Not Yet Proven Or Complete

- `make validate` has not produced a successful execution result in this session.
- H-Mechanic direct commands, admin commands, project task execution, and test execution timed out before returning output. Queue diagnostics reported `pending=29` and `running=0`, so no worker was processing the submitted validation work.
- Homer validation was rejected because no active target-matching Control Room plan exists for this repository.
- No Git commit was created because Git command execution is unavailable.
- The physical checkout directory is still `/home/shomsy/projects/agent-harness`; it has not been atomically renamed to `/home/shomsy/projects/rulebook-system`.
- `.agents/.rules` remains a compatibility baseline and has not yet been regenerated from the new canonical sources.
- The parallel root `governance/` tree and full legacy project copies under `projects/` have not yet been fully classified, deduplicated, or archived.
- All frozen profiles have not yet been promoted into root `profiles/`.
- Installer, compiler, adapters, CI workflows, merged snapshots, and old path references still require a dedicated compatibility migration.
- `rulebook/20-see-the-system/how-to-architecture.md` retains a large conversational draft wrapper and remains registered as `needs-editorial-cleanup`.
- AvaX rule inventory remains pending.

## Exact Current Status

The new canonical structure and first governed migration slice are implemented at file level. Runtime validation, commit proof, compatibility cutover, physical repository rename, and full rule consolidation remain open.

## Next Safe Slice

1. Restore a functioning command/task runner.
2. Run `make validate` and repair every reported issue.
3. Inspect the Git diff and commit the migration slice.
4. Migrate installer/compiler/CI references to root registries.
5. Generate `.agents/.rules` from canonical sources and validate an adopting project.
6. Only then archive duplicate legacy trees and rename the checkout directory atomically.
