---
ruleId: RB-20-DOCUMENT-FLOW
stage: 20-see-the-system
status: active
owner: rulebook-system
sourceMigration: .agents/.rules/governance/standards/documentation/how-to-document-flow.md
---

# How To Document Flow

## Purpose

Write programming-facing flow documents such as `how-this-works.md` so they explain movement rather than inventory.

For flow documents this rule is more specific than `how-to-document.md` and therefore wins when the two differ.

## Canonical Story

The reader must be able to retell one concrete path:

```text
trigger
→ first file
→ first function
→ main decision or transformation
→ next handoff
→ visible result or artifact
→ failure path
```

A page that only lists folders, files, classes, or functions is incomplete.

## Required Answers

A strong flow document lets a new reader answer:

1. what the folder or slice owns;
2. which real trigger reaches it first;
3. which file and function catch that trigger;
4. where the main decision or transformation happens;
5. what is read, written, changed, rendered, returned, or emitted;
6. what the user or operator sees;
7. what refusal or failure looks like;
8. where debugging should start;
9. which terms are easy to confuse;
10. why the folder, file, and function names are honest.

## Naming Mirror

The documentation must reinforce this naming law:

- folder says the flow or capability;
- file says the responsibility;
- function says the exact action.

If described behavior and names disagree, state the drift plainly and record it as review or backlog evidence when material.

## Teaching Order

1. human layer;
2. real trigger story;
3. technical layer;
4. debug layer;
5. dictionary.

Use plain, direct language. Beginner-friendly does not mean vague or technically false.

## Recommended Headings

1. `What this folder is`
2. `Real commands or triggers that reach this folder`
3. `Exact front doors or upstream handoffs`
4. `The simplest story`
5. `The first important path`
6. `Direct files in this folder`
7. `Child folders in this folder` when relevant
8. `Debug first`
9. `What to remember`
10. `Dictionary`

## Direct File Chapters

For each direct first-party file, explain:

- what it owns;
- why its name is honest;
- what arrives;
- what leaves;
- which functions matter;
- why a debugger would open it first.

## Hard Fail Conditions

The document is incomplete when:

- no real trigger is named;
- no first file or function is named;
- it reads like inventory instead of movement;
- it hides weak naming;
- it never says what changes or remains behind;
- it omits failure behavior;
- it does not say where to debug first.
