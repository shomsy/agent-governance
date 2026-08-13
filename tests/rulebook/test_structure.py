from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from tooling.bin.validate_rulebook import (
    EXPECTED_STAGES,
    ValidationIssue,
    validate_rulebook,
)


class RulebookStructureTest(unittest.TestCase):
    def test_repository_rulebook_contract_is_green(self) -> None:
        root = Path(__file__).resolve().parents[2]

        issues = validate_rulebook(root)

        self.assertEqual([], issues, "\n".join(str(issue) for issue in issues))

    def test_missing_stage_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._write_minimal_repository(root)
            missing = root / "rulebook" / EXPECTED_STAGES[-1]
            for child in missing.iterdir():
                child.unlink()
            missing.rmdir()

            issues = validate_rulebook(root)

            self.assertIn(
                ValidationIssue("RB-STAGE-001", EXPECTED_STAGES[-1], "required lifecycle stage is missing"),
                issues,
            )

    def test_misplaced_how_to_rule_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._write_minimal_repository(root)
            misplaced = root / "shared-rules" / "coding" / "how-to-cheat.md"
            misplaced.parent.mkdir(parents=True, exist_ok=True)
            misplaced.write_text("# How To Cheat\n", encoding="utf-8")

            issues = validate_rulebook(root)

            self.assertIn(
                ValidationIssue(
                    "RB-PLACEMENT-001",
                    "shared-rules/coding/how-to-cheat.md",
                    "how-to rule must use the universal, profile, or project SDLC path contract",
                ),
                issues,
            )

    def test_archived_how_to_rule_is_not_active_rulebook_surface(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._write_minimal_repository(root)
            archived = root / ".agents" / "archive" / "pilot" / "how-to-old-rule.md"
            archived.parent.mkdir(parents=True, exist_ok=True)
            archived.write_text("# Archived Rule\n", encoding="utf-8")

            issues = validate_rulebook(root)

            self.assertNotIn(
                ValidationIssue(
                    "RB-PLACEMENT-001",
                    ".agents/archive/pilot/how-to-old-rule.md",
                    "how-to rule must use the universal, profile, or project SDLC path contract",
                ),
                issues,
            )

    def test_empty_canonical_rule_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._write_minimal_repository(root)
            empty_rule = root / "rulebook" / EXPECTED_STAGES[0] / "how-to-empty.md"
            empty_rule.write_text("", encoding="utf-8")

            issues = validate_rulebook(root)

            self.assertIn(
                ValidationIssue(
                    "RB-RULE-EMPTY-001",
                    f"rulebook/{EXPECTED_STAGES[0]}/how-to-empty.md",
                    "canonical rule file is empty",
                ),
                issues,
            )

    def _write_minimal_repository(self, root: Path) -> None:
        for stage in EXPECTED_STAGES:
            stage_root = root / "rulebook" / stage
            stage_root.mkdir(parents=True, exist_ok=True)
            (stage_root / "README.md").write_text(f"# {stage}\n", encoding="utf-8")

        (root / "shared-rules").mkdir(parents=True, exist_ok=True)
        (root / "profiles").mkdir(parents=True, exist_ok=True)
        (root / "projects").mkdir(parents=True, exist_ok=True)
        (root / "registry").mkdir(parents=True, exist_ok=True)
        (root / "migrations" / "mappings").mkdir(parents=True, exist_ok=True)

        lifecycle_lines = ["schemaVersion: 1", "stages:"]
        for order, stage in enumerate(EXPECTED_STAGES):
            lifecycle_lines.extend(
                [
                    f"  - order: {order * 10}",
                    f"    path: rulebook/{stage}",
                ]
            )
        (root / "registry" / "lifecycle.yaml").write_text(
            "\n".join(lifecycle_lines) + "\n", encoding="utf-8"
        )
        (root / "registry" / "rules.yaml").write_text(
            "schemaVersion: 1\nrules: []\n", encoding="utf-8"
        )
        (root / "registry" / "shared-rules.yaml").write_text(
            "schemaVersion: 1\nsharedRules: []\n", encoding="utf-8"
        )
        (root / "registry" / "profiles.yaml").write_text(
            "schemaVersion: 1\nprofiles: []\n", encoding="utf-8"
        )
        (root / "registry" / "projects.yaml").write_text(
            "schemaVersion: 1\nprojects: []\n", encoding="utf-8"
        )
        (root / "migrations" / "mappings" / "old-to-new-rules.yaml").write_text(
            "schemaVersion: 1\nmappings: []\n", encoding="utf-8"
        )


if __name__ == "__main__":
    unittest.main()
