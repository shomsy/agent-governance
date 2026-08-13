# Shared Rules

`shared-rules/` contains policies, standards, invariants, and vocabulary that constrain more than one SDLC stage.

## Admission Test

A document belongs here only when all are true:

1. it applies across multiple lifecycle stages;
2. it defines a stable constraint rather than a step-by-step procedure;
3. it cannot be expressed more clearly as one stage-owned `how-to-*` rule;
4. it has one obvious category owner.

`shared-rules/` is not a fallback for files whose placement has not been decided.

Procedures belong in `../rulebook/`. Context specialization belongs in `../profiles/`. Project deviations belong in `../projects/`.
