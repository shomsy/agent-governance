---
ruleId: SR-DOC-ARCHITECTURE
category: documentation
status: active
owner: rulebook-system
sourceProject: polymoly
sourcePath: system/docs/development/governance/how-to-document.md
---

# Architecture Documentation Standard

## Purpose

Make architecture documentation a learning and control surface rather than a decorative description of the codebase.

This standard applies when a project selects the `PURPOSE-LEARNING` profile or explicitly requests deep educational architecture documentation.

## Core Doctrine

- Start from the user, operator, command, request, event, or other real trigger.
- Explain the system in the order it actually moves.
- Name the owning boundary, files, functions, processes, network actions, state, decisions, outputs, and failure paths.
- Use diagrams as part of the explanation, not decoration.
- Explain the job of a file before the theory of its subsystem.
- Use plain verbs such as `reads`, `writes`, `checks`, `stores`, `forwards`, `returns`, `fails`, and `restores`.
- Separate observed implementation truth from design intention and simplification.

## Required Opening

Orient the reader before deep architecture:

1. `What this is`
2. `When it is used`
3. `Input`
4. `Output`
5. `If you are debugging` when relevant

Do not begin with taxonomy, philosophy, or architecture slogans.

## Atomic Documentation Unit

Use an Atomic Documentation Unit (ADU) for a concept whose mechanism, boundary, or failure path needs deep teaching.

An ADU uses this order:

1. `Technical Definition`
2. `Diagram`
3. `📖 Deterministic Story`
4. `🧠 Conceptual Layer`
5. `🧩 Imagine It Like`
6. `🔎 Lemme Explain`

### Layer Contract

- **Technical Definition:** declares the exact terms and contracts used by the unit.
- **Diagram:** shows boundary, order, state, failure, or decision using the same declared names.
- **Deterministic Story:** walks through the diagram in exact step order.
- **Conceptual Layer:** starts with `Here is what physically happens inside the system:` and explains the mechanism in simple technical language.
- **Imagine It Like:** gives one technically honest everyday analogy and introduces no new system entities.
- **Lemme Explain:** compresses the operational consequence—what breaks, what the user sees, and whether the system fails closed or open.

ADUs are not mandatory for every trivial statement. Use them where they materially improve understanding. A project may select a stricter local profile.

## Deep Learning Chapter Shape

A book-like architecture chapter may use these ordered containers:

1. `Quick Jump`
2. `Visual Contract Map`
3. `Vocabulary Dictionary`
4. `Problem and Purpose`
5. `End User Flow`
6. `How It Works`
7. `Architectural Decision`
8. `How It Fails`
9. `How To Fix`
10. `GO / NO-GO`
11. `Evidence Pack`
12. `Operational Checklist`
13. `CI / Quality Gate`
14. `What Did We Learn`

This full chapter shape is required only when the project declares a deep-learning or operational-book tier. Compact flow documents may use the smaller structure defined by `rulebook/20-see-the-system/how-to-document-flow.md`.

## Vocabulary Contract

- Declare important technical terms in one obvious dictionary.
- Link or clearly identify the first use in each deep ADU.
- Use one name per concept.
- Do not introduce new technical entities inside the analogy layer.
- Industry-standard terms should link to an authoritative source when the publishing environment supports links.

## Runtime Explanation Contract

For important flows, explain:

- which process receives the request or signal;
- what network or IPC action happens;
- which memory structure or stored state is read or changed;
- which decision is made;
- what action happens next;
- what occurs when validation, lookup, or communication fails.

The explanation may be long when length buys understanding. Fixed word count is not a universal success criterion.

## Failure And Recovery

Every architecture chapter must show how failure appears, where investigation starts, what safe containment looks like, and how the system returns to a known state.

## Success Test

After reading, a learner can redraw the main flow, explain it aloud, identify the owners and state changes, and name the first debugging location for a failure.
