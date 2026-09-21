#!/usr/bin/env python3
"""Fail-closed tests for V-model traceability and G5 dispatch preflight."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parents[2]
LIB = ROOT / "scripts" / "lib"
if str(LIB) not in sys.path:
    sys.path.insert(0, str(LIB))

from okf_tooling import (  # noqa: E402
    _acceptance_entries,
    build_v_model_snapshot,
    graph_html,
    graph_report,
    scip_index_cli,
    snapshot_html,
)
from okf_code_facts import (  # noqa: E402
    load_normalized_snapshot,
    parse_scip_protobuf,
    query_code_bindings,
    query_suspects,
    try_normalize_scip_index,
)
from okf_traceability import (  # noqa: E402
    build_traceability_report,
    g5_preflight,
    query_coverage,
    query_lineage,
    report_to_dict,
)
from okf_validation import validate_bundle  # noqa: E402


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _concept(path: Path, frontmatter: str, body: str = "# Body\n") -> None:
    _write(path, f"---\n{frontmatter.strip()}\n---\n\n{body}")


def _git_fixture(root: Path, extra: list[str] | None = None) -> None:
    subprocess.run(["git", "init"], cwd=root, check=True, capture_output=True)
    (root / "tracked.txt").write_text("ok\n", encoding="utf-8")
    files = ["tracked.txt", "project.config.yaml"] + (extra or [])
    existing = [name for name in files if (root / name).exists()]
    subprocess.run(["git", "add", *existing], cwd=root, check=True, capture_output=True)
    subprocess.run(
        ["git", "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-m", "i"],
        cwd=root,
        check=True,
        capture_output=True,
    )


def _config(root: Path, mode: str = "optional") -> None:
    _write(
        root / "project.config.yaml",
        "\n".join(
            [
                "schema_version: 1",
                "project_id: fixture-v-model",
                "name: fixture",
                "template_version: 2.3.0",
                "profile: default",
                "generated_by: launch_project",
                'generated_at: "2026-09-19T18:06:38Z"',
                "okf:",
                "  enabled: true",
                "  bundle_path: .okf",
                f"  v_model: {mode}",
            ]
        )
        + "\n",
    )


def _req(
    root: Path,
    req_id: str,
    layer: str,
    derived_from: list[str],
    verified_by: list[str],
    implemented_in: list[str] | None = None,
    extra: str = "",
) -> None:
    parents = "[" + ", ".join(derived_from) + "]"
    tests = "[" + ", ".join(verified_by) + "]"
    impl = ""
    if implemented_in is not None:
        impl = "implemented_in: [" + ", ".join(implemented_in) + "]\n"
    _concept(
        root / ".okf" / "requirements" / f"{req_id}.md",
        f"""
type: Requirement
title: {req_id}
description: fixture
status: draft
owner: test
source_of_truth: true
resource: .okf/requirements/{req_id}.md
sensitivity: internal
verification_status: unverified
req_id: {req_id}
requirement_layer: {layer}
derived_from: {parents}
verified_by: {tests}
{impl}{extra}
""",
    )


def _test(
    root: Path,
    test_id: str,
    layer: str,
    verifies: list[str],
    extra: str = "",
) -> None:
    reqs = "[" + ", ".join(verifies) + "]"
    _concept(
        root / ".okf" / "tests" / f"{test_id}.md",
        f"""
type: Test Case
title: {test_id}
description: fixture
status: draft
owner: test
source_of_truth: true
resource: .okf/tests/{test_id}.md
sensitivity: internal
verification_status: unverified
test_id: {test_id}
test_layer: {layer}
verifies: {reqs}
result: unrun
{extra}
""",
    )


def _gate(
    root: Path,
    gate_id: str,
    disposition: str = "open",
    disposition_by: str | None = None,
    extra: str = "",
    verification_status: str = "reviewed",
) -> None:
    actor = f"disposition_by: {disposition_by}\n" if disposition_by else ""
    at = "disposition_at: 2026-09-19T19:30:00+01:00\n" if disposition_by else ""
    _concept(
        root / ".okf" / "gates" / f"{gate_id}.md",
        f"""
