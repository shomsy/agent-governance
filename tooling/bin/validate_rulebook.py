#!/usr/bin/env python3
"""Validate the authored Rulebook System structure without external dependencies."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence

EXPECTED_STAGES: tuple[str, ...] = (
    "00-foundation",
    "10-what-we-want",
    "20-see-the-system",
    "30-make-a-plan",
    "40-code-by-the-rules",
    "50-prove-it-works",
    "60-review-the-code",
    "70-fix-the-problem",
    "80-improve-the-code",
    "90-secure-the-code",
    "100-prepare-to-ship",
    "110-ship-the-code",
    "120-save-the-proofs",
)

HOW_TO_SCAN_ROOTS: tuple[str, ...] = (
    ".agents",
    "governance",
    "scaffolds",
    "shared-rules",
    "profiles",
    "projects",
    "tooling",
    "docs",
    "templates",
)

HOW_TO_TEMPLATE_EXCEPTIONS: frozenset[str] = frozenset()

PATH_PATTERN = re.compile(r"^\s*path:\s*['\"]?([^'\"#\n]+?)['\"]?\s*$")
TO_PATTERN = re.compile(r"^\s*to:\s*['\"]?([^'\"#\n]+?)['\"]?\s*$")
ID_PATTERN = re.compile(r"^\s*-?\s*id:\s*['\"]?([^'\"#\n]+?)['\"]?\s*$")
ORDER_PATTERN = re.compile(r"^\s*-?\s*order:\s*(\d+)\s*$")


@dataclass(frozen=True, order=True)
class ValidationIssue:
    code: str
    path: str
    message: str

    def __str__(self) -> str:
        return f"{self.code} {self.path}: {self.message}"


def relative(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def read_lines(path: Path) -> list[str]:
    try:
        return path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError):
        return []


def extract_values(path: Path, pattern: re.Pattern[str]) -> list[str]:
    values: list[str] = []
    for line in read_lines(path):
        match = pattern.match(line)
        if match:
            values.append(match.group(1).strip())
    return values


def validate_required_stages(root: Path) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    rulebook = root / "rulebook"

    for stage in EXPECTED_STAGES:
        stage_root = rulebook / stage
        if not stage_root.is_dir():
            issues.append(
                ValidationIssue(
                    "RB-STAGE-001", stage, "required lifecycle stage is missing"
                )
            )
            continue

        readme = stage_root / "README.md"
        if not readme.is_file() or not readme.read_text(encoding="utf-8").strip():
            issues.append(
                ValidationIssue(
                    "RB-STAGE-README-001",
                    relative(readme, root),
                    "stage README is missing or empty",
                )
            )

    return issues


def validate_lifecycle_registry(root: Path) -> list[ValidationIssue]:
    registry = root / "registry" / "lifecycle.yaml"
    if not registry.is_file():
        return [
            ValidationIssue(
                "RB-REGISTRY-001",
                "registry/lifecycle.yaml",
                "lifecycle registry is missing",
            )
        ]

    orders = [int(value) for value in extract_values(registry, ORDER_PATTERN)]
    expected_orders = list(range(0, 121, 10))
    issues: list[ValidationIssue] = []

    if orders != expected_orders:
        issues.append(
            ValidationIssue(
                "RB-LIFECYCLE-ORDER-001",
                "registry/lifecycle.yaml",
                f"orders must be exactly {expected_orders}, found {orders}",
            )
        )

    paths = extract_values(registry, PATH_PATTERN)
    expected_paths = [f"rulebook/{stage}" for stage in EXPECTED_STAGES]
    if paths != expected_paths:
        issues.append(
            ValidationIssue(
                "RB-LIFECYCLE-PATH-001",
                "registry/lifecycle.yaml",
                "registered lifecycle paths do not match the canonical stage order",
            )
        )

    return issues


def is_allowed_how_to_rule(path: Path, root: Path) -> bool:
    parts = relative(path, root).split("/")

    if len(parts) == 3 and parts[0] == "rulebook":
        return parts[1] in EXPECTED_STAGES

    if "rulebook" not in parts:
        return False

    rulebook_index = parts.index("rulebook")
    if rulebook_index + 2 >= len(parts):
        return False

    stage = parts[rulebook_index + 1]
    if stage not in EXPECTED_STAGES:
        return False

    if parts[0] == "profiles":
        return rulebook_index >= 3

    if parts[0] == "projects":
        return (
            len(parts) >= 6
            and parts[2] == "overrides"
            and rulebook_index == 3
        )

    return False


def canonical_rule_files(root: Path) -> list[Path]:
    candidates: list[Path] = []
    for root_name in ("rulebook", "profiles", "projects"):
        search_root = root / root_name
        if not search_root.is_dir():
            continue
        candidates.extend(search_root.rglob("how-to-*.md"))
    return sorted(path for path in candidates if is_allowed_how_to_rule(path, root))


def validate_canonical_rules(root: Path) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    rule_files = canonical_rule_files(root)

    for rule_file in rule_files:
        try:
            content = rule_file.read_text(encoding="utf-8").strip()
        except (OSError, UnicodeError):
            content = ""
        if not content:
            issues.append(
                ValidationIssue(
                    "RB-RULE-EMPTY-001",
                    relative(rule_file, root),
                    "canonical rule file is empty",
                )
            )

    registry = root / "registry" / "rules.yaml"
    if not registry.is_file():
        issues.append(
            ValidationIssue(
                "RB-REGISTRY-001",
                "registry/rules.yaml",
                "rule registry is missing",
            )
        )
        return issues

    registered = {
        value
        for value in extract_values(registry, PATH_PATTERN)
        if value.startswith("rulebook/") or "/rulebook/" in value
    }
    actual = {relative(path, root) for path in rule_files}

    for missing in sorted(actual - registered):
        issues.append(
            ValidationIssue(
                "RB-RULE-UNREGISTERED-001",
                missing,
                "canonical how-to rule is not registered",
            )
        )

    for stale in sorted(registered - actual):
        issues.append(
            ValidationIssue(
                "RB-RULE-PATH-001",
                stale,
                "registered canonical rule path does not exist",
            )
        )

    return issues


def validate_misplaced_how_to_rules(root: Path) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    seen: set[Path] = set()

    for root_name in HOW_TO_SCAN_ROOTS:
        active_root = root / root_name
        if not active_root.is_dir():
            continue
        for path in active_root.rglob("how-to-*.md"):
            relative_path = relative(path, root)
            if relative_path.startswith(".agents/archive/"):
                continue
            if path in seen:
                continue
            seen.add(path)
            if relative_path in HOW_TO_TEMPLATE_EXCEPTIONS:
                continue
            if is_allowed_how_to_rule(path, root):
                continue
            issues.append(
                ValidationIssue(
                    "RB-PLACEMENT-001",
                    relative_path,
                    "how-to rule must use the universal, profile, or project SDLC path contract",
                )
            )
    return issues


def validate_registry_paths(root: Path) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    registry_root = root / "registry"
    if not registry_root.is_dir():
        return [
            ValidationIssue(
                "RB-REGISTRY-001", "registry", "registry directory is missing"
            )
        ]

    for registry in sorted(registry_root.glob("*.yaml")):
        for registered_path in extract_values(registry, PATH_PATTERN):
            if registered_path.startswith("/"):
                continue
            target = root / registered_path
            if not target.exists():
                issues.append(
                    ValidationIssue(
                        "RB-REGISTRY-PATH-001",
                        f"{relative(registry, root)} -> {registered_path}",
                        "registered path does not exist",
                    )
                )

    mapping = root / "migrations" / "mappings" / "old-to-new-rules.yaml"
    if not mapping.is_file():
        issues.append(
            ValidationIssue(
                "RB-MIGRATION-001",
                "migrations/mappings/old-to-new-rules.yaml",
                "migration mapping is missing",
            )
        )
    else:
        for destination in extract_values(mapping, TO_PATTERN):
            if not (root / destination).exists():
                issues.append(
                    ValidationIssue(
                        "RB-MIGRATION-PATH-001",
                        destination,
                        "migration destination does not exist",
                    )
                )

    return issues


def validate_registry_ids(root: Path) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    seen: dict[str, Path] = {}
    registry_root = root / "registry"
    if not registry_root.is_dir():
        return issues

    for registry in sorted(registry_root.glob("*.yaml")):
        for rule_id in extract_values(registry, ID_PATTERN):
            previous = seen.get(rule_id)
            if previous is not None:
                issues.append(
                    ValidationIssue(
                        "RB-ID-DUPLICATE-001",
                        rule_id,
                        f"duplicate registry ID in {relative(previous, root)} and {relative(registry, root)}",
                    )
                )
            else:
                seen[rule_id] = registry
    return issues


def validate_rulebook(root: Path) -> list[ValidationIssue]:
    root = root.resolve()
    issues: list[ValidationIssue] = []
    validators: Sequence = (
        validate_required_stages,
        validate_lifecycle_registry,
        validate_canonical_rules,
        validate_misplaced_how_to_rules,
        validate_registry_paths,
        validate_registry_ids,
    )
    for validator in validators:
        issues.extend(validator(root))
    return sorted(set(issues))


def parse_args(argv: Iterable[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        default=".",
        type=Path,
        help="repository root to validate (default: current directory)",
    )
    return parser.parse_args(argv)


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(argv)
    issues = validate_rulebook(args.root)
    if issues:
        print(f"Rulebook validation failed with {len(issues)} issue(s):", file=sys.stderr)
        for issue in issues:
            print(f"- {issue}", file=sys.stderr)
        return 1

    print("Rulebook validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
