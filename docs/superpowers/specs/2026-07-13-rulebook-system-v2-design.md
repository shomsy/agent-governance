# Rulebook System v2 Design

Date: 2026-07-13
Status: Approved architecture, pending written-spec review
Target repository: `/home/shomsy/projects/rulebook-system`
Deprecated migration source: `/home/shomsy/projects/agent-harness`

## 1. Purpose

Rulebook System v2 is a human-readable, deterministic engineering rulebook organized primarily by an improved software-development lifecycle.

Its central question is:

> Where are we in the work, and which rules must be read now?

The project must remain understandable from the directory tree alone. It must not require a registry, database, generated index, or internal framework knowledge merely to locate a rule.

## 2. Non-Goals

The first production-ready version will not provide:

- centralized project-specific rule storage;
- a second parallel SDLC for projects;
- hand-maintained YAML registries that duplicate filesystem truth;
- generated `.agents` projections;
- a rule-management platform, web dashboard, database, or service;
- speculative framework and library folders with no real rules;
- empty placeholder rule documents presented as completed governance.

Project-local overrides remain deliberately deferred. The likely future direction is that each consuming project owns a local `.agents/` tree using the same folder contract, but override and merge semantics require a separate design.

## 3. Core Architectural Law

The filesystem is the source of truth.

```text
main rule folder
├── 00-how-to-*.md           root procedures of the rule
├── stacks/                  optional stack additions at this exact level
├── 11-subrule/              ordered child rule
├── 12-subrule/
└── 13-subrule/
```

The rules are:

1. A main SDLC rule is a folder numbered in tens: `00`, `10`, `20`, `30`, and so on.
2. A subrule is a child folder using the remaining numbers in the parent's interval.
3. Direct rule documents at any rule level start with `00-how-to-`.
4. The number belongs to the folder hierarchy, not to individual procedural documents beyond the `00-` root marker.
5. Root documents are read before child rule folders.
6. Child rule folders are read in numeric order.
7. Version 1 has exactly two lifecycle levels: a main rule and its direct subrules. Subrules do not contain further numbered subrules.
8. Any main rule or subrule may contain a local `stacks/` directory.
9. `stacks/` contains only technology-specific additions for that exact lifecycle level.
10. Empty speculative folders are not created.
11. Every active `how-to-*.md` has exactly one canonical location.

## 4. Reading Order

For every main rule or subrule folder, the resolver performs this sequence:

1. Read all direct `00-how-to-*.md` files in filename order.
2. Resolve the active stack from explicit project evidence.
3. If `stacks/` exists, read the active language's direct rules.
4. Read only active libraries.
5. Read only active frameworks.
6. Read only active tools.
7. Enter each numbered direct subrule folder in ascending numeric order.
8. Inside that subrule, read its direct `00-how-to-*` files and optional local stack rules.
9. Continue to the next direct subrule, then to the next main lifecycle rule.

Rules are frozen for the current execution after resolution. Discovery of a new required rule must be explicit and recorded.

## 5. Main Lifecycle

The first production lifecycle is:

```text
00-foundation
10-what-we-want
20-see-the-system
30-design-the-system
40-make-a-plan
50-prepare-the-change
60-code-by-the-rules
70-check-code-quality
80-prove-it-works
90-review-the-code
100-fix-the-problem
110-improve-the-code
120-secure-the-code
130-prepare-to-ship
140-ship-the-code
150-watch-the-pulse
160-save-the-proofs
```

This intentionally improves the current Homer lifecycle by separating:

- system design from planning;
- preparation from implementation;
- code-quality checks from behavioral proof;
- post-deployment observation from shipping;
- operational evidence preservation from runtime monitoring.

## 6. Main Rule Responsibilities

### `00-foundation`

Owns use of the rulebook, reading order, rule resolution, conflict handling, exceptions, authoring, review, duplicate prevention, and deprecation.

### `10-what-we-want`

Owns problem, user need, goal, scope, product language, requirements, acceptance, and failure criteria.

### `20-see-the-system`

Owns repository mapping, execution and data tracing, boundaries, dependencies, risks, unknowns, and as-built documentation.

### `30-design-the-system`

Owns target architecture, boundaries, flows, data ownership, public surfaces, design patterns, ADRs, and design review.

### `40-make-a-plan`

Owns decomposition, ordering, dependencies, migration, rollback, validation, evidence, and plan review.

### `50-prepare-the-change`

Owns active-rule resolution, stack resolution, owner discovery, baseline proof, work isolation, scope protection, risk discovery, and proof preparation.

### `60-code-by-the-rules`