type: Project Gate
title: {gate_id}
description: fixture gate
status: draft
owner: test
source_of_truth: true
resource: .okf/gates/{gate_id}.md
sensitivity: internal
verification_status: {verification_status}
gate_id: {gate_id}
assessment_status: ready
disposition: {disposition}
{actor}{at}{extra}
""",
    )


def _qs(root: Path, qs_id: str, qualifies: list[str], extra: str = "") -> None:
    reqs = "[" + ", ".join(qualifies) + "]"
    methods = "\n".join(f"  {req_id}: test" for req_id in qualifies)
    _concept(
        root / ".okf" / "qualification" / f"{qs_id}.md",
        f"""
type: Qualification Strategy
title: {qs_id}
description: fixture strategy
status: draft
owner: test
source_of_truth: true
resource: .okf/qualification/{qs_id}.md
sensitivity: internal
verification_status: reviewed
qs_id: {qs_id}
qualifies: {reqs}
methods:
{methods}
{extra}
""",
    )


def _sm(root: Path, sm_id: str, realizes: list[str], extra: str = "") -> None:
    reqs = "[" + ", ".join(realizes) + "]"
    _concept(
        root / ".okf" / "models" / f"{sm_id}.md",
        f"""
type: System Model
title: {sm_id}
description: fixture model
status: draft
owner: test
source_of_truth: true
resource: .okf/models/{sm_id}.md
sensitivity: internal
verification_status: reviewed
sm_id: {sm_id}
model_kind: architecture
realizes: {reqs}
{extra}
""",
    )


def _constraint(root: Path, cst_id: str, constrains: list[str] | None = None) -> None:
    targets = "[" + ", ".join(constrains or ["project"]) + "]"
    _concept(
        root / ".okf" / "constraints" / f"{cst_id}.md",
        f"""
type: Constraint
title: {cst_id}
description: fixture constraint
status: draft
owner: test
source_of_truth: true
resource: .okf/constraints/{cst_id}.md
sensitivity: internal
verification_status: reviewed
constraint_id: {cst_id}
constraint_category: legal_policy
constrains: {targets}
""",
    )


def _change_log(root: Path) -> None:
    _concept(
        root / ".okf" / "changes" / "change-log.md",
        """
