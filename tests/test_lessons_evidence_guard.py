#!/usr/bin/env python3
# SPDX-License-Identifier: MIT

"""Tests for the repository lessons-evidence guard."""

from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check-lessons-evidence.py"


class LessonsEvidenceGuardTests(unittest.TestCase):
    def run_guard(self, body: str, *changed_files: str) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as directory:
            body_path = Path(directory) / "body.md"
            body_path.write_text(body, encoding="utf-8")
            args = ["python3", str(SCRIPT), "--body-file", str(body_path)]
            for changed_file in changed_files:
                args.extend(["--changed-file", changed_file])
            return subprocess.run(
                args,
                cwd=ROOT,
                check=False,
                capture_output=True,
                text=True,
            )

    def test_accepts_lesson_ids_for_scoped_change(self) -> None:
        result = self.run_guard(
            """
## Lessons Learned

- Applicable lesson IDs and controls: LL-0002, LL-0008.
""",
            ".github/workflows/ci.yml",
        )

        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        self.assertIn("LL-0008", result.stdout)

    def test_accepts_no_applicable_lesson_with_rationale(self) -> None:
        result = self.run_guard(
            """
## Lessons Learned

- No applicable central lesson.
- Rationale: this is a first-time governance taxonomy change.
""",
            "docs/new-governance-topic.md",
        )

        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        self.assertIn("no applicable central lesson", result.stdout)

    def test_rejects_scoped_change_without_evidence(self) -> None:
        result = self.run_guard(
            """
## BLUF

- Updates a workflow.
""",
            ".github/workflows/ci.yml",
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Lessons Learned", result.stderr)

    def test_custom_scoped_pattern_can_be_used(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            body_path = Path(directory) / "body.md"
            body_path.write_text(
                """
## Lessons Learned

- Applicable lesson IDs and controls: LL-0004.
""",
                encoding="utf-8",
            )
            custom = subprocess.run(
                [
                    "python3",
                    str(SCRIPT),
                    "--body-file",
                    str(body_path),
                    "--changed-file",
                    "terraform/main.tf",
                    "--scoped-pattern",
                    r"^terraform/",
                ],
                cwd=ROOT,
                check=False,
                capture_output=True,
                text=True,
            )

        self.assertEqual(custom.returncode, 0, custom.stderr + custom.stdout)

    def test_push_event_without_pull_request_is_skipped(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            event_path = Path(directory) / "push.json"
            event_path.write_text(json.dumps({"ref": "refs/heads/codex/example"}), encoding="utf-8")
            result = subprocess.run(
                ["python3", str(SCRIPT), "--event-path", str(event_path)],
                cwd=ROOT,
                check=False,
                capture_output=True,
                text=True,
            )

        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        self.assertIn("not a pull_request", result.stdout)


if __name__ == "__main__":
    unittest.main()
