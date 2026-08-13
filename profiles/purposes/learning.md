---
profileId: PURPOSE-LEARNING
category: purpose
status: active
---

# Learning Purpose Profile

Use this profile when documentation and implementation exist primarily to teach the person building the system.

Required shared rules:

- `shared-rules/documentation/architecture-documentation-standard.md`
- `shared-rules/documentation/mermaid-standard.md`
- `shared-rules/documentation/learning-by-doing-standard.md`

## Required Amplifiers

- Explain the concept before using expert shorthand.
- Define unfamiliar terms close to first use.
- Show a real trigger, ordered flow, state changes, decisions, output, and failure path.
- Use Mermaid diagrams when they make sequence, boundary, state, or failure easier to understand.
- Explain what physically happens in the process, runtime, network, memory, filesystem, queue, or database when relevant.
- Use a banal analogy only when it preserves the important technical properties.
- Separate observed fact, project decision, assumption, and simplification.
- End important sections with a small self-check.

## Success Test

After reading, the learner should be able to:

1. redraw the main flow;
2. explain it aloud in simple language;
3. identify the main owner and boundary;
4. state what changes and where it is stored;
5. identify at least one failure path and first debugging location.

Word count is not a success criterion. Independent understanding is.