type: Change Log
title: change log
description: fixture change log
status: draft
owner: test
source_of_truth: true
resource: .okf/changes/change-log.md
sensitivity: internal
verification_status: reviewed
""",
    )


def _happy_chain(root: Path) -> None:
    _req(root, "STK-001", "stakeholder", [], ["AT-001"])
    _req(root, "SYS-001", "system", ["STK-001"], ["ST-001"])
    _req(root, "SUB-001", "subsystem", ["SYS-001"], ["IT-001"])
    _req(
        root,
        "CMP-001",
        "component",
        ["SUB-001"],
        ["CT-001"],
        implemented_in=["scripts/lib/okf_traceability.py"],
    )
    _test(root, "AT-001", "acceptance", ["STK-001"])
    _test(root, "ST-001", "system", ["SYS-001"])
    _test(root, "IT-001", "integration", ["SUB-001"])
    _test(root, "CT-001", "component", ["CMP-001"])
    _qs(root, "QS-001", ["STK-001", "SYS-001", "SUB-001", "CMP-001"])
    _sm(root, "SM-001", ["SYS-001", "SUB-001", "CMP-001"])
    _constraint(root, "CST-001")
    _change_log(root)
    _write(root / "scripts" / "lib" / "okf_traceability.py", "# fixture path for implemented_in\n")
    for gate_id in (f"G{i}" for i in range(8)):
        if gate_id == "G5":
            _gate(
                root,
                "G5",
                disposition="passed",
                disposition_by="human:tester",
            )
        else:
            _gate(root, gate_id, disposition="open")


class TraceabilityValidationTests(unittest.TestCase):
    def test_required_mode_missing_qualification_strategy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _req(root, "STK-001", "stakeholder", [], ["AT-001"])
            _test(root, "AT-001", "acceptance", ["STK-001"])
            for gate_id in (f"G{i}" for i in range(8)):
                if gate_id == "G5":
                    _gate(root, "G5", disposition="passed", disposition_by="human:tester")
                else:
                    _gate(root, gate_id, disposition="open")
            messages = [issue.message for issue in build_traceability_report(root).errors]
            self.assertTrue(any("Qualification Strategy" in message for message in messages))

    def test_required_mode_unqualified_requirement(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _happy_chain(root)
            _req(root, "STK-002", "stakeholder", [], ["AT-002"])
            _test(root, "AT-002", "acceptance", ["STK-002"])
            messages = [issue.message for issue in build_traceability_report(root).errors]
            self.assertTrue(any("STK-002 is not listed" in message for message in messages))

    def test_required_mode_missing_system_model(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _req(root, "STK-001", "stakeholder", [], ["AT-001"])
            _req(root, "SYS-001", "system", ["STK-001"], ["ST-001"])
            _test(root, "AT-001", "acceptance", ["STK-001"])
            _test(root, "ST-001", "system", ["SYS-001"])
            _qs(root, "QS-001", ["STK-001", "SYS-001"])
            for gate_id in (f"G{i}" for i in range(8)):
                if gate_id == "G5":
                    _gate(root, "G5", disposition="passed", disposition_by="human:tester")
                else:
                    _gate(root, gate_id, disposition="open")
            messages = [issue.message for issue in build_traceability_report(root).errors]
            self.assertTrue(any("System Model" in message for message in messages))

    def test_required_mode_unrealized_requirement(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _happy_chain(root)
            _req(root, "SYS-002", "system", ["STK-001"], ["ST-002"])
            _test(root, "ST-002", "system", ["SYS-002"])
            _qs(root, "QS-002", ["SYS-002"])
            messages = [issue.message for issue in build_traceability_report(root).errors]
            self.assertTrue(any("SYS-002 is not listed" in message for message in messages))

    def test_system_model_rejects_stk(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _req(root, "STK-001", "stakeholder", [], ["AT-001"])
            _test(root, "AT-001", "acceptance", ["STK-001"])
            _sm(root, "SM-001", ["STK-001"])
            messages = [issue.message for issue in build_traceability_report(root).errors]
            self.assertTrue(any("not STK-001" in message or "SYS, SUB, or CMP" in message for message in messages))

    def test_required_mode_missing_constraint_and_change_log(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _req(root, "STK-001", "stakeholder", [], ["AT-001"])
            _test(root, "AT-001", "acceptance", ["STK-001"])
            _qs(root, "QS-001", ["STK-001"])
            for gate_id in (f"G{i}" for i in range(8)):
                if gate_id == "G5":
                    _gate(root, "G5", disposition="passed", disposition_by="human:tester")
                else:
                    _gate(root, gate_id, disposition="open")
            messages = [issue.message for issue in build_traceability_report(root).errors]
            self.assertTrue(any("Constraint" in message for message in messages))
            self.assertTrue(any("Change Log" in message for message in messages))

    def test_happy_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _happy_chain(root)
            report = build_traceability_report(root)
            self.assertEqual(report.errors, [], [issue.message for issue in report.errors])

    def test_missing_verified_by(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _req(root, "STK-001", "stakeholder", [], [])
            _test(root, "AT-001", "acceptance", ["STK-001"])
            messages = [issue.message for issue in build_traceability_report(root).errors]
            self.assertTrue(any("verified_by" in message for message in messages))

    def test_orphan_test(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _req(root, "STK-001", "stakeholder", [], ["AT-001"])
            _test(root, "AT-001", "acceptance", ["STK-001"])
            _test(root, "AT-002", "acceptance", ["STK-999"])
            messages = [issue.message for issue in build_traceability_report(root).errors]
            self.assertTrue(any("missing req_id STK-999" in message for message in messages))

    def test_orphan_requirement(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _req(root, "STK-001", "stakeholder", [], ["AT-999"])
            messages = [issue.message for issue in build_traceability_report(root).errors]
            self.assertTrue(any("missing test_id AT-999" in message for message in messages))

    def test_layer_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _req(root, "STK-001", "stakeholder", [], ["CT-001"])
            _test(root, "CT-001", "component", ["STK-001"])
            messages = [issue.message for issue in build_traceability_report(root).errors]
            self.assertTrue(any("layer mismatch" in message for message in messages))

    def test_circular_derived_from(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _req(root, "SYS-001", "system", ["SYS-002"], ["ST-001"])
            _req(root, "SYS-002", "system", ["SYS-001"], ["ST-002"])
            _test(root, "ST-001", "system", ["SYS-001"])
            _test(root, "ST-002", "system", ["SYS-002"])
            messages = [issue.message for issue in build_traceability_report(root).errors]
            self.assertTrue(any("circular derived_from" in message for message in messages))

    def test_duplicate_req_id(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _req(root, "STK-001", "stakeholder", [], ["AT-001"])
            _concept(
                root / ".okf" / "requirements" / "STK-001-dup.md",
                """
