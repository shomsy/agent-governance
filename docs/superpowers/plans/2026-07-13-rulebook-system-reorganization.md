# Rulebook System Reorganization Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Convert the Agent Harness repository into the canonical Rulebook System organized by the Homer SDLC while preserving legacy rule knowledge and compatibility paths.

**Architecture:** Root-level authored sources become canonical. `rulebook/` owns procedural SDLC rules, `shared-rules/` owns cross-stage constraints, `profiles/` owns contextual specialization, and `.agents/` remains a compatibility projection during migration. Machine-readable registries and a Python structural validator enforce one canonical location per rule.

**Tech Stack:** Markdown, YAML, JSON Schema, Python 3 standard library, Make.

## Global Constraints

- Lifecycle folders use orders `00, 10, 20, ..., 120`.
- Every canonical `how-to-*.md` lives under exactly one `rulebook/<stage>/` folder.
- No empty canonical rule files are allowed.
- Legacy paths are mapped before deletion.
- `.agents/.rules/` is compatibility output, not authored source truth.
- Existing Git history must be preserved.

---

### Task 1: Establish the canonical lifecycle and repository identity

**Files:**
- Create: `rulebook/00-foundation/README.md`
- Create: `rulebook/10-what-we-want/README.md`
- Create: `rulebook/20-see-the-system/README.md`
- Create: `rulebook/30-make-a-plan/README.md`
- Create: `rulebook/40-code-by-the-rules/README.md`
- Create: `rulebook/50-prove-it-works/README.md`
- Create: `rulebook/60-review-the-code/README.md`
- Create: `rulebook/70-fix-the-problem/README.md`
- Create: `rulebook/80-improve-the-code/README.md`
- Create: `rulebook/90-secure-the-code/README.md`
- Create: `rulebook/100-prepare-to-ship/README.md`
- Create: `rulebook/110-ship-the-code/README.md`
- Create: `rulebook/120-save-the-proofs/README.md`
- Modify: `README.md`
- Modify: `AGENTS.md`

**Produces:** A human-readable lifecycle with one stable entry point per stage.

- [ ] Create all lifecycle directories and stage contracts.
- [ ] Write the foundation reading and placement rules.
- [ ] Update repository identity and canonical-source language.
- [ ] Record compatibility behavior for `.agents/`.

### Task 2: Create shared rules, profiles, project, template, schema, and migration surfaces

**Files:**
- Create: `shared-rules/README.md`
- Create: `profiles/README.md`
- Create: `projects/README.md`
- Create: `registry/lifecycle.yaml`
- Create: `registry/rules.yaml`
- Create: `registry/shared-rules.yaml`
- Create: `registry/profiles.yaml`
- Create: `registry/projects.yaml`
- Create: `schemas/rule.schema.json`
- Create: `schemas/lifecycle-stage.schema.json`
- Create: `schemas/project-profile.schema.json`
- Create: `templates/how-to-rule-template.md`
- Create: `templates/shared-rule-template.md`
- Create: `templates/project-profile-template.yaml`
- Create: `migrations/inventories/agent-harness.yaml`
- Create: `migrations/mappings/old-to-new-rules.yaml`
- Create: `migrations/reports/migration-status.md`
- Create: `archive/README.md`

**Produces:** Explicit canonical surfaces and machine-readable migration state.

- [ ] Create category directories and README contracts.
- [ ] Add lifecycle and rule registries.
- [ ] Add schemas and authoring templates.
- [ ] Record the old source surfaces and initial mappings.

### Task 3: Migrate existing procedural rules to their SDLC homes

