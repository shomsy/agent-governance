---
ruleId: SR-GOV-RESOLUTION
category: governance
status: active
owner: rulebook-system
---

# Rule Resolution

## Purpose

Resolve a deterministic, minimal, and traceable rule pack for one task.

## Resolution Inputs

- explicit user instruction;
- project-local contract;
- task intent and work mode;
- `registry/lifecycle.yaml`;
- `registry/rules.yaml`;
- `registry/shared-rules.yaml`;
- `registry/profiles.yaml`;
- `registry/projects.yaml`;
- repository evidence such as languages, frameworks, runtime surfaces, and delivery shape.

## Resolution Order

1. **Local contract:** read the project-specific safety, architecture, command, and product declarations.
2. **Primary stage:** select exactly one main lifecycle stage from the canonical lifecycle.
3. **Stage procedures:** load the registered `how-to-*` rules owned by that stage.
4. **Shared constraints:** load cross-stage policies required by the task surface.
5. **Purpose and stack profiles:** load only explicit or strongly evidenced profiles.
6. **Project overrides:** load local deviations last.
7. **Validation and evidence:** resolve the checks and artifacts required to close the stage.

## Lifecycle Classification

Use the stage whose primary question matches the task:

- `10-what-we-want`: what should exist and why;
- `20-see-the-system`: what exists now and how it works;
- `30-make-a-plan`: how the system should change;
- `40-code-by-the-rules`: implement the safe delta;
- `50-prove-it-works`: produce reproducible proof;
- `60-review-the-code`: independently judge implementation and evidence;
- `70-fix-the-problem`: reproduce and repair a defect or blocker;
- `80-improve-the-code`: improve protected behavior without accidental change;
- `90-secure-the-code`: perform focused security design and hardening;
- `100-prepare-to-ship`: decide release readiness;
- `110-ship-the-code`: execute delivery and immediate verification;
- `120-save-the-proofs`: preserve evidence, status, and learning.

`00-foundation` applies before classification and when the rule system itself changes.

## Multi-Stage Work

Choose one primary stage and list secondary obligations explicitly. Do not merge several lifecycle procedures into a vague generic mode.

Example: a security hotfix may be primarily `70-fix-the-problem` with mandatory obligations from `90-secure-the-code`, `50-prove-it-works`, and `100-prepare-to-ship`.

## Profile Resolution

Explicit project declarations beat inference. Inference is allowed only when repository evidence is strong and the referenced profile exists.

Weak or inferred profile resolution is not fully green. Record the uncertainty instead of pretending the stack is known.

## Conflict Resolution

From highest to lowest:

1. explicit user instruction;
2. project-local contract;
3. active lifecycle procedure;
4. non-weakenable shared safety, security, integrity, and evidence floors;
5. selected profiles;
6. project overrides that do not weaken floors;
7. supporting documentation and examples.

A framework profile may narrow a language profile. A project override may narrow reusable behavior. Neither may silently weaken a non-weakenable floor.

## Frozen Execution Pack

Before modification, record:

- lifecycle stage;
- rule IDs and paths;
- shared-rule IDs and paths;
- profile IDs and paths;
- local override paths;
- validation entrypoint;
- evidence destination.

Keep this pack stable during execution. Add a rule only when a discovered blocker proves it is necessary, and record the addition.

## Failure Conditions

Resolution fails when a required registered path is missing, a selected profile does not exist, two active rules claim the same canonical ID, or the project contract and safety floor cannot be reconciled.

The worker must stop rather than inventing a replacement from memory.
