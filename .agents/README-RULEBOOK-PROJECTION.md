# Rulebook Projection Compatibility Note

The Rulebook System repository now authors reusable procedures and constraints at its root.

This `.agents/` directory remains for two reasons:

1. project-local management, evidence, hooks, memory, and overrides still use it;
2. `.agents/.rules/` is the frozen installed baseline used by existing adopters until installer and compiler cutover is complete.

## Canonical Direction

```text
Rulebook System authored sources
  rulebook/
  shared-rules/
  profiles/
  registry/
        ↓ compile / resolve / install
Adopting project projection
  .agents/.rules/
  .agents/config/
  .agents/management/
  local overrides
```

Changes must flow downward through a deterministic compiler or installer. Editing a projected file and then forgetting to promote the change upstream creates split truth and is forbidden.

## Removal Gate

Legacy `.agents/governance/` or `.agents/.rules/` paths may be removed only after:

- every active rule has a canonical root source;
- installer and compiler path resolution use root registries;
- consuming projects can be regenerated;
- compatibility validation is green;
- migration evidence records the cutover.