Owns clean implementation, naming, structure, errors, state, side effects, observability, safe mutation, and stack-specific coding rules.

### `70-check-code-quality`

Owns formatting, linting, static analysis, naming checks, dependency checks, complexity, dead code, and diff inspection.

### `80-prove-it-works`

Owns unit, integration, contract, failure, recovery, concurrency, performance, dogfooding, stack testing, and validation evidence.

### `90-review-the-code`

Owns independent architecture, behavior, test, security, runtime, documentation, and finding review.

### `100-fix-the-problem`

Owns reproduction, systematic debugging, root cause, repair, hotfixes, regression proof, and return to the original plan.

### `110-improve-the-code`

Owns refactoring, complexity, duplication, ownership, naming, performance, modernization, debt, and improvement proof.

### `120-secure-the-code`

Owns threat modeling, trust boundaries, access, data protection, untrusted input, supply chain, attack paths, vulnerability handling, and security proof.

### `130-prepare-to-ship`

Owns versioning, release notes, migrations, rollback, monitoring, alerts, runbooks, readiness, and GO / NO-GO.

### `140-ship-the-code`

Owns merge, deployment, migration execution, smoke tests, deployment observation, rollback, production verification, and release closure.

### `150-watch-the-pulse`

Owns health, degradation, errors, alerts, performance regression, runtime evidence, and opening the next fix or improvement cycle.

### `160-save-the-proofs`

Owns evidence collection, completeness, naming, links, test results, review results, security results, runtime evidence, final report, status update, archive, and preserved learning.

## 7. Stack Organization

A `stacks/` directory may appear inside any main rule or subrule that has technology-specific procedures.

The canonical stack shape is:

```text
stacks/
└── <language>/
    └── language/
        ├── 00-how-to-*.md
        ├── libraries/
        │   └── <library>/
        │       └── 00-how-to-*.md
        ├── frameworks/
        │   └── <framework>/
        │       └── 00-how-to-*.md
        └── tools/
            └── <tool>/
                └── 00-how-to-*.md
```

The nesting is intentional:

```text
language
├── libraries
├── frameworks
└── tools
```

A framework is always physically owned by its language. Laravel and Symfony therefore live under PHP; React, Vue, Express, and NestJS live under TypeScript; Gin and Echo live under Go.

Tools are separate from frameworks. PHPStan, Rector, ESLint, TypeScript compiler, gofmt, go vet, Staticcheck, PHPUnit, Pest, Jest, Vitest, and ShellCheck must not be mislabeled as frameworks.

A library, framework, or tool folder exists only when at least one real rule exists for it.

## 8. Stack Resolution

For a Laravel code change in `68-follow-stack-rules`, resolution is:

```text
rulebook/60-code-by-the-rules/68-follow-stack-rules/
rulebook/60-code-by-the-rules/68-follow-stack-rules/stacks/php/language/
rulebook/60-code-by-the-rules/68-follow-stack-rules/stacks/php/language/frameworks/laravel/
```

For code-quality checks, PHPStan is loaded from the quality phase rather than coding:

```text
rulebook/70-check-code-quality/75-run-stack-quality-tools/
rulebook/70-check-code-quality/75-run-stack-quality-tools/stacks/php/language/
rulebook/70-check-code-quality/75-run-stack-quality-tools/stacks/php/language/tools/phpstan/
```

The same technology may therefore have rules at several lifecycle levels, but each rule remains local to the work it governs.

## 9. Shared Rules

`shared-rules/` remains deliberately small and contains only cross-lifecycle invariants, not procedures.

Initial permitted documents:

```text
shared-rules/
├── README.md
├── rule-precedence.md
├── rule-exceptions.md
├── naming-law.md
├── architecture-principles.md
├── safety-floor.md
├── evidence-policy.md
├── documentation-standard.md
├── mermaid-standard.md
└── terminology.md
```

Admission requires proof that the rule constrains several lifecycle phases and cannot be expressed more clearly as one stage-owned procedure.

`shared-rules/` must never become a miscellaneous folder.

## 10. Repository Structure

The production repository root is intentionally small:

```text
rulebook-system/
├── README.md
├── AGENTS.md
├── CHANGELOG.md
├── LICENSE
├── rulebook/
├── shared-rules/
├── templates/
├── tooling/
├── docs/
└── archive/
```

There is no root `profiles/`, `projects/`, `registry/`, `schemas/`, or generated projection subsystem in v1.

## 11. Templates

Templates support authoring but are not active rules:

```text
templates/
├── how-to-rule-template.md
├── main-rule-folder-template/
├── subrule-folder-template/
├── stack-rule-template/
├── adr-template.md
├── plan-template.md
├── review-template.md
├── evidence-template.md
└── final-report-template.md
```

