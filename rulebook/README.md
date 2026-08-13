# Rulebook

`rulebook/` is the canonical home of procedural engineering rules.

Each directory is one ordered SDLC stage. Folder numbers define execution order, not importance. Gaps of ten are intentional so new stages may be inserted without renaming existing paths.

## Placement Contract

1. Every canonical procedural rule uses the name `how-to-*.md`.
2. Every canonical `how-to-*.md` has exactly one primary home under one lifecycle stage.
3. A stage may reference a rule owned by another stage, but must not copy it.
4. Cross-stage policies and invariants belong in `../shared-rules/` and do not use `how-to-*` names.
5. Stack-specific specialization belongs in `../profiles/`.
6. Project-specific deviations belong in `../projects/` or the adopting project's local contract.

## Lifecycle

```text
00 foundation
10 what-we-want
20 see-the-system
30 make-a-plan
40 code-by-the-rules
50 prove-it-works
60 review-the-code
70 fix-the-problem
80 improve-the-code
90 secure-the-code
100 prepare-to-ship
110 ship-the-code
120 save-the-proofs
```

Start with [`00-foundation/how-to-use-the-rulebook.md`](00-foundation/how-to-use-the-rulebook.md).
