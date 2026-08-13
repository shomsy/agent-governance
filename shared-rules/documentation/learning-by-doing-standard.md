---
ruleId: SR-DOC-LEARNING-BY-DOING
category: documentation
status: active
owner: rulebook-system
---

# Learning-By-Doing Documentation Standard

## Purpose

Use documentation as an active method for understanding the system being designed or built.

## Learning Loop

```text
observe or build
→ explain the real mechanism
→ draw the flow
→ find the unclear part
→ inspect or experiment
→ correct the model
→ prove the explanation
→ retell it independently
```

## Rules

- Write from real implementation, experiments, or explicit design decisions.
- Mark assumptions as assumptions.
- When the explanation becomes vague, return to the system instead of adding prettier prose.
- Use small experiments, logs, tests, traces, or source references to verify the mental model.
- Explain cause and effect, not only definitions.
- Show the difference between concept, implementation, runtime behavior, and project choice.
- Keep a short `What Did We Learn` section for important chapters.

## Self-Check

A learning document should end with questions that require reconstruction rather than recognition, for example:

- What triggers the flow?
- Which process receives it first?
- Which state is read or changed?
- Where is the main decision?
- What crosses a boundary?
- What happens when the decision fails?
- Where would you debug first?

## Anti-Theater Rule

A beautifully structured document that the learner cannot explain without rereading has failed.

The proof is independent explanation, a correct redraw, and successful use of the model during real work.