Template names do not pretend to be active lifecycle rules unless they are intentionally examples inside template-only directories.

## 12. Tooling

Tooling is minimal, local, deterministic, and dependency-light.

Required commands:

```text
tooling/validate-rulebook
tooling/find-rules
tooling/resolve-rules
```

### `validate-rulebook`

Must verify:

- all main lifecycle folders exist and are uniquely numbered;
- child folder numbers fall inside the parent's interval;
- direct active rule files use `00-how-to-*.md`;
- no active `how-to-*` exists outside an allowed rule, stack, or template location;
- no active rule file is empty;
- there are no duplicate canonical relative rule identities;
- framework, library, and tool folders are nested under a language;
- no empty speculative stack category is committed;
- Markdown links resolve;
- documented reading order matches filesystem order.

### `find-rules`

Must list rules by lifecycle path, language, library, framework, and tool without maintaining a separate registry.

### `resolve-rules`

Must accept a lifecycle path and explicit stack selections, then print the deterministic reading order. It must read the filesystem directly.

No tool may become a second source of truth.

## 13. Testing

Production readiness requires tests for:

- main lifecycle ordering;
- subrule ordering;
- root document ordering;
- recursive reading order;
- language resolution;
- library resolution;
- framework resolution;
- tool resolution;
- absent optional stack categories;
- duplicate rules;
- misplaced rules;
- empty rules;
- invalid child numbering;
- broken links;
- deterministic repeated resolution.

Tests use fixture trees and must not mutate the real rulebook.

## 14. Documentation

Required explanatory documents:

```text
docs/
├── how-the-rulebook-works.md
├── how-reading-order-works.md
├── how-stack-resolution-works.md
├── how-to-add-a-main-rule.md
├── how-to-add-a-subrule.md
├── how-to-add-a-language.md
├── how-to-add-a-library.md
├── how-to-add-a-framework.md
├── how-to-add-a-tool.md
└── local-project-overrides-draft.md
```

The override draft records only the open problem and the likely local `.agents/` direction. It must not define unapproved behavior.

## 15. Migration Strategy

The new repository is built from scratch. The old repository is not copied wholesale.

Migration procedure:

1. Mark `agent-harness` deprecated and read-only for migration purposes.
2. Inventory its reusable rules and rules in Homer, PolyMoly, and AvaX.
3. For each source, choose one destination in the new lifecycle.
4. Extract the reusable core; do not copy conversational wrappers, product-specific paths, stale commands, historical compatibility notes, or project-local ceremony into universal rules.
5. Put language, library, framework, and tool material in the local stack of the lifecycle level it governs.
6. Keep uncertain project-only material in the deprecated source until local override semantics are designed.
7. Record source provenance in a migration report, not in a runtime registry.
8. Validate the complete new repository independently.
9. Do not delete the old repository as part of v1.

## 16. Production-Ready Acceptance Criteria

The project is production ready only when:

- the repository exists at `/home/shomsy/projects/rulebook-system`;
- its root contains only approved surfaces;
- all lifecycle and subrule folders follow the numeric contract;
- all committed rule files contain real, reviewed content;
- every migrated rule has one canonical destination;
- stack rules are correctly classified as language, library, framework, or tool;
- the validator, finder, and resolver work from any current working directory;
- all tests pass;
- the full rulebook validates successfully;
- examples in documentation match real commands and paths;
- no hand-maintained registry duplicates filesystem truth;
- no project-specific override mechanism is falsely presented as finished;
- `agent-harness` is clearly marked deprecated without destructive deletion;
- a final migration and validation report records proven scope and remaining deferred decisions.

## 17. Deferred Design: Local Project Overrides

The current candidate is:

```text
<project>/.agents/rulebook/
├── 00-foundation/
├── 10-what-we-want/
└── ...
```

A local project would use the same folder structure to add or override rules. However, precedence, replacement versus extension, conflict reporting, version compatibility, and evidence of applied overrides remain unresolved.

No implementation of this feature belongs in v1.

## 18. Final Design Summary

```text
SDLC folder        = main rule
numbered child     = ordered subrule
00-how-to-*        = direct procedures of that rule level
local stacks/      = technology additions for that exact rule level
language/          = base language rules
libraries/         = reusable packages owned by the language
frameworks/        = frameworks owned by the language
tools/             = formatters, analyzers, test runners, compilers, and similar tools
shared-rules/      = small cross-lifecycle invariant set
filesystem         = sole source of truth
agent-harness      = deprecated migration source
project overrides  = explicitly deferred
```
