---
ruleId: SR-DOC-MERMAID
category: documentation
status: active
owner: rulebook-system
sourceProject: polymoly
---

# Mermaid Diagram Standard

## Purpose

Use Mermaid diagrams to make architecture order, boundaries, state, failure, and decisions understandable from the Markdown source.

## Source Of Truth

The Markdown file is canonical. Exported HTML, SVG, or image previews are derived artifacts and must identify their source.

## Diagram Taxonomy

Use one primary purpose per diagram:

- **Boundary diagram:** external actors, perimeter, entry point, internal side.
- **Dynamic flow diagram:** trigger, ordered participants, handoffs, result.
- **Failure diagram:** observation, decision, explicit failure, recovery or success.
- **Decision diagram:** evidence input, threshold, GO / NO-GO output.
- **State diagram:** valid lifecycle states and transitions.

Do not mix unrelated taxonomies into one dense visual.

## Ordering

A diagram that explains movement must make reader order explicit. Use `Step 1`, `Step 2`, `Step 3`, and branch labels such as `Step 3A` and `Step 3B` when useful.

The nearby prose must use the same step names and order.

## Naming

- Use the canonical terms declared by the chapter.
- Keep node labels short and noun- or action-oriented.
- Put full explanations in prose, not inside boxes.
- Do not rename one concept between diagram and text.

## File And Function Flows

When a learning document explains an important source file or function, the visual should make these obvious:

```text
inputs → owner or operation → outputs / side effects → next useful outcome
```

The prose must state what arrives, what operation occurs, what changes, what leaves, and what the caller or next component receives.

## Readability

The reader should understand direction and the main decision without reading the entire surrounding chapter first.

Use several small diagrams instead of one wall-sized diagram when different questions are being answered.

## Validation

At minimum check that Mermaid fences are closed, the selected diagram type is supported, step labels are ordered where required, and diagram terms exist in the chapter vocabulary or technical definition.
