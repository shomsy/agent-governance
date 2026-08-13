---
ruleId: RB-20-DOCUMENT
stage: 20-see-the-system
status: active
owner: rulebook-system
sourceMigration: .agents/.rules/governance/standards/documentation/how-to-document.md
---

# How To Document

## Purpose

Write technical and operational documentation that teaches the real system and makes its behavior, boundaries, failure paths, and recovery understandable.

Programming-facing flow documents such as `how-this-works.md` must also follow `how-to-document-flow.md`.

When the selected purpose is learning, also load:

- `shared-rules/documentation/architecture-documentation-standard.md`;
- `shared-rules/documentation/mermaid-standard.md`;
- `shared-rules/documentation/learning-by-doing-standard.md`.

## Documentation Doctrine

- Document the shipped or observed system, not an imagined ideal.
- Treat broken links, stale commands, and fake capabilities as documentation bugs.
- Prefer real paths, contracts, inputs, outputs, and decisions over architecture filler.
- Use diagrams when order, ownership, trust, or failure is hard to understand in prose.
- Distinguish canonical authored source from generated derived output.
- Surface bad naming or unclear ownership instead of hiding it with elegant prose.

## Teaching Order

Explain important concepts in this order:

1. what the thing is;
2. why it exists;
3. the simplest concrete story;
4. the real trigger and execution or data path;
5. the files, functions, processes, and state involved;
6. the main decisions and boundaries;
7. the visible result;
8. the failure path;
9. validation and recovery;
10. the terms the reader must remember.

## Minimum Required Structure

Every important technical document must explain:

1. purpose and scope;
2. contract or rule;
3. lifecycle of data or execution;
4. owned boundaries and dependencies;
5. how to validate the explanation against the system;
6. how failure appears;
7. how to recover or where to debug first.

Operational documents must additionally explain the protected surface, inputs, outputs, failure posture, rollout decision inputs, and evidence an operator must capture.

## Diagram Taxonomy

Choose the smallest honest diagram:

- boundary diagram for actors, scope, and trust perimeter;
- sequence or flow diagram for ordered movement;
- failure diagram for detection, stop, and recovery;
- decision diagram for thresholds and GO / NO-GO logic;
- state diagram for meaningful lifecycle transitions.

A diagram is part of the explanation, not decoration. The text must use the same names and order as the diagram.

## Learning-By-Doing Mode

When the selected purpose profile is `learning`, the document must also:

- define each unfamiliar term before relying on it;
- explain what physically happens at runtime;
- include a banal analogy only when it preserves technical truth;
- show input, state, decision, output, and failure;
- end with a self-check the reader can answer without reopening the document;
- prefer clarity for a beginner over compressed expert shorthand.

The success test is not word count. The reader should be able to redraw the flow, explain it aloud, and identify where it can fail.

## Machine-Verifiable Rules

Where practical, validation should check:

- required headings exist;
- internal links and anchors resolve;
- referenced repository paths exist;
- canonical terms are reused consistently;
- placeholder patterns are absent;
- operational documents include validation and recovery;
- Mermaid fences parse or are at least syntactically closed;
- generated outputs identify their source.

## Forbidden Tone

Do not use advertising language, architecture poetry before purpose, vague claims such as `handles the flow`, or filler that sounds important without naming real behavior.

Prefer verbs such as `reads`, `writes`, `checks`, `builds`, `forwards`, `returns`, `fails`, and `restores`.

## Completion Check

A document is complete only when a new reader can state:

- what owns the behavior;
- what triggers it;
- what happens in order;
- what state changes;
- what result appears;
- how failure looks;
- where to validate or debug it;
- which claims are proven and which remain assumptions.
