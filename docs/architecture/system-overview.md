# Rulebook System Architecture

## Purpose

Rulebook System separates reusable software-development knowledge by responsibility so people and tools can resolve the right rules without loading or copying everything.

## Boundary Map

```mermaid
flowchart LR
    User[User intent] --> Project[Project contract]
    Project --> Stage[Active SDLC stage]
    Stage --> HowTo[Stage-owned how-to rules]
    Stage --> Shared[Shared constraints]
    Project --> Profiles[Selected profiles]
    Project --> Overrides[Project overrides]

    HowTo --> Resolved[Resolved rule pack]
    Shared --> Resolved
    Profiles --> Resolved
    Overrides --> Resolved

    Resolved --> Work[Implementation or documentation work]
    Work --> Proof[Validation and evidence]
    Proof --> Registry[Traceable registry references]

    Canonical[Rulebook System authored sources] --> Compiler[Resolver / compiler / installer]
    Compiler --> Projection[Adopting project .agents projection]
```

## Components

### `rulebook/`

Owns deterministic procedures. Each `how-to-*` file has one primary lifecycle stage.

### `shared-rules/`

Owns policies and invariants that constrain several stages. It does not contain procedural duplicates.

### `profiles/`

Owns contextual specialization by purpose, language, framework, architecture, project type, work mode, role, or overlay.

### `projects/`

Owns adoption records and local deviations for known projects. A project profile selects reusable material; it does not clone it.

### `registry/` and `schemas/`

Provide machine-readable paths, IDs, lifecycle order, and validation contracts.

### `.agents/`

Remains the installed/project-local projection during migration. It is downstream of canonical authored sources.

## Resolution Flow

```mermaid
sequenceDiagram
    participant W as Worker
    participant P as Project Contract
    participant L as Lifecycle Registry
    participant R as Rulebook
    participant S as Shared Rules
    participant F as Profiles
    participant O as Project Overrides

    W->>P: Read local contract
    P->>L: Resolve active stage
    L-->>W: Stage path and order
    W->>R: Load stage procedures
    W->>S: Load required constraints
    W->>F: Load declared profiles
    W->>O: Load local deviations
    W->>W: Freeze resolved rule pack
```

## Failure Posture

Resolution fails closed when a required stage, registered path, rule ID, selected profile, or non-weakenable shared rule is missing. A worker must not invent a substitute rule from memory.

## Current Migration Boundary

The new authored tree is active, but installer/compiler cutover and full deduplication are not yet complete. `.agents/.rules/` therefore remains an explicit compatibility projection rather than being deleted prematurely.