type: Requirement
title: dup
description: fixture
status: draft
owner: test
source_of_truth: true
resource: .okf/requirements/STK-001-dup.md
sensitivity: internal
verification_status: unverified
req_id: STK-001
requirement_layer: stakeholder
derived_from: []
verified_by: [AT-001]
""",
            )
            _test(root, "AT-001", "acceptance", ["STK-001"])
            messages = [issue.message for issue in build_traceability_report(root).errors]
            self.assertTrue(any("duplicate req_id" in message for message in messages))

    def test_agent_cannot_pass_gate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _gate(root, "G5", disposition="passed", disposition_by="process:okf-validate")
            messages = [issue.message for issue in build_traceability_report(root).errors]
            self.assertTrue(any("human:" in message for message in messages))

    def test_accepted_gate_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _gate(root, "G5", disposition="open", verification_status="accepted")
            messages = [issue.message for issue in build_traceability_report(root).errors]
            self.assertTrue(any("must not use verification_status: accepted" in message for message in messages))

    def test_validate_bundle_includes_traceability_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _req(root, "STK-001", "stakeholder", [], ["CT-001"])
            _test(root, "CT-001", "component", ["STK-001"])
            result = validate_bundle(root)
            self.assertTrue(any("layer mismatch" in issue.message for issue in result.errors))


class ElementaryGraphTests(unittest.TestCase):
    def test_generated_edge_ids_unique_and_explicit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _happy_chain(root)
            report = build_traceability_report(root)
            self.assertEqual(report.errors, [], [issue.message for issue in report.errors])
            ids = [edge["id"] for edge in report.edges]
            self.assertTrue(ids)
            self.assertEqual(len(ids), len(set(ids)))
            for edge in report.edges:
                self.assertEqual(
                    edge["id"],
                    f"edge:{edge['source']}:{edge['target']}:{edge['type']}",
                )
                self.assertEqual(edge["provenance"]["class"], "explicit")

    def test_stale_implemented_in_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _req(
                root,
                "CMP-001",
                "component",
                ["SUB-001"],
                ["CT-001"],
                implemented_in=["does-not-exist.py"],
            )
            _req(root, "SUB-001", "subsystem", ["SYS-001"], ["IT-001"])
            _req(root, "SYS-001", "system", ["STK-001"], ["ST-001"])
            _req(root, "STK-001", "stakeholder", [], ["AT-001"])
            _test(root, "AT-001", "acceptance", ["STK-001"])
            _test(root, "ST-001", "system", ["SYS-001"])
            _test(root, "IT-001", "integration", ["SUB-001"])
            _test(root, "CT-001", "component", ["CMP-001"])
            report = build_traceability_report(root)
            messages = [issue.message for issue in report.errors]
            self.assertTrue(any("does-not-exist.py" in message for message in messages))
            self.assertTrue(
                any(item.get("class") == "stale_implemented_in" for item in report.attention)
            )

    def test_lineage_up_and_down(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _happy_chain(root)
            report = build_traceability_report(root)
            lineage = query_lineage(report, "SYS-001")
            self.assertEqual(lineage["ancestors"], ["STK-001"])
            self.assertEqual(lineage["descendants"], ["SUB-001", "CMP-001"])

    def test_traceability_json_is_deterministic(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _happy_chain(root)
            first = json.dumps(report_to_dict(build_traceability_report(root)), sort_keys=True)
            second = json.dumps(report_to_dict(build_traceability_report(root)), sort_keys=True)
            self.assertEqual(first, second)

    def test_report_queries_match_cli_coverage(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _happy_chain(root)
            report = build_traceability_report(root)
            payload = report_to_dict(report)
            self.assertEqual(payload["queries"]["coverage"], query_coverage(report))
            edge_types = {edge["type"] for edge in payload["edges"]}
            self.assertNotIn("related", edge_types)
            self.assertNotIn("tested_by", edge_types)
            self.assertIn("verified_by", edge_types)


class SliceCVisualizeTests(unittest.TestCase):
    def test_v_model_html_tables_use_query_totals(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _happy_chain(root)
            report = graph_report(root, dt.date(2026, 9, 19))
            overlay = report_to_dict(build_traceability_report(root))
            report["profile"] = "v-model"
            report["v_model"] = overlay
            page = graph_html(report)
            n_over_n = overlay["queries"]["coverage"]["requirements_with_existing_tests"]["n_over_N"]
            self.assertIn(n_over_n, page)
            self.assertIn("Not gate authority", page)
            self.assertIn("Skip to V-model tables", page)
            self.assertIn("id=\"v-model-tables\"", page)
            self.assertNotIn("@understand-anything", page)
            self.assertIn("provenance.class", page)
            self.assertIn("source_of_truth", page)
            self.assertIn("verification_status", page)
            self.assertIn("gap_class", page)
            self.assertIn("Potential change suspects", page)
            self.assertIn("Potential only", page)

    def test_links_profile_omits_v_model_tables(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _req(root, "STK-001", "stakeholder", [], ["AT-001"])
            _test(root, "AT-001", "acceptance", ["STK-001"])
            report = graph_report(root, dt.date(2026, 9, 19))
            page = graph_html(report)
            self.assertNotIn("id=\"v-model-tables\"", page)

    def test_v_model_snapshot_maps_and_need(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _happy_chain(root)
            _req(
                root,
                "STK-001",
                "stakeholder",
                [],
                ["AT-001"],
                extra="acceptance_criteria:\n  - Snapshot shows the Statement of Need.\n",
            )
            _concept(
                root / ".okf" / "project.md",
                """
