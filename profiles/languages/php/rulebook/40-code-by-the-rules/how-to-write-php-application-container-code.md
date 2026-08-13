---
ruleId: PROFILE-PHP-40-APPLICATION-CONTAINER
stage: 40-code-by-the-rules
status: active
owner: rulebook-system
sourceProjects: [avax]
---

# How To Write PHP Application Container Code

## Purpose

Apply PHP-specific implementation rules to application-container and composition-root code without mixing them with universal architecture law.

## Rules

- Use `declare(strict_types=1)`.
- Prefer explicit, narrow constructor dependencies and immutable state.
- Use constructor promotion and readonly properties when they improve clarity.
- Use enums, value objects, DTOs, attributes, and named arguments only when they model a real contract.
- Keep framework wiring and assembly separate from business decisions.
- Replace fully qualified names with imports and remove unused imports.
- Document thrown exceptions and public contracts where static types are insufficient.
- Keep one production class per file unless a language-level private helper is genuinely inseparable.
- Do not create generic `Services`, `Managers`, `Helpers`, `Utils`, `Support`, or `Contracts` buckets without precise ownership.
- Apply PSR-compatible formatting and the project's declared static-analysis baseline.

## Boundary Rule

The PHP profile specializes syntax and runtime practices. Folder ownership, flow structure, lifecycle placement, testing, review, and security remain governed by the universal rulebook and project overrides.

## Validation

Run the project's formatter, static analysis, autoload optimization, unit/integration tests, architecture checks, and forbidden-name scan. Do not claim completion from formatting alone.