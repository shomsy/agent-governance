---
ruleId: SR-GOV-CHANGE
category: governance
status: active
owner: rulebook-system
---

# Rule Change Policy

A rule-system change is structural when it changes a path, rule ID, lifecycle ownership, precedence, profile selection, projection behavior, schema, installer, compiler, or validation result.

Structural changes must update all dependent surfaces in one migration slice or explicitly mark the repository as transitional.

## Required Evidence

- source and destination paths;
- reason for the classification;
- affected references and consumers;
- compatibility decision;
- validation result;
- rollback or restoration path when deletion occurs.

Do not delete a legacy path merely because a new path exists. Delete only after reference and projection cutover is proven.