type: Project
title: fixture
description: fixture project
status: draft
owner: test
source_of_truth: true
resource: .okf/project.md
sensitivity: internal
verification_status: unverified
need_id: SON-001
statement_of_need: Operators need one reusable way to see coverage.
""",
            )
            payload = build_v_model_snapshot(root, dt.date(2026, 9, 19))
            page = snapshot_html(payload)
            self.assertIn("Operators need one reusable way to see coverage.", page)
            self.assertIn("SON-001", page)
            self.assertIn("High-level map", page)
            self.assertIn("Low-level map", page)
            self.assertIn("STK-001", page)
            self.assertIn("CMP-001", page)
            self.assertIn("Not gate authority", page)
            self.assertIn("Acceptance criteria (per criterion)", page)
            self.assertIn("Snapshot shows the Statement of Need.", page)
            self.assertIn("unmapped", page)
            n_over_n = payload["v_model"]["queries"]["coverage"]["requirements_with_existing_tests"]["n_over_N"]
            self.assertIn(n_over_n, page)
            self.assertIn("source_of_truth", page)
            self.assertIn("verification_status", page)
            self.assertIn("gap_class", page)
            self.assertIn("provenance.class", page)

    def test_snapshot_recovers_yaml_colon_criterion(self) -> None:
        entries = _acceptance_entries(
            [{"Validator rejects non-human disposition_by": "on passed gates."}]
        )
        self.assertEqual(len(entries), 1)
        self.assertIn("Validator rejects non-human disposition_by", entries[0]["text"])
        self.assertIn("on passed gates.", entries[0]["text"])


class DispatchG5Tests(unittest.TestCase):
    def test_open_g5_blocks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _happy_chain(root)
            _gate(root, "G5", disposition="open")
            failures = g5_preflight(root)
            self.assertTrue(failures)

    def test_human_pass_allows(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _happy_chain(root)
            self.assertEqual(g5_preflight(root), [])

    def test_expired_waiver_blocks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _happy_chain(root)
            _gate(
                root,
                "G5",
                disposition="waived",
                disposition_by="human:tester",
                extra="waiver_reason: fixture\nwaiver_expires: 2020-01-01\n",
            )
            failures = g5_preflight(root, today=__import__("datetime").date(2026, 9, 19))
            self.assertTrue(any("expired" in message for message in failures))

    def test_init_pipeline_fails_on_open_g5(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _happy_chain(root)
            _gate(root, "G5", disposition="open")
            proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "okf-dispatch"), "init-pipeline", "demo"],
                cwd=root,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("G5", proc.stderr + proc.stdout)

    def test_init_pipeline_succeeds_when_g5_passed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root)
            _happy_chain(root)
            proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "okf-dispatch"), "init-pipeline", "demo"],
                cwd=root,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr + proc.stdout)


class ScipIndexCliTests(unittest.TestCase):
    def test_missing_indexer_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "optional")
            _git_fixture(root)
            code = scip_index_cli(["--root", str(root), "--indexer", str(root / "missing")])
            self.assertEqual(code, 2)

    def test_rejects_output_outside_runtime(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "optional")
            _git_fixture(root)
            indexer = root / "fake-scip"
            indexer.write_text("#!/bin/sh\nexit 0\n")
            indexer.chmod(0o755)
            code = scip_index_cli(
                [
                    "--root",
                    str(root),
                    "--indexer",
                    str(indexer),
                    "--output",
                    ".okf/evil.scip",
                ]
            )
            self.assertEqual(code, 2)

    def test_writes_envelope_under_runtime(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "optional")
            indexer = root / "fake-scip.py"
            indexer.write_text(
                "#!/usr/bin/env python3\n"
                "import argparse\n"
                "from pathlib import Path\n"
                "parser = argparse.ArgumentParser()\n"
                "parser.add_argument('cmd', nargs='?')\n"
                "parser.add_argument('--version', action='store_true')\n"
                "parser.add_argument('--project-name')\n"
                "parser.add_argument('--project-version')\n"
                "parser.add_argument('--target-only')\n"
                "parser.add_argument('--output')\n"
                "args = parser.parse_args()\n"
                "if args.version:\n"
                "    print('fake-scip 0.0')\n"
                "    raise SystemExit(0)\n"
                "Path(args.output).write_bytes(b'fake-scip-index')\n"
            )
            indexer.chmod(0o755)
            _git_fixture(root, extra=["fake-scip.py"])
            code = scip_index_cli(
                [
                    "--root",
                    str(root),
                    "--indexer",
                    str(indexer),
                    "--output",
                    ".okf-runtime/scip/index.scip",
                ]
            )
            self.assertEqual(code, 0)
            index = root / ".okf-runtime" / "scip" / "index.scip"
            envelope = root / ".okf-runtime" / "scip" / "index.envelope.json"
            self.assertTrue(index.is_file())
            payload = json.loads(envelope.read_text())
            self.assertEqual(payload["provenance"]["class"], "extracted")
            self.assertFalse(payload["dirty"])
            self.assertEqual(payload["sha256"], hashlib.sha256(b"fake-scip-index").hexdigest())

    def test_refuses_dirty_tree(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "optional")
            indexer = root / "fake-scip.py"
            indexer.write_text("#!/usr/bin/env python3\nprint('fake')\n")
            indexer.chmod(0o755)
            _git_fixture(root)
            (root / "dirty.txt").write_text("x\n")
            code = scip_index_cli(["--root", str(root), "--indexer", str(indexer)])
            self.assertEqual(code, 2)


FIXTURES = Path(__file__).resolve().parent / "fixtures" / "scip-normalized"


class CodeFactsQueryTests(unittest.TestCase):
    def test_code_bindings_typed_hops_and_stale(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _happy_chain(root)
            _concept(
                root / ".okf" / "references" / "requirement-code-bindings.md",
                """
