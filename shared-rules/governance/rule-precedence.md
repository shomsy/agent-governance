---
ruleId: SR-GOV-PRECEDENCE
category: governance
status: active
owner: rulebook-system
---

# Rule Precedence

## Order

1. Explicit user instruction.
2. Project-local contract and non-negotiable product or safety constraints.
3. Active lifecycle procedure.
4. Shared safety, security, integrity, and evidence floors.
5. Selected profiles.
6. Project overrides that do not weaken floors.
7. Supporting documentation, examples, and generated views.

## Conflict Rule

The more local rule wins only within its declared scope. Locality does not permit silent weakening of a shared safety floor.

Every resolved conflict must identify the competing rule IDs, winning rule, reason, scope, and evidence when the decision changes behavior.

## Missing Rule

A missing required rule is not permission to improvise. Stop, record the gap, and either add the rule through the governed authoring process or narrow the task to a safe supported scope.
