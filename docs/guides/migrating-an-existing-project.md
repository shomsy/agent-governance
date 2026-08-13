# Migrating An Existing Project Into Rulebook System

## Goal

Move reusable rules into one canonical system without erasing project-specific knowledge or creating duplicate truth.

## Procedure

1. Inventory every rule-bearing path in the project.
2. Classify each artifact as:
   - reusable lifecycle procedure;
   - reusable shared constraint;
   - reusable profile;
   - project-specific override;
   - template or example;
   - generated projection;
   - obsolete or duplicate material.
3. Assign each reusable `how-to-*` rule one primary SDLC stage.
4. Move cross-stage policies into the correct `shared-rules/` category and remove procedural wording from them.
5. Move stack or purpose specialization into `profiles/`.
6. Keep project facts, commands, architecture boundaries, and business rules local.
7. Record every old path and destination in `migrations/mappings/`.
8. Update precedence, indexes, installers, compilers, adapters, and README paths together.
9. Generate or update the project's `.agents` projection.
10. Run structural and project validation before deleting compatibility paths.

## Promotion Test

Promote a local rule only when it remains true after removing the original project's names, paths, framework assumptions, and product behavior.

If removing that context makes the rule vague or false, it belongs in the project override layer.

## Duplicate Test

When two projects contain similar rules:

- compare the behavioral contract, not only headings;
- create one reusable rule only for the genuine common core;
- keep real differences as profiles or local overrides;
- do not merge contradictory rules into vague prose.

## Safe Cutover

A legacy rule path may be deleted only when:

- its destination exists;
- its registry entry is valid;
- all live references point to the destination or generated projection;
- consuming projects can be regenerated;
- validation passes;
- migration evidence records the decision.