type: Reference
title: bindings
description: fixture
status: draft
owner: test
source_of_truth: false
resource: .okf/references/requirement-code-bindings.md
sensitivity: internal
verification_status: unverified
bindings:
  - req_id: CMP-001
    symbol_id: sym.helper
    revision: rev-a
    provenance: extracted
    review_state: unreviewed
""",
            )
            before = (root / ".okf" / "requirements" / "CMP-001.md").read_text()
            report = build_traceability_report(root)
            snapshot = load_normalized_snapshot(FIXTURES / "baseline.json")
            bindings = [
                {
                    "req_id": "CMP-001",
                    "symbol_id": "sym.helper",
                    "revision": "rev-a",
                    "dirty": False,
                    "provenance": "extracted",
                    "review_state": "unreviewed",
                    "notes": "",
                }
            ]
            payload = query_code_bindings(report, snapshot, bindings, "CMP-001")
            kinds = {hop["kind"] for hop in payload["rows"][0]["hops"]}
            self.assertEqual(kinds, {"implemented_in", "binding", "verified_by"})
            binding_hop = next(hop for hop in payload["rows"][0]["hops"] if hop["kind"] == "binding")
            self.assertEqual(binding_hop["provenance"]["class"], "extracted")
            self.assertFalse(binding_hop["stale"])
            self.assertEqual(payload["reverse"][0]["symbol_id"], "sym.helper")
            self.assertEqual(payload["confirmed"], [])
            self.assertIn("not requirement or gate pass", payload["note"].lower())
            stale_snap = load_normalized_snapshot(FIXTURES / "changed-deleted.json")
            stale_payload = query_code_bindings(report, stale_snap, bindings, "CMP-001")
            stale_hop = next(hop for hop in stale_payload["rows"][0]["hops"] if hop["kind"] == "binding")
            self.assertTrue(stale_hop["stale"])
            after = (root / ".okf" / "requirements" / "CMP-001.md").read_text()
            self.assertEqual(before, after)

    def test_suspects_three_change_types_and_prune(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _happy_chain(root)
            report = build_traceability_report(root)
            bindings = [
                {
                    "req_id": "CMP-001",
                    "symbol_id": "sym.helper",
                    "revision": "rev-a",
                    "dirty": False,
                    "provenance": "extracted",
                    "review_state": "unreviewed",
                    "notes": "",
                },
                {
                    "req_id": "CMP-001",
                    "symbol_id": "sym.caller",
                    "revision": "rev-a",
                    "dirty": False,
                    "provenance": "extracted",
                    "review_state": "unreviewed",
                    "notes": "",
                },
            ]
            baseline = load_normalized_snapshot(FIXTURES / "baseline.json")
            call = query_suspects(
                report, baseline, load_normalized_snapshot(FIXTURES / "changed-call.json"), bindings
            )
            deleted = query_suspects(
                report, baseline, load_normalized_snapshot(FIXTURES / "changed-deleted.json"), bindings
            )
            rel = query_suspects(
                report,
                baseline,
                load_normalized_snapshot(FIXTURES / "changed-relationship.json"),
                bindings,
            )
            self.assertEqual(call["confirmed"], [])
            self.assertEqual(deleted["confirmed"], [])
            self.assertEqual(rel["confirmed"], [])
            self.assertTrue(any(item["req_id"] == "CMP-001" for item in call["potential"]))
            self.assertIn("deleted_symbol", deleted["potential"][0]["reasons"])
            self.assertIn("relationship_only", rel["potential"][0]["reasons"])
            self.assertEqual(call["potential"][0]["impact_class"], "potential")
            pruned = query_suspects(
                report,
                baseline,
                load_normalized_snapshot(FIXTURES / "changed-call.json"),
                bindings,
                prune=[{"req_id": "CMP-001", "rationale": "false positive", "by": "human:tester"}],
            )
            self.assertEqual(pruned["remaining"], [])
            self.assertEqual(pruned["pruned"][0]["req_id"], "CMP-001")
            before = (root / ".okf" / "requirements" / "CMP-001.md").read_text()
            query_suspects(report, baseline, load_normalized_snapshot(FIXTURES / "changed-call.json"), bindings)
            self.assertEqual(before, (root / ".okf" / "requirements" / "CMP-001.md").read_text())


def _pb_varint(number: int) -> bytes:
    out = bytearray()
    remaining = number
    while remaining > 127:
        out.append((remaining & 0x7F) | 0x80)
        remaining >>= 7
    out.append(remaining)
    return bytes(out)


def _pb_ld(field: int, payload: bytes) -> bytes:
    return _pb_varint((field << 3) | 2) + _pb_varint(len(payload)) + payload


def _pb_var(field: int, number: int) -> bytes:
    return _pb_varint(field << 3) + _pb_varint(number)


def _pb_occurrence(line: int, symbol: str, role: int) -> bytes:
    packed = _pb_varint(line) + _pb_varint(0) + _pb_varint(1)
    return _pb_ld(1, packed) + _pb_ld(2, symbol.encode("utf-8")) + _pb_var(3, role)


def _tiny_scip_index(*, callee: Optional[str] = None) -> bytes:
    caller = "scip-python python testproj rev `mod`/caller()."
    helper = "scip-python python testproj rev `mod`/helper()."
    other = "scip-python python testproj rev `mod`/other()."
    target = callee or helper
    occs = [
        _pb_occurrence(10, caller, 1),
        _pb_occurrence(12, target, 8),
        _pb_occurrence(20, helper, 1),
    ]
    if target == other:
        occs.append(_pb_occurrence(30, other, 1))
    document = _pb_ld(1, b"lib/mod.py") + b"".join(_pb_ld(2, item) for item in occs)
    metadata = _pb_ld(3, b"file:///repo/scripts")
    return _pb_ld(1, metadata) + _pb_ld(2, document)


class ScipProtobufExtractTests(unittest.TestCase):
    def test_extracts_call_edge_and_document_prefix(self) -> None:
        snapshot = parse_scip_protobuf(_tiny_scip_index(), revision="rev")
        self.assertIsNotNone(snapshot)
        assert snapshot is not None
        ids = {item["id"] for item in snapshot["symbols"]}
        self.assertTrue(any(item.endswith("`mod`/caller().") for item in ids))
        self.assertTrue(any(item.endswith("`mod`/helper().") for item in ids))
        self.assertIn("scripts/lib/mod.py", snapshot["documents"])
        kinds = {(item["from"].split("/")[-1], item["to"].split("/")[-1], item["kind"]) for item in snapshot["relationships"]}
        self.assertIn(("caller().", "helper().", "call"), kinds)

    def test_try_normalize_reads_protobuf_and_rejects_garbage(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scip = root / "index.scip"
            scip.write_bytes(_tiny_scip_index())
            snapshot = try_normalize_scip_index(scip)
            self.assertIsNotNone(snapshot)
            garbage = root / "index.scip"
            garbage.write_bytes(b"fake-scip-index")
            self.assertIsNone(try_normalize_scip_index(garbage))

    def test_suspects_relationship_diff_from_protobuf(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _config(root, "required")
            _happy_chain(root)
            report = build_traceability_report(root)
            caller = "scip-python python testproj rev `mod`/caller()."
            helper = "scip-python python testproj rev `mod`/helper()."
            baseline = parse_scip_protobuf(_tiny_scip_index())
            assert baseline is not None
            changed = parse_scip_protobuf(
                _tiny_scip_index(callee="scip-python python testproj rev `mod`/other().")
            )
            assert changed is not None
            bindings = [
                {
                    "req_id": "CMP-001",
                    "symbol_id": caller,
                    "revision": "rev",
                    "dirty": False,
                    "provenance": "extracted",
                    "review_state": "unreviewed",
                    "notes": "",
                }
            ]
            payload = query_suspects(report, baseline, changed, bindings)
            self.assertEqual(payload["confirmed"], [])
            self.assertTrue(any(item["req_id"] == "CMP-001" for item in payload["potential"]))
            self.assertIn("relationship_only", payload["potential"][0]["reasons"])

    def test_live_index_emits_project_call_edges(self) -> None:
        path = ROOT / ".okf-runtime" / "scip" / "index.scip"
        if not path.is_file():
            self.skipTest("live SCIP index not present")
        snapshot = parse_scip_protobuf(path.read_bytes())
        self.assertIsNotNone(snapshot)
        assert snapshot is not None
        self.assertGreater(len(snapshot["relationships"]), 0)
        self.assertTrue(
            any(
                "query_code_bindings()." in item["from"] and "_is_stale()." in item["to"]
                for item in snapshot["relationships"]
            )
        )


if __name__ == "__main__":
    unittest.main()
