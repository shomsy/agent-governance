# How-To Rule Placement Status

Date: 2026-07-13
Status: file-level placement complete; command validation blocked

## Placement Contract

- Universal procedure: `rulebook/<stage>/how-to-*.md`
- Profile procedure: `profiles/<category>/<profile>/rulebook/<stage>/how-to-*.md`
- Project procedure: `projects/<project>/overrides/rulebook/<stage>/how-to-*.md`
- Templates are not active rules and must not masquerade as lifecycle procedures.

## Inventory Covered

- 17 PolyMoly source rules
- 7 AvaX source rules
- 5 frozen `.agents/.rules` compatibility copies
- existing Rulebook System canonical rules
- one scaffold template renamed out of the active rule namespace

Every inventoried source has a target in `migrations/mappings/how-to-rule-placement.yaml`.

## Current Canonical Count

Static filename search found 29 active `how-to-*` files across the three allowed SDLC forms:

- universal root rulebook rules;
- Go and PHP profile rules;
- PolyMoly and AvaX project override rules.

## Legacy How-To Cleanup

Deleted frozen compatibility copies:

- `.agents/.rules/governance/standards/coding/how-to-coding-standards.md`
- `.agents/.rules/governance/standards/documentation/how-to-document-flow.md`
- `.agents/.rules/governance/standards/documentation/how-to-document.md`
- `.agents/.rules/governance/standards/review/how-to-code-review.md`
- `.agents/.rules/governance/standards/review/how-to-strict-review.md`

Static searches found zero remaining `how-to-*` files under:

- `.agents/`
- root `governance/`
- `scaffolds/`

## Validation Blocker

The structural validator and tests were updated for universal, profile, and project SDLC paths. `make validate` could not return a result because the H-Mechanic task runner timed out.

No green test claim is made.

## Why Entire Legacy Folders Were Not Deleted

`.agents/.rules/`, `.agents/governance/`, root `governance/`, and historical project snapshots still contain many non-how-to policies, profiles, security rules, schemas, hooks, templates, and evidence artifacts.

Deleting those directories now would destroy unmigrated information. Whole-folder deletion is allowed only after the remaining non-how-to inventory has canonical targets and compatibility references have been cut over.