**Files:**
- Move: `.agents/governance/architecture/how-to-architecture.md` → `rulebook/20-see-the-system/how-to-architecture.md`
- Move: `.agents/governance/architecture/how-to-architecture-extension.md` → `rulebook/30-make-a-plan/how-to-architecture-extension.md`
- Move: `.agents/governance/standards/coding/how-to-clean-code.md` → `rulebook/40-code-by-the-rules/how-to-clean-code.md`
- Move: `.agents/governance/standards/coding/how-to-code-style.md` → `rulebook/40-code-by-the-rules/how-to-code-style.md`
- Move: `.agents/governance/standards/coding/how-to-coding-standards.md` → `rulebook/40-code-by-the-rules/how-to-coding-standards.md`
- Move: `.agents/governance/standards/testing/how-to-unit-test.md` → `rulebook/50-prove-it-works/how-to-unit-test.md`
- Move: `.agents/governance/standards/review/how-to-code-review.md` → `rulebook/60-review-the-code/how-to-code-review.md`
- Move: `.agents/governance/standards/review/how-to-strict-review.md` → `rulebook/60-review-the-code/how-to-strict-review.md`
- Move: `.agents/templates/how-to-write-project.md` → `rulebook/00-foundation/how-to-write-project-rulebook.md`
- Create: `rulebook/20-see-the-system/how-to-document.md`
- Create: `rulebook/20-see-the-system/how-to-document-flow.md`

**Produces:** One canonical SDLC location for every currently discovered authored `how-to-*` rule.

- [ ] Move each non-empty authored rule.
- [ ] Replace empty or malformed rules with honest migration notes rather than fabricated completion claims.
- [ ] Add documentation rules from the frozen baseline as canonical authored sources.
- [ ] Register every destination and source path.

### Task 4: Promote essential cross-stage rules

**Files:**
- Move: `.agents/governance/core/quality/quality-gates.md` → `shared-rules/governance/quality-gates.md`
- Move: `.agents/governance/core/bootstrap/agent-bootstrap.md` → `shared-rules/governance/bootstrap.md`
- Move: `.agents/governance/core/resolution/profile-resolution-algorithm.md` → `shared-rules/governance/rule-resolution.md`
- Move: `.agents/governance/standards/governance/governance-authoring-standard.md` → `shared-rules/governance/rule-authoring-standard.md`
- Move: `.agents/governance/standards/coding/naming-standard.md` → `shared-rules/coding/naming-standard.md`
- Move: `.agents/governance/standards/review/recursive-review-contract.md` → `shared-rules/review/recursive-review-contract.md`
- Move: `.agents/governance/standards/documentation/evidence-model.md` → `shared-rules/evidence/evidence-model.md`
- Move: `.agents/governance/execution/policy/execution-policy.md` → `shared-rules/execution/execution-policy.md`

**Produces:** Shared constraints with no `how-to-*` naming and no lifecycle duplication.

- [ ] Move the essential shared rules.
- [ ] Update internal path references where the moved rule is canonical.
- [ ] Record each move in the shared-rule registry and migration map.

### Task 5: Add structural validation

**Files:**
- Create: `tooling/bin/validate_rulebook.py`
- Create: `tests/rulebook/test_structure.py`
- Create: `Makefile`

**Interfaces:**
- `python3 tooling/bin/validate_rulebook.py --root .` returns exit code `0` when the structural contract passes.
- `make validate` runs structure tests and the validator.

- [ ] Write tests for required stages and misplaced canonical how-to rules.
- [ ] Run tests to verify they fail before the validator exists.
- [ ] Implement the standard-library validator.
- [ ] Run `make validate` and confirm green.

### Task 6: Update compatibility and migration documentation

**Files:**
- Modify: `.agents/AGENTS.md`
- Create: `.agents/README-RULEBOOK-PROJECTION.md`
- Create: `docs/architecture/system-overview.md`
- Create: `docs/guides/migrating-an-existing-project.md`
- Modify: `migrations/reports/migration-status.md`

**Produces:** Clear distinction between canonical authored sources and installed compatibility projection.

- [ ] Update precedence language.
- [ ] Document projection behavior and temporary compatibility state.
- [ ] Document the remaining physical root-directory rename.
- [ ] Record proven and unproven migration claims.

### Task 7: Verify and report

**Files:**
- Update: `migrations/reports/migration-status.md`

- [ ] Inspect the final tree.
- [ ] Search for canonical `how-to-*` files outside `rulebook/` and classify any remaining copies as generated, archived, or unmigrated.
- [ ] Run the available project validation entrypoint.
- [ ] Record blockers caused by unavailable command execution.
- [ ] Report exact completed scope without claiming the checkout directory was renamed when it was not.
