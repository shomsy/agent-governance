---
profileId: LANGUAGE-PHP-CODE-STYLE
category: languages
language: php
status: active
owner: rulebook-system
sourceMigration: .agents/governance/standards/coding/how-to-code-style.md
---

# PHP Code Style Profile

## Purpose

Specialize the universal coding rules for PHP projects that explicitly select this profile.

These are PHP preferences, not language-agnostic law. A project may narrow them in its local contract.

## Error Handling

- Do not leave exceptions unhandled accidentally.
- Catch an exception only when the current boundary can recover, translate, add useful context, or guarantee cleanup.
- Do not catch and silently discard failures.
- Document thrown exceptions when they are part of the public contract or required by project tooling.

## Constructors

- Prefer constructor property promotion for simple injected dependencies when it reduces repetition and remains readable.
- A constructor with one short promoted dependency may remain on one line when the project formatter permits it.
- Do not use promotion when explicit properties, validation, attributes, or initialization logic make the longer form clearer.

Example:

```php
public function __construct(private readonly QueryBuilder $queryBuilder) {}
```

## Imports And Names

- Prefer imports over fully qualified class names inside ordinary implementation code.
- Use fully qualified names only when they remove ambiguity or are required by the surrounding construct.
- Keep one concept under one imported name; aliases must communicate a real distinction.

## Named Arguments

- Use named arguments when they make call-site meaning clearer, especially for several same-typed parameters or configuration-style construction.
- Do not require named arguments for trivial calls where positional order is already obvious.
- Treat parameter names used by external consumers as part of the compatibility surface.

## Nullability

- This profile prefers explicit union syntax such as `string|null` over shorthand `?string` when the project has adopted that convention consistently.
- Do not confuse a nullable return type with the Null Object pattern.
- Use the Null Object pattern only when a real behavior-preserving object removes repeated branching and has honest semantics.
- Do not introduce `null` implicitly. Parameters and returns that accept `null` must declare it explicitly.

## Anonymous Functions

- Mark an anonymous function `static` when it does not use `$this` or object binding.
- Do not mark it `static` mechanically when binding is required.

## Modern PHP

- Use current stable PHP syntax and typing supported by the project's declared runtime.
- Prefer readonly state, enums, attributes, first-class callables, and other modern features only when they improve the contract or remove accidental complexity.
- Do not upgrade syntax beyond the project's supported PHP version.

## Validation

Apply the project's configured formatter, linter, and static-analysis tools. Style is complete only when automated checks pass and the resulting diff contains no unintended semantic change.
