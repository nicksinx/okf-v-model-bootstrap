#!/usr/bin/env python3
"""Advisory language lint for requirement statements."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LIB = ROOT / "scripts" / "lib"
if str(LIB) not in sys.path:
    sys.path.insert(0, str(LIB))

from okf_req_lint import lint_requirement  # noqa: E402
from okf_traceability import ConceptRecord  # noqa: E402


def _record(req_id: str, layer: str, statement: str) -> ConceptRecord:
    return ConceptRecord(
        rel=f".okf/requirements/{req_id}.md",
        data={"type": "Requirement", "req_id": req_id, "requirement_layer": layer},
        body=f"# Requirement\n\n{statement}\n",
    )


class RequirementLintTests(unittest.TestCase):
    def test_missing_shall(self) -> None:
        findings = lint_requirement(_record("SYS-001", "system", "The system encodes IDs."))
        self.assertTrue(any("no binding shall" in item.message for item in findings))

    def test_stk_prefers_capability(self) -> None:
        findings = lint_requirement(
            _record("STK-001", "stakeholder", "The product shall provide a database.")
        )
        self.assertTrue(any("shall be able to" in item.message for item in findings))
        self.assertTrue(any("solution detail" in item.message for item in findings))

    def test_clean_stk(self) -> None:
        findings = lint_requirement(
            _record(
                "STK-001",
                "stakeholder",
                "The operator shall be able to reuse a V-model on later projects.",
            )
        )
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
