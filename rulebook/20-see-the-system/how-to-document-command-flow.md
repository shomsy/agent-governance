---
ruleId: RB-20-DOCUMENT-COMMAND-FLOW
stage: 20-see-the-system
status: active
owner: rulebook-system
sourceProjects: [polymoly]
---

# How To Document Command Flow

## Purpose

Trace what actually happens from a user command or public action to the visible result, using real files, functions, boundaries, state changes, evidence, and failure paths.

## Required Flow

```text
user action
→ public entrypoint
→ routing
→ intent interpretation
→ system decision
→ reusable capabilities
→ external mutation boundary
→ evidence
→ user-visible output
```

## Required Content

- purpose and user job;
- exact command examples;
- real entrypoint file and function;
- ordered call path using real names;
- Mermaid sequence or flow diagram;
- decisions and ownership boundaries;
- data and state read;
- data and state written;
- external systems touched;
- user-visible success and failure;
- evidence produced and what it proves;
- first debugging locations;
- tests and known gaps.

## Rules

Do not invent names or behavior. If routing exists without implementation, say so. If the observed behavior contradicts the command name or help text, record the mismatch as a finding. Aliases link to the canonical command flow rather than duplicating it.

## Completion Check

A new reader can follow one concrete command from input to output and identify the first owner, main decision, mutation boundary, evidence artifact, and failure path.