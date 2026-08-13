---
ruleId: RB-40-APPLY-CODE-STYLE
stage: 40-code-by-the-rules
status: active
owner: rulebook-system
sourceMigration: .agents/governance/standards/coding/how-to-code-style.md
---

# How To Apply Code Style

## Purpose

Apply the host project's declared language and framework style without confusing formatting preferences with architecture or correctness.

## Procedure

1. Resolve the active language and framework profiles.
2. Read the project's formatter, linter, static-analysis, and naming configuration.
3. Preserve established local conventions unless an explicit migration changes them.
4. Apply style only to the changed scope unless repository tooling formats a broader deterministic surface.
5. Keep imports, typing, signatures, nullability, exceptions, comments, and formatting consistent with the selected profiles.
6. Do not introduce language-specific preferences into universal shared rules.
7. Run the canonical formatter, linter, and static-analysis commands.
8. Inspect the diff for semantic changes caused by automatic rewriting.

## Profile Rule

Language-specific details belong in `profiles/languages/`. Framework-specific details belong in `profiles/frameworks/`. Project-only exceptions belong in the project override layer.

The migrated PHP preferences live in `profiles/languages/php/code-style.md` and apply only when that profile is selected.

## Failure Conditions

Style work is invalid when it changes behavior silently, rewrites unrelated files without reason, weakens typing or error handling, or promotes one project's preferences into universal law.

## Completion Check

The changed code matches the selected project profiles, automated style checks are green, and the diff contains no unintended behavior change.
