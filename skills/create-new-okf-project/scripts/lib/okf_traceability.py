#!/usr/bin/env python3
"""V-model traceability, gate preflight, and attention graph helpers."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Optional

import yaml

from okf_code_facts import (
    DEFAULT_CODE_FACTS,
    empty_snapshot,
    load_binding_register,
    load_normalized_snapshot,
    load_prune,
    query_code_bindings,
    query_suspects,
)
from okf_validation import (
    Issue,
    find_project_root,
    load_frontmatter,
)

REQ_ID_RE = re.compile(r"^(STK|SYS|SUB|CMP)-(\d{3})$")
TEST_ID_RE = re.compile(r"^(AT|ST|IT|CT)-(\d{3})$")
GATE_ID_RE = re.compile(r"^G[0-7]$")
QS_ID_RE = re.compile(r"^QS-(\d{3})$")
SM_ID_RE = re.compile(r"^SM-(\d{3})$")
CST_ID_RE = re.compile(r"^CST-(\d{3})$")
CR_ID_RE = re.compile(r"^CR-(\d{3})$")
SON_ID_RE = re.compile(r"^SON-(\d{3})$")
REALIZE_ID_RE = re.compile(r"^(SYS|SUB|CMP)-(\d{3})$")
QUALIFICATION_METHODS = frozenset({"test", "analysis", "inspection", "demonstration"})
MODEL_KINDS = frozenset({"architecture", "data", "behavior", "interface"})
ENGINEERING_ZONES = frozenset({"problem", "solution"})
CONSTRAINT_CATEGORIES = frozenset(
    {
        "performance",
        "capacity",
        "availability",
        "interoperability",
        "operability",
        "sustainability",
        "security_privacy",
        "legal_policy",
        "safety",
        "accessibility",
        "data_quality",
    }
)
CONSTRAINT_SOURCE_TYPES = frozenset({"inherited", "derived", "decision_introduced"})
CHANGE_DISPOSITIONS = frozenset({"proposed", "accepted", "rejected", "superseded"})
CORR_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9:._-]{2,127}$")
TRACKER_KEY_RE = re.compile(r"^[A-Z][A-Z0-9]+-\d+$")

REQ_LAYER_FROM_PREFIX = {
    "STK": "stakeholder",
    "SYS": "system",
    "SUB": "subsystem",
    "CMP": "component",
}
TEST_LAYER_FROM_PREFIX = {
    "AT": "acceptance",
    "ST": "system",
    "IT": "integration",
    "CT": "component",
}
REQ_LAYER_TO_TEST = {
    "stakeholder": "acceptance",
    "system": "system",
    "subsystem": "integration",
    "component": "component",
}
HUMAN_DISPOSITIONS = frozenset({"passed", "conditional", "waived"})
GATE_DISPOSITIONS = frozenset({"open", "passed", "conditional", "waived", "failed"})
ASSESSMENT_STATUSES = frozenset({"not_assessed", "ready", "blocked"})
TEST_RESULTS = frozenset({"unrun", "passed", "failed", "blocked"})
REQUIRED_GATES = tuple(f"G{i}" for i in range(8))
CUSTOMER_PROFILE_ARTEFACTS = (
    ".okf/references/customer-profile-chatgpt.md",
    ".okf/references/customer-profile-perplexity.md",
)


def _as_list(value: Any) -> list[Any]:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def _strings(value: Any) -> list[str]:
    return [item.strip() for item in _as_list(value) if isinstance(item, str) and item.strip()]


def _is_human_actor(value: Any) -> bool:
    return isinstance(value, str) and value.startswith("human:") and len(value) > 6


def _parse_date(value: Any) -> Optional[dt.date]:
    if not isinstance(value, str):
        return None
    try:
        return dt.date.fromisoformat(value)
    except ValueError:
        return None


def _parse_datetime(value: Any) -> Optional[dt.datetime]:
    if not isinstance(value, str):
        return None
    try:
        return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def load_v_model_mode(root: Path) -> str:
    path = root / "project.config.yaml"
    if not path.is_file():
        return "optional"
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError:
        return "optional"
    okf = data.get("okf") if isinstance(data, dict) else None
    if not isinstance(okf, dict):
        return "optional"
    mode = str(okf.get("v_model") or "optional").strip().lower()
    if mode not in {"required", "optional"}:
        return "optional"
    return mode


@dataclass
class ConceptRecord:
    rel: str
    data: dict[str, Any]
    body: str


@dataclass
class TraceabilityReport:
    mode: str
    root: Optional[Path] = None
    requirements: dict[str, ConceptRecord] = field(default_factory=dict)
    tests: dict[str, ConceptRecord] = field(default_factory=dict)
    gates: dict[str, ConceptRecord] = field(default_factory=dict)
    strategies: dict[str, ConceptRecord] = field(default_factory=dict)
    models: dict[str, ConceptRecord] = field(default_factory=dict)
    constraints: dict[str, ConceptRecord] = field(default_factory=dict)
    change_logs: list[ConceptRecord] = field(default_factory=list)
    changes: dict[str, ConceptRecord] = field(default_factory=dict)
    errors: list[Issue] = field(default_factory=list)
    warnings: list[Issue] = field(default_factory=list)
    attention: list[dict[str, Any]] = field(default_factory=list)
    rows: list[dict[str, Any]] = field(default_factory=list)
    edges: list[dict[str, Any]] = field(default_factory=list)

    def add_error(self, path: str, message: str) -> None:
        self.errors.append(Issue("error", path, message))

    def add_warning(self, path: str, message: str) -> None:
        self.warnings.append(Issue("warning", path, message))


def load_okf_concepts(root: Path) -> list[ConceptRecord]:
    okf = root / ".okf"
    records: list[ConceptRecord] = []
    if not okf.is_dir():
        return records
    for path in sorted(okf.rglob("*.md")):
        if path.name in {"index.md", "log.md", "INDEX.md"}:
            continue
        if path.name.startswith("TEMPLATE") or path.name == "README.md":
            continue
        try:
            data, body = load_frontmatter(path)
        except Exception:
            continue
        if not data:
            continue
        rel = path.relative_to(root).as_posix()
        records.append(ConceptRecord(rel=rel, data=data, body=body))
    return records


def _prefix(req_or_test_id: str) -> str:
    return req_or_test_id.split("-", 1)[0]


def _has_v_model_fields(data: dict[str, Any]) -> bool:
    return any(data.get(key) for key in ("req_id", "test_id", "gate_id", "requirement_layer", "test_layer"))


def _external_ids(data: dict[str, Any]) -> dict[str, Any]:
    raw = data.get("external_ids")
    return raw if isinstance(raw, dict) else {}


def _validate_external_ids(report: TraceabilityReport, record: ConceptRecord) -> Optional[str]:
    ext = _external_ids(record.data)
    if not ext:
        return None
    corr = ext.get("correlation_id")
    if corr in (None, ""):
        return None
    if not isinstance(corr, str) or not CORR_RE.fullmatch(corr):
        report.add_error(record.rel, "external_ids.correlation_id must be 3–128 URL-safe characters")
        return None
    for field_name in ("linear", "jira"):
        keys = _strings(ext.get(field_name))
        for key in keys:
            if not TRACKER_KEY_RE.fullmatch(key):
                report.add_error(
                    record.rel,
                    f"external_ids.{field_name} entry {key!r} must look like PROJ-123",
                )
    return corr


def _collect_ids(report: TraceabilityReport, records: Iterable[ConceptRecord], required: bool) -> None:
    seen_corr: dict[str, str] = {}
    for record in records:
        concept_type = record.data.get("type")
        if concept_type == "Requirement":
            if required or _has_v_model_fields(record.data):
                _register_requirement(report, record)
        elif concept_type == "Test Case":
            if required or _has_v_model_fields(record.data):
                _register_test(report, record)
        elif concept_type == "Project Gate":
            _register_gate(report, record)
        elif concept_type == "Qualification Strategy":
            _register_strategy(report, record)
        elif concept_type == "System Model":
            _register_model(report, record)
        elif concept_type == "Constraint":
            _register_constraint(report, record)
        elif concept_type == "Change Log":
            _register_change_log(report, record)
        elif concept_type == "Change Request":
            _register_change_request(report, record)
        zone = record.data.get("engineering_zone")
        if zone is not None and zone not in ENGINEERING_ZONES:
            report.add_error(record.rel, "engineering_zone must be problem or solution")
        corr = _validate_external_ids(report, record)
        if corr:
            prior = seen_corr.get(corr)
            if prior and prior != record.rel:
                report.add_error(record.rel, f"duplicate external_ids.correlation_id {corr} (also {prior})")
            else:
                seen_corr[corr] = record.rel


def _register_requirement(report: TraceabilityReport, record: ConceptRecord) -> None:
    req_id = record.data.get("req_id")
    layer = record.data.get("requirement_layer")
    if not isinstance(req_id, str) or not REQ_ID_RE.fullmatch(req_id):
        report.add_error(record.rel, "req_id must match STK|SYS|SUB|CMP-###")
        return
    expected_layer = REQ_LAYER_FROM_PREFIX[_prefix(req_id)]
    if layer != expected_layer:
        report.add_error(
            record.rel,
            f"requirement_layer must be {expected_layer} for {req_id}",
        )
    if req_id in report.requirements:
        report.add_error(record.rel, f"duplicate req_id {req_id} (also {report.requirements[req_id].rel})")
        return
    report.requirements[req_id] = record
    if expected_layer != "stakeholder" and not _strings(record.data.get("derived_from")):
        report.add_error(record.rel, "derived_from is required except for STK requirements")
    if expected_layer == "stakeholder" and _strings(record.data.get("derived_from")):
        report.add_error(record.rel, "STK requirements must not declare derived_from parents")
    for parent in _strings(record.data.get("stems_from")):
        if not SON_ID_RE.fullmatch(parent):
            report.add_error(record.rel, f"stems_from contains invalid need_id {parent}")
            continue
        _edge(report, parent, req_id, "stems_from")
    if not _strings(record.data.get("verified_by")):
        report.add_error(record.rel, "verified_by must list at least one test_id")
    if expected_layer == "component" and not _strings(record.data.get("implemented_in")):
        report.add_error(record.rel, "CMP requirements require implemented_in paths")


def _register_test(report: TraceabilityReport, record: ConceptRecord) -> None:
    test_id = record.data.get("test_id")
    layer = record.data.get("test_layer")
    if not isinstance(test_id, str) or not TEST_ID_RE.fullmatch(test_id):
        report.add_error(record.rel, "test_id must match AT|ST|IT|CT-###")
        return
    expected_layer = TEST_LAYER_FROM_PREFIX[_prefix(test_id)]
    if layer != expected_layer:
        report.add_error(record.rel, f"test_layer must be {expected_layer} for {test_id}")
    if test_id in report.tests:
        report.add_error(record.rel, f"duplicate test_id {test_id} (also {report.tests[test_id].rel})")
        return
    report.tests[test_id] = record
    if not _strings(record.data.get("verifies")):
        report.add_error(record.rel, "verifies must list at least one req_id")
    result = record.data.get("result")
    if result is not None and result not in TEST_RESULTS:
        report.add_error(record.rel, "result must be unrun, passed, failed, or blocked")


def _register_gate(report: TraceabilityReport, record: ConceptRecord) -> None:
    gate_id = record.data.get("gate_id")
    if not isinstance(gate_id, str) or not GATE_ID_RE.fullmatch(gate_id):
        report.add_error(record.rel, "gate_id must be G0–G7")
        return
    if gate_id in report.gates:
        report.add_error(record.rel, f"duplicate gate_id {gate_id} (also {report.gates[gate_id].rel})")
        return
    report.gates[gate_id] = record
    assessment = record.data.get("assessment_status")
    if assessment is not None and assessment not in ASSESSMENT_STATUSES:
        report.add_error(record.rel, "assessment_status must be not_assessed, ready, or blocked")
    disposition = record.data.get("disposition")
    if disposition is None:
        report.add_error(record.rel, "Project Gate requires disposition")
        return
    if disposition not in GATE_DISPOSITIONS:
        report.add_error(record.rel, "disposition must be open, passed, conditional, waived, or failed")
    if disposition in HUMAN_DISPOSITIONS:
        if not _is_human_actor(record.data.get("disposition_by")):
            report.add_error(
                record.rel,
                "passed, conditional, and waived dispositions require disposition_by human:…",
            )
        if not _parse_datetime(record.data.get("disposition_at")):
            report.add_error(record.rel, "human dispositions require disposition_at ISO-8601 datetime")
    if disposition == "waived":
        if not _strings(record.data.get("waiver_reason")):
            report.add_error(record.rel, "waived gates require waiver_reason")
        if _parse_date(record.data.get("waiver_expires")) is None:
            report.add_error(record.rel, "waived gates require waiver_expires YYYY-MM-DD")
    if record.data.get("verification_status") == "accepted":
        report.add_error(record.rel, "Project Gate must not use verification_status: accepted")


def _register_strategy(report: TraceabilityReport, record: ConceptRecord) -> None:
    qs_id = record.data.get("qs_id")
    if not isinstance(qs_id, str) or not QS_ID_RE.fullmatch(qs_id):
        report.add_error(record.rel, "qs_id must match QS-###")
        return
    if qs_id in report.strategies:
        report.add_error(record.rel, f"duplicate qs_id {qs_id} (also {report.strategies[qs_id].rel})")
        return
    report.strategies[qs_id] = record
    qualifies = _strings(record.data.get("qualifies"))
    if not qualifies:
        report.add_error(record.rel, "Qualification Strategy requires a non-empty qualifies list")
    methods = record.data.get("methods")
    if methods is not None and not isinstance(methods, dict):
        report.add_error(record.rel, "methods must be a mapping of req_id to qualification method")
        methods = {}
    method_map = methods if isinstance(methods, dict) else {}
    for req_id in qualifies:
        if not REQ_ID_RE.fullmatch(req_id):
            report.add_error(record.rel, f"qualifies contains invalid req_id {req_id}")
            continue
        _edge(report, qs_id, req_id, "qualifies")
        method = method_map.get(req_id)
        if method is None:
            report.add_error(record.rel, f"methods must include {req_id}")
        elif method not in QUALIFICATION_METHODS:
            report.add_error(
                record.rel,
                f"methods.{req_id} must be test, analysis, inspection, or demonstration",
            )
    if record.data.get("verification_status") == "accepted":
        report.add_error(
            record.rel,
            "Qualification Strategy must not use verification_status: accepted; "
            "acceptance is recorded on tests and human gate disposition",
        )


def _register_model(report: TraceabilityReport, record: ConceptRecord) -> None:
    sm_id = record.data.get("sm_id")
    if not isinstance(sm_id, str) or not SM_ID_RE.fullmatch(sm_id):
        report.add_error(record.rel, "sm_id must match SM-###")
        return
    if sm_id in report.models:
        report.add_error(record.rel, f"duplicate sm_id {sm_id} (also {report.models[sm_id].rel})")
        return
    report.models[sm_id] = record
    kind = record.data.get("model_kind")
    if kind not in MODEL_KINDS:
        report.add_error(record.rel, "model_kind must be architecture, data, behavior, or interface")
    realizes = _strings(record.data.get("realizes"))
    if not realizes:
        report.add_error(record.rel, "System Model requires a non-empty realizes list")
    for req_id in realizes:
        if req_id.startswith("STK-") or not REALIZE_ID_RE.fullmatch(req_id):
            report.add_error(record.rel, f"realizes must be SYS, SUB, or CMP (not {req_id})")
            continue
        _edge(report, sm_id, req_id, "realizes")
    if record.data.get("verification_status") == "accepted":
        report.add_error(
            record.rel,
            "System Model must not use verification_status: accepted; "
            "models allocate solution structure and do not accept requirements",
        )


def _register_constraint(report: TraceabilityReport, record: ConceptRecord) -> None:
    cst_id = record.data.get("constraint_id")
    if not isinstance(cst_id, str) or not CST_ID_RE.fullmatch(cst_id):
        report.add_error(record.rel, "constraint_id must match CST-###")
        return
    if cst_id in report.constraints:
        report.add_error(record.rel, f"duplicate constraint_id {cst_id} (also {report.constraints[cst_id].rel})")
        return
    report.constraints[cst_id] = record
    category = record.data.get("constraint_category")
    if category not in CONSTRAINT_CATEGORIES:
        report.add_error(
            record.rel,
            "constraint_category must be a project taxonomy value "
            "(performance, capacity, availability, interoperability, operability, "
            "sustainability, security_privacy, legal_policy, safety, accessibility, data_quality)",
        )
    source_type = record.data.get("source_type")
    if source_type is not None and source_type not in CONSTRAINT_SOURCE_TYPES:
        report.add_error(record.rel, "source_type must be inherited, derived, or decision_introduced")
    targets = _strings(record.data.get("constrains"))
    if not targets:
        report.add_error(record.rel, "Constraint requires a non-empty constrains list")
    for target in targets:
        if target == "project":
            _edge(report, cst_id, "project", "constrains")
            continue
        if not REQ_ID_RE.fullmatch(target):
            report.add_error(record.rel, f"constrains contains invalid target {target}")
            continue
        _edge(report, cst_id, target, "constrains")
    if record.data.get("verification_status") == "accepted":
        report.add_error(
            record.rel,
            "Constraint must not use verification_status: accepted; "
            "constraints bound design and change impact, they do not accept requirements",
        )


def _register_change_log(report: TraceabilityReport, record: ConceptRecord) -> None:
    if report.change_logs:
        report.add_error(
            record.rel,
            f"duplicate Change Log (also {report.change_logs[0].rel})",
        )
        return
    report.change_logs.append(record)
    if record.data.get("verification_status") == "accepted":
        report.add_error(record.rel, "Change Log must not use verification_status: accepted")


def _register_change_request(report: TraceabilityReport, record: ConceptRecord) -> None:
    change_id = record.data.get("change_id")
    if not isinstance(change_id, str) or not CR_ID_RE.fullmatch(change_id):
        report.add_error(record.rel, "change_id must match CR-###")
        return
    if change_id in report.changes:
        report.add_error(record.rel, f"duplicate change_id {change_id} (also {report.changes[change_id].rel})")
        return
    report.changes[change_id] = record
    if not _strings(record.data.get("affects")):
        report.add_error(record.rel, "Change Request requires a non-empty affects list")
    disposition = record.data.get("disposition")
    if disposition is not None and disposition not in CHANGE_DISPOSITIONS:
        report.add_error(record.rel, "disposition must be proposed, accepted, rejected, or superseded")
    if disposition in {"accepted", "rejected"} and not _is_human_actor(record.data.get("disposition_by")):
        report.add_error(record.rel, "accepted and rejected change requests require disposition_by human:…")


def _check_project_need(report: TraceabilityReport, records: Iterable[ConceptRecord]) -> None:
    for record in records:
        if record.data.get("type") != "Project":
            continue
        need = record.data.get("statement_of_need")
        body = record.body or ""
        if not (isinstance(need, str) and need.strip()) and "## Statement of Need" not in body:
            report.add_error(
                record.rel,
                "Project must define an encompassing Statement of Need "
                "(frontmatter statement_of_need or a ## Statement of Need section)",
            )
        need_id = record.data.get("need_id")
        if need_id is not None and (not isinstance(need_id, str) or not SON_ID_RE.fullmatch(need_id)):
            report.add_error(record.rel, "need_id must match SON-###")
        elif report.mode == "required" and not (isinstance(need_id, str) and SON_ID_RE.fullmatch(need_id)):
            report.add_error(record.rel, "v_model required: Project must set need_id as SON-###")


def _check_qualification_coverage(report: TraceabilityReport) -> None:
    covered: set[str] = set()
    for qs_id, record in report.strategies.items():
        for req_id in _strings(record.data.get("qualifies")):
            if req_id not in report.requirements:
                report.add_error(record.rel, f"qualifies references missing req_id {req_id}")
                continue
            covered.add(req_id)
            _edge(report, req_id, qs_id, "qualified_by")
    if report.mode != "required" and not report.strategies:
        return
    if report.mode == "required" and report.requirements and not report.strategies:
        report.add_error(
            ".okf/qualification",
            "v_model required but no Qualification Strategy exists; "
            "requirements cannot be accepted without a testing strategy artefact",
        )
        report.attention.append(
            {
                "rank": 1,
                "class": "missing_qualification_strategy",
                "path": ".okf/qualification",
            }
        )
    for req_id, record in report.requirements.items():
        if req_id in covered:
            continue
        if report.mode == "required" or report.strategies:
            report.add_error(
                record.rel,
                f"{req_id} is not listed in any Qualification Strategy qualifies list",
            )
        report.attention.append(
            {
                "rank": 1,
                "class": "unqualified_requirement",
                "req_id": req_id,
                "path": record.rel,
            }
        )


def _realizable_requirements(report: TraceabilityReport) -> dict[str, ConceptRecord]:
    return {
        req_id: record
        for req_id, record in report.requirements.items()
        if _prefix(req_id) in {"SYS", "SUB", "CMP"}
    }


def _check_model_coverage(report: TraceabilityReport) -> None:
    covered: set[str] = set()
    for sm_id, record in report.models.items():
        for req_id in _strings(record.data.get("realizes")):
            if not REALIZE_ID_RE.fullmatch(req_id):
                continue
            if req_id not in report.requirements:
                report.add_error(record.rel, f"realizes references missing req_id {req_id}")
                continue
            covered.add(req_id)
            _edge(report, req_id, sm_id, "realized_by")
    realizable = _realizable_requirements(report)
    if report.mode != "required" and not report.models:
        return
    if report.mode == "required" and realizable and not report.models:
        report.add_error(
            ".okf/models",
            "v_model required but no System Model exists; "
            "SYS, SUB, and CMP requirements must be realized before G4",
        )
        report.attention.append(
            {
                "rank": 1,
                "class": "missing_system_model",
                "path": ".okf/models",
            }
        )
    for req_id, record in realizable.items():
        if req_id in covered:
            continue
        if report.mode == "required" or report.models:
            report.add_error(
                record.rel,
                f"{req_id} is not listed in any System Model realizes list",
            )
        report.attention.append(
            {
                "rank": 1,
                "class": "unrealized_requirement",
                "req_id": req_id,
                "path": record.rel,
            }
        )


def _check_constraint_and_change_coverage(report: TraceabilityReport) -> None:
    for record in report.constraints.values():
        for target in _strings(record.data.get("constrains")):
            if target != "project" and target not in report.requirements:
                report.add_error(record.rel, f"constrains references missing req_id {target}")
    if report.mode != "required":
        return
    if report.requirements and not report.constraints:
        report.add_error(
            ".okf/constraints",
            "v_model required but no Constraint exists; "
            "design and change impact need at least one CST-###",
        )
        report.attention.append(
            {
                "rank": 1,
                "class": "missing_constraint",
                "path": ".okf/constraints",
            }
        )
    if report.requirements and not report.change_logs:
        report.add_error(
            ".okf/changes",
            "v_model required but no Change Log exists; "
            "refer to .okf/changes/change-log.md from project.md",
        )
        report.attention.append(
            {
                "rank": 1,
                "class": "missing_change_log",
                "path": ".okf/changes",
            }
        )


def generated_edge_id(source: str, target: str, edge_type: str) -> str:
    return f"edge:{source}:{target}:{edge_type}"


def _edge(
    report: TraceabilityReport,
    source: str,
    target: str,
    edge_type: str,
    provenance_class: str = "explicit",
) -> None:
    report.edges.append(
        {
            "id": generated_edge_id(source, target, edge_type),
            "source": source,
            "target": target,
            "type": edge_type,
            "provenance": {"class": provenance_class},
        }
    )


def _implemented_in_issue(root: Path, rel_path: str) -> Optional[str]:
    if rel_path.startswith("/") or rel_path.startswith("~"):
        return f"implemented_in must be a repo-relative path: {rel_path}"
    if ".." in Path(rel_path).parts:
        return f"implemented_in must not contain ..: {rel_path}"
    target = root / rel_path
    if not target.exists():
        return f"implemented_in path does not exist: {rel_path}"
    try:
        target.resolve().relative_to(root.resolve())
    except ValueError:
        return f"implemented_in path resolves outside the repository: {rel_path}"
    return None


def _check_requirement_edges(report: TraceabilityReport, root: Path) -> None:
    for req_id, record in report.requirements.items():
        req_layer = REQ_LAYER_FROM_PREFIX[_prefix(req_id)]
        for parent in _strings(record.data.get("derived_from")):
            if parent not in report.requirements:
                report.add_error(record.rel, f"derived_from references missing req_id {parent}")
                report.attention.append(
                    {
                        "rank": 1,
                        "class": "missing_parent",
                        "req_id": req_id,
                        "detail": parent,
                        "path": record.rel,
                    }
                )
                continue
            _edge(report, req_id, parent, "derived_from")
        for test_id in _strings(record.data.get("verified_by")):
            test = report.tests.get(test_id)
            if test is None:
                report.add_error(record.rel, f"verified_by references missing test_id {test_id}")
                report.attention.append(
                    {
                        "rank": 1,
                        "class": "missing_test",
                        "req_id": req_id,
                        "detail": test_id,
                        "path": record.rel,
                    }
                )
                continue
            test_layer = TEST_LAYER_FROM_PREFIX[_prefix(test_id)]
            if REQ_LAYER_TO_TEST[req_layer] != test_layer:
                report.add_error(
                    record.rel,
                    f"layer mismatch: {req_id} ({req_layer}) cannot be verified by {test_id} ({test_layer})",
                )
                report.attention.append(
                    {
                        "rank": 2,
                        "class": "layer_mismatch",
                        "req_id": req_id,
                        "test_id": test_id,
                        "path": record.rel,
                    }
                )
            if req_id not in _strings(test.data.get("verifies")):
                report.add_error(
                    record.rel,
                    f"one-sided edge: {req_id} lists {test_id} but the test does not verify it",
                )
            _edge(report, req_id, test_id, "verified_by")
        for path in _strings(record.data.get("implemented_in")):
            _edge(report, req_id, path, "implemented_in")
            stale = _implemented_in_issue(root, path)
            if stale:
                report.add_error(record.rel, stale)
                report.attention.append(
                    {
                        "rank": 4,
                        "class": "stale_implemented_in",
                        "req_id": req_id,
                        "detail": path,
                        "path": record.rel,
                    }
                )
        if req_layer == "component" and not _strings(record.data.get("implemented_in")):
            report.attention.append(
                {
                    "rank": 4,
                    "class": "unmapped_code",
                    "req_id": req_id,
                    "path": record.rel,
                }
            )


def _check_test_edges(report: TraceabilityReport) -> None:
    for test_id, record in report.tests.items():
        test_layer = TEST_LAYER_FROM_PREFIX[_prefix(test_id)]
        for req_id in _strings(record.data.get("verifies")):
            req = report.requirements.get(req_id)
            if req is None:
                report.add_error(record.rel, f"verifies references missing req_id {req_id}")
                report.attention.append(
                    {
                        "rank": 1,
                        "class": "orphan_test",
                        "test_id": test_id,
                        "detail": req_id,
                        "path": record.rel,
                    }
                )
                continue
            req_layer = REQ_LAYER_FROM_PREFIX[_prefix(req_id)]
            if REQ_LAYER_TO_TEST[req_layer] != test_layer:
                report.add_error(
                    record.rel,
                    f"layer mismatch: {test_id} ({test_layer}) cannot verify {req_id} ({req_layer})",
                )
            if test_id not in _strings(req.data.get("verified_by")):
                report.add_error(
                    record.rel,
                    f"one-sided edge: {test_id} verifies {req_id} but the requirement does not list it",
                )
            _edge(report, test_id, req_id, "verifies")
        result = record.data.get("result")
        if result in {"failed", "blocked"}:
            report.attention.append(
                {
                    "rank": 3,
                    "class": "failed_or_blocked_test",
                    "test_id": test_id,
                    "path": record.rel,
                    "detail": result,
                }
            )


def _check_cycles(report: TraceabilityReport) -> None:
    graph = {
        req_id: _strings(record.data.get("derived_from"))
        for req_id, record in report.requirements.items()
    }
    visiting: set[str] = set()
    visited: set[str] = set()

    def walk(node: str, stack: list[str]) -> None:
        if node in visiting:
            cycle = " -> ".join(stack[stack.index(node) :] + [node])
            report.add_error(
                report.requirements[node].rel,
                f"circular derived_from: {cycle}",
            )
            report.attention.append(
                {
                    "rank": 2,
                    "class": "circular_derived_from",
                    "req_id": node,
                    "detail": cycle,
                    "path": report.requirements[node].rel,
                }
            )
            return
        if node in visited or node not in graph:
            return
        visiting.add(node)
        for parent in graph[node]:
            walk(parent, stack + [parent])
        visiting.remove(node)
        visited.add(node)

    for req_id in graph:
        walk(req_id, [req_id])


def _stk_reachable(report: TraceabilityReport, req_id: str, seen: Optional[set[str]] = None) -> bool:
    seen = seen if seen is not None else set()
    if req_id in seen or req_id not in report.requirements:
        return False
    if _prefix(req_id) == "STK":
        return True
    seen.add(req_id)
    return any(
        _stk_reachable(report, parent, seen)
        for parent in _strings(report.requirements[req_id].data.get("derived_from"))
    )


def _check_cmp_chain(report: TraceabilityReport) -> None:
    for req_id, record in report.requirements.items():
        if _prefix(req_id) != "CMP":
            continue
        if not _stk_reachable(report, req_id):
            report.add_error(record.rel, f"{req_id} has no derived_from chain to an STK requirement")
            report.attention.append(
                {
                    "rank": 1,
                    "class": "broken_stk_chain",
                    "req_id": req_id,
                    "path": record.rel,
                }
            )


def _linked_paths(record: ConceptRecord) -> set[str]:
    paths = set(_strings(record.data.get("related")))
    for source in record.data.get("sources") or []:
        if isinstance(source, dict) and isinstance(source.get("resource"), str):
            paths.add(source["resource"])
    return paths


def _check_customer_profiles(report: TraceabilityReport) -> None:
    for req_id, record in report.requirements.items():
        if _prefix(req_id) != "STK":
            continue
        linked = _linked_paths(record)
        missing = [path for path in CUSTOMER_PROFILE_ARTEFACTS if path not in linked]
        if not missing:
            continue
        report.add_warning(
            record.rel,
            "STK requirements should reference both customer-profile artefacts: "
            + ", ".join(missing),
        )
        report.attention.append(
            {
                "rank": 5,
                "class": "missing_customer_profile",
                "req_id": req_id,
                "path": record.rel,
                "detail": ", ".join(missing),
            }
        )


def _check_required_gates(report: TraceabilityReport) -> None:
    if report.mode != "required":
        return
    for gate_id in REQUIRED_GATES:
        if gate_id not in report.gates:
            report.add_error(".okf/gates", f"v_model required but gate {gate_id} is missing")
    g5 = report.gates.get("G5")
    if g5 and g5.data.get("disposition") not in HUMAN_DISPOSITIONS | {"failed"}:
        report.attention.append(
            {
                "rank": 6,
                "class": "g5_not_disposed",
                "gate_id": "G5",
                "path": g5.rel,
                "detail": g5.data.get("disposition"),
            }
        )


def _matrix_rows(report: TraceabilityReport) -> None:
    for req_id, record in sorted(report.requirements.items()):
        tests = []
        gap = "covered"
        for test_id in _strings(record.data.get("verified_by")):
            test = report.tests.get(test_id)
            result = test.data.get("result", "unrun") if test else "missing"
            tests.append({"test_id": test_id, "result": result})
            if test is None:
                gap = "missing_test"
            elif result in {"failed", "blocked"} and gap == "covered":
                gap = str(result)
            elif result == "unrun" and gap == "covered":
                gap = "unrun"
        if not tests:
            gap = "orphan_requirement"
        report.rows.append(
            {
                "req_id": req_id,
                "layer": record.data.get("requirement_layer"),
                "title": record.data.get("title"),
                "path": record.rel,
                "derived_from": _strings(record.data.get("derived_from")),
                "stems_from": _strings(record.data.get("stems_from")),
                "verified_by": tests,
                "implemented_in": _strings(record.data.get("implemented_in")),
                "acceptance_criteria": _as_list(record.data.get("acceptance_criteria")),
                "external_ids": _external_ids(record.data),
                "gap_class": gap,
                "source_of_truth": record.data.get("source_of_truth"),
                "verification_status": record.data.get("verification_status"),
            }
        )


def build_traceability_report(root: Path) -> TraceabilityReport:
    root = root.resolve()
    report = TraceabilityReport(mode=load_v_model_mode(root), root=root)
    records = load_okf_concepts(root)
    if report.mode == "required" and not records:
        report.add_error(".okf", "v_model is required but no concepts were loaded")
    _collect_ids(report, records, required=report.mode == "required")
    _check_project_need(report, records)
    _check_requirement_edges(report, root)
    _check_test_edges(report)
    _check_cycles(report)
    _check_cmp_chain(report)
    _check_customer_profiles(report)
    _check_qualification_coverage(report)
    _check_model_coverage(report)
    _check_constraint_and_change_coverage(report)
    _check_required_gates(report)
    _matrix_rows(report)
    for gate_id, record in report.gates.items():
        for item in _strings(record.data.get("evidence")):
            _edge(report, gate_id, item, "gate_covers")
    report.attention.sort(key=lambda item: (item.get("rank", 99), item.get("req_id") or "", item.get("test_id") or ""))
    _finalize_edges(report)
    return report


def _finalize_edges(report: TraceabilityReport) -> None:
    seen: set[str] = set()
    for edge in report.edges:
        edge_id = str(edge.get("id") or "")
        if not edge_id:
            report.add_error(".okf", "generated edge is missing id")
            continue
        if edge_id in seen:
            report.add_error(".okf", f"duplicate generated edge id {edge_id}")
        seen.add(edge_id)
    report.edges.sort(key=lambda edge: (str(edge.get("id")), str(edge.get("source")), str(edge.get("target"))))


def _child_map(report: TraceabilityReport) -> dict[str, list[str]]:
    children: dict[str, list[str]] = {}
    for req_id, record in report.requirements.items():
        for parent in _strings(record.data.get("derived_from")):
            children.setdefault(parent, []).append(req_id)
    for values in children.values():
        values.sort()
    return children


def query_lineage(report: TraceabilityReport, req_id: str) -> dict[str, Any]:
    if req_id not in report.requirements:
        return {
            "query": "lineage",
            "req_id": req_id,
            "error": f"unknown req_id {req_id}",
            "ancestors": [],
            "descendants": [],
            "scope": "derived_from",
            "mode": report.mode,
            "note": "Reachability is not confirmed change impact.",
        }
    ancestors: list[str] = []
    seen: set[str] = set()
    queue = list(_strings(report.requirements[req_id].data.get("derived_from")))
    while queue:
        parent = queue.pop(0)
        if parent in seen:
            continue
        seen.add(parent)
        ancestors.append(parent)
        record = report.requirements.get(parent)
        if record:
            queue.extend(_strings(record.data.get("derived_from")))
    descendants: list[str] = []
    seen_down: set[str] = set()
    children = _child_map(report)
    queue = list(children.get(req_id, []))
    while queue:
        child = queue.pop(0)
        if child in seen_down:
            continue
        seen_down.add(child)
        descendants.append(child)
        queue.extend(children.get(child, []))
    return {
        "query": "lineage",
        "req_id": req_id,
        "ancestors": ancestors,
        "descendants": descendants,
        "n_over_N": {
            "ancestors": f"{len(ancestors)}/{len(report.requirements)}",
            "descendants": f"{len(descendants)}/{len(report.requirements)}",
        },
        "scope": "derived_from",
        "mode": report.mode,
        "note": "Reachability is not confirmed change impact.",
    }


def _qualified_ids(report: TraceabilityReport) -> set[str]:
    ids: set[str] = set()
    for record in report.strategies.values():
        ids.update(_strings(record.data.get("qualifies")))
    return ids


def _realized_ids(report: TraceabilityReport) -> set[str]:
    ids: set[str] = set()
    for record in report.models.values():
        ids.update(_strings(record.data.get("realizes")))
    return ids


def query_coverage(report: TraceabilityReport) -> dict[str, Any]:
    total = len(report.requirements)
    with_existing_test = 0
    fully_passing = 0
    for row in report.rows:
        tests = row.get("verified_by") or []
        if tests and all(item.get("result") != "missing" for item in tests):
            with_existing_test += 1
        if row.get("gap_class") == "covered":
            fully_passing += 1
    qualified = _qualified_ids(report)
    realized = _realized_ids(report)
    solution_reqs = [req_id for req_id in report.requirements if _prefix(req_id) != "STK"]
    stale = [item for item in report.attention if item.get("class") == "stale_implemented_in"]
    impl_listed = sum(1 for row in report.rows if row.get("implemented_in"))
    return {
        "query": "coverage",
        "mode": report.mode,
        "scope": "live bundle HEAD",
        "requirements_with_existing_tests": {
            "n": with_existing_test,
            "N": total,
            "n_over_N": f"{with_existing_test}/{total}",
        },
        "requirements_fully_passing": {
            "n": fully_passing,
            "N": total,
            "n_over_N": f"{fully_passing}/{total}",
        },
        "qualification": {
            "n": sum(1 for req_id in report.requirements if req_id in qualified),
            "N": total,
            "n_over_N": f"{sum(1 for req_id in report.requirements if req_id in qualified)}/{total}",
        },
        "system_model_realization": {
            "n": sum(1 for req_id in solution_reqs if req_id in realized),
            "N": len(solution_reqs),
            "n_over_N": f"{sum(1 for req_id in solution_reqs if req_id in realized)}/{len(solution_reqs)}",
        },
        "implemented_in_listed": {
            "n": impl_listed,
            "N": total,
            "n_over_N": f"{impl_listed}/{total}",
        },
        "stale_implemented_in": {
            "n": len(stale),
            "N": impl_listed,
            "n_over_N": f"{len(stale)}/{impl_listed}",
        },
        "note": "Counts are coverage, not quality scores.",
    }


def query_orphans(report: TraceabilityReport) -> dict[str, Any]:
    missing_tests = [
        row["req_id"]
        for row in report.rows
        if row.get("gap_class") in {"orphan_requirement", "missing_test"}
    ]
    missing_reqs: list[str] = []
    for test_id, record in sorted(report.tests.items()):
        for req_id in _strings(record.data.get("verifies")):
            if req_id not in report.requirements:
                missing_reqs.append(f"{test_id}->{req_id}")
    qualified = _qualified_ids(report)
    realized = _realized_ids(report)
    unqualified = [req_id for req_id in sorted(report.requirements) if req_id not in qualified]
    unrealized = [
        req_id
        for req_id in sorted(report.requirements)
        if _prefix(req_id) != "STK" and req_id not in realized
    ]
    return {
        "query": "orphans",
        "mode": report.mode,
        "requirements_missing_tests": missing_tests,
        "tests_missing_requirements": missing_reqs,
        "unqualified_requirements": unqualified,
        "unrealized_solution_requirements": unrealized,
        "n_over_N": {
            "requirements_missing_tests": f"{len(missing_tests)}/{len(report.requirements)}",
            "tests_missing_requirements": f"{len(missing_reqs)}/{len(report.tests)}",
        },
    }


def query_stale_paths(report: TraceabilityReport) -> dict[str, Any]:
    items = [
        {
            "req_id": item.get("req_id"),
            "path": item.get("detail"),
            "concept": item.get("path"),
        }
        for item in report.attention
        if item.get("class") == "stale_implemented_in"
    ]
    listed = sum(len(row.get("implemented_in") or []) for row in report.rows)
    return {
        "query": "stale_paths",
        "mode": report.mode,
        "paths": items,
        "n_over_N": f"{len(items)}/{listed}",
        "note": "File existence only; no AST or symbol index.",
    }


def query_explain_attention(report: TraceabilityReport) -> dict[str, Any]:
    return {
        "query": "explain_attention",
        "mode": report.mode,
        "attention": report.attention,
        "n_over_N": f"{len(report.attention)}/{len(report.rows) or 0}",
        "note": "Ranked structural gaps. Not a safety or business criticality score.",
    }


def _default_bindings(report: TraceabilityReport) -> list[dict[str, Any]]:
    if report.root is None:
        return []
    return load_binding_register(report.root)


def _default_snapshot(report: TraceabilityReport, explicit: Optional[Path] = None) -> dict[str, Any]:
    if explicit is not None:
        return load_normalized_snapshot(explicit)
    if report.root is None:
        return empty_snapshot()
    return load_normalized_snapshot(report.root / DEFAULT_CODE_FACTS)


def run_query(
    report: TraceabilityReport,
    name: str,
    req_id: Optional[str] = None,
    *,
    code_facts: Optional[Path] = None,
    from_snapshot: Optional[Path] = None,
    to_snapshot: Optional[Path] = None,
    prune: Optional[Path] = None,
    bindings: Optional[list[dict[str, Any]]] = None,
) -> dict[str, Any]:
    if name == "lineage":
        if not req_id:
            return {"query": "lineage", "error": "--id req_id is required for lineage"}
        return query_lineage(report, req_id)
    if name == "coverage":
        return query_coverage(report)
    if name == "orphans":
        return query_orphans(report)
    if name == "stale_paths":
        return query_stale_paths(report)
    if name == "explain_attention":
        return query_explain_attention(report)
    register = bindings if bindings is not None else _default_bindings(report)
    if name == "code_bindings":
        return query_code_bindings(report, _default_snapshot(report, code_facts), register, req_id)
    if name == "suspects":
        if from_snapshot is None or to_snapshot is None:
            payload = query_suspects(report, empty_snapshot(), empty_snapshot(), register, load_prune(prune))
            payload["note"] = (
                "Potential only. Provide --from and --to normalized snapshots. "
                "Not confirmed impact. Not gate authority."
            )
            return payload
        return query_suspects(
            report,
            load_normalized_snapshot(from_snapshot),
            load_normalized_snapshot(to_snapshot),
            register,
            load_prune(prune),
        )
    return {"query": name, "error": f"unknown query {name}"}


def format_query_text(payload: dict[str, Any]) -> str:
    name = payload.get("query", "query")
    lines = [f"{name} (mode={payload.get('mode', '-')})"]
    if payload.get("error"):
        lines.append(f"error: {payload['error']}")
        return "\n".join(lines) + "\n"
    if name == "lineage":
        lines.append(f"req_id\t{payload.get('req_id')}")
        lines.append(f"ancestors\t{','.join(payload.get('ancestors') or []) or '-'}")
        lines.append(f"descendants\t{','.join(payload.get('descendants') or []) or '-'}")
        n_over_n = payload.get("n_over_N") or {}
        lines.append(f"ancestors_n/N\t{n_over_n.get('ancestors', '-')}")
        lines.append(f"descendants_n/N\t{n_over_n.get('descendants', '-')}")
        lines.append(str(payload.get("note") or ""))
        return "\n".join(lines) + "\n"
    if name == "coverage":
        for key in (
            "requirements_with_existing_tests",
            "requirements_fully_passing",
            "qualification",
            "system_model_realization",
            "implemented_in_listed",
            "stale_implemented_in",
        ):
            block = payload.get(key) or {}
            lines.append(f"{key}\t{block.get('n_over_N', '-')}")
        lines.append(str(payload.get("note") or ""))
        return "\n".join(lines) + "\n"
    if name == "orphans":
        for key in (
            "requirements_missing_tests",
            "tests_missing_requirements",
            "unqualified_requirements",
            "unrealized_solution_requirements",
        ):
            values = payload.get(key) or []
            lines.append(f"{key}\t{','.join(values) or '-'}")
        return "\n".join(lines) + "\n"
    if name == "stale_paths":
        lines.append(f"n/N\t{payload.get('n_over_N', '-')}")
        for item in payload.get("paths") or []:
            lines.append(f"{item.get('req_id')}\t{item.get('path')}")
        if not payload.get("paths"):
            lines.append("-")
        return "\n".join(lines) + "\n"
    if name == "explain_attention":
        lines.append(f"n/N\t{payload.get('n_over_N', '-')}")
        for item in payload.get("attention") or []:
            lines.append(
                f"  [{item.get('rank')}] {item.get('class')} "
                f"{item.get('req_id') or item.get('test_id') or item.get('gate_id')} "
                f"{item.get('detail') or ''}".rstrip()
            )
        return "\n".join(lines) + "\n"
    if name == "code_bindings":
        lines.append(str(payload.get("note") or ""))
        n_over_n = payload.get("n_over_N") or {}
        lines.append(f"rows_n/N\t{n_over_n.get('rows', '-')}")
        lines.append(f"stale_bindings_n/N\t{n_over_n.get('stale_bindings', '-')}")
        lines.append("req_id\tkind\ttarget\tprovenance\tstale\tresult")
        for row in payload.get("rows") or []:
            for hop in row.get("hops") or []:
                prov = (hop.get("provenance") or {}).get("class", "-")
                lines.append(
                    f"{row.get('req_id')}\t{hop.get('kind')}\t{hop.get('target')}\t"
                    f"{prov}\t{hop.get('stale')}\t{hop.get('result') or '-'}"
                )
        return "\n".join(lines) + "\n"
    if name == "suspects":
        lines.append(str(payload.get("note") or ""))
        lines.append("confirmed\t-")
        lines.append("req_id\timpact_class\treasons\tsymbols")
        for item in payload.get("remaining") or payload.get("potential") or []:
            lines.append(
                f"{item.get('req_id')}\t{item.get('impact_class')}\t"
                f"{','.join(item.get('reasons') or [])}\t{','.join(item.get('symbols') or [])}"
            )
        if payload.get("pruned"):
            lines.append("pruned:")
            for item in payload["pruned"]:
                lines.append(f"{item.get('req_id')}\t{item.get('by')}\t{item.get('rationale')}")
        return "\n".join(lines) + "\n"
    return json.dumps(payload, indent=2, sort_keys=True) + "\n"


def g5_preflight(root: Path, waiver_gate_id: Optional[str] = None, today: Optional[dt.date] = None) -> list[str]:
    """Return error messages if builder dispatch is not allowed."""
    today = today or dt.date.today()
    report = build_traceability_report(root)
    gate = report.gates.get("G5")
    if waiver_gate_id:
        waiver = report.gates.get(waiver_gate_id)
        if waiver is None:
            return [f"--waiver-gate-id {waiver_gate_id} does not match a Project Gate"]
        if waiver.data.get("disposition") != "waived":
            return [f"gate {waiver_gate_id} is not waived"]
        if not _is_human_actor(waiver.data.get("disposition_by")):
            return [f"gate {waiver_gate_id} waiver is not human-authored"]
        expires = _parse_date(waiver.data.get("waiver_expires"))
        if expires is None or expires < today:
            return [f"gate {waiver_gate_id} waiver is missing or expired"]
        return []
    if gate is None:
        return ["G5 Project Gate is missing; builder dispatch is blocked"]
    disposition = gate.data.get("disposition")
    if disposition in {"passed", "conditional"}:
        if not _is_human_actor(gate.data.get("disposition_by")):
            return ["G5 pass/conditional disposition must be set by a human"]
        return []
    if disposition == "waived":
        if not _is_human_actor(gate.data.get("disposition_by")):
            return ["G5 waiver must be set by a human"]
        expires = _parse_date(gate.data.get("waiver_expires"))
        if expires is None or expires < today:
            return ["G5 waiver is missing or expired"]
        return []
    return [f"G5 disposition is {disposition!r}; builder dispatch requires passed, conditional, or unexpired waiver"]


def report_to_dict(report: TraceabilityReport) -> dict[str, Any]:
    return {
        "mode": report.mode,
        "summary": {
            "requirements": len(report.requirements),
            "tests": len(report.tests),
            "gates": len(report.gates),
            "qualification_strategies": len(report.strategies),
            "system_models": len(report.models),
            "constraints": len(report.constraints),
            "change_requests": len(report.changes),
            "errors": len(report.errors),
            "warnings": len(report.warnings),
            "attention": len(report.attention),
            "edges": len(report.edges),
        },
        "rows": report.rows,
        "edges": list(report.edges),
        "attention": report.attention,
        "queries": {
            "coverage": query_coverage(report),
            "orphans": query_orphans(report),
            "stale_paths": query_stale_paths(report),
            "explain_attention": query_explain_attention(report),
            "code_bindings": query_code_bindings(
                report, _default_snapshot(report), _default_bindings(report)
            ),
            "suspects": query_suspects(
                report, empty_snapshot(), empty_snapshot(), _default_bindings(report)
            ),
        },
        "errors": [issue.as_dict() for issue in report.errors],
        "warnings": [issue.as_dict() for issue in report.warnings],
    }


def format_matrix_text(report: TraceabilityReport) -> str:
    lines = [
        f"V-model traceability ({report.mode}): "
        f"{len(report.requirements)} requirements, {len(report.tests)} tests, "
        f"{len(report.gates)} gates, {len(report.strategies)} qualification strategies, "
        f"{len(report.models)} system models, "
        f"{len(report.errors)} error(s)",
        "",
        "req_id\tlayer\tgap\tverified_by\tderived_from\ttitle",
    ]
    for row in report.rows:
        tests = ",".join(f"{item['test_id']}:{item['result']}" for item in row["verified_by"]) or "-"
        parents = ",".join(row["derived_from"]) or "-"
        lines.append(
            f"{row['req_id']}\t{row['layer']}\t{row['gap_class']}\t{tests}\t{parents}\t{row['title']}"
        )
    if report.attention:
        lines.extend(["", "attention:"])
        for item in report.attention:
            lines.append(
                f"  [{item.get('rank')}] {item.get('class')} "
                f"{item.get('req_id') or item.get('test_id') or item.get('gate_id')} "
                f"{item.get('detail') or ''}".rstrip()
            )
    return "\n".join(lines) + "\n"


def cli(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="OKF V-model traceability matrix and attention graph.")
    parser.add_argument("--root", type=Path, help="Project root containing .okf")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("--check", action="store_true", help="Exit 1 when traceability errors exist")
    parser.add_argument(
        "--query",
        choices=(
            "lineage",
            "coverage",
            "orphans",
            "stale_paths",
            "explain_attention",
            "code_bindings",
            "suspects",
        ),
        help="Elementary Slice B query (tables/JSON; no argument or UI views)",
    )
    parser.add_argument("--id", dest="req_id", help="req_id for --query lineage or code_bindings")
    parser.add_argument("--code-facts", type=Path, help="Normalized SCIP snapshot JSON")
    parser.add_argument("--from", dest="from_snapshot", type=Path, help="Baseline snapshot for --query suspects")
    parser.add_argument("--to", dest="to_snapshot", type=Path, help="Changed snapshot for --query suspects")
    parser.add_argument("--prune", type=Path, help="JSON prune list for --query suspects")
    args = parser.parse_args(argv)
    root = find_project_root(args.root) if args.root else find_project_root()
    report = build_traceability_report(root)
    if args.query:
        payload = run_query(
            report,
            args.query,
            args.req_id,
            code_facts=args.code_facts,
            from_snapshot=args.from_snapshot,
            to_snapshot=args.to_snapshot,
            prune=args.prune,
        )
        if args.format == "json":
            print(json.dumps(payload, indent=2, sort_keys=True))
        else:
            print(format_query_text(payload), end="")
        if payload.get("error"):
            return 2
    elif args.format == "json":
        print(json.dumps(report_to_dict(report), indent=2, sort_keys=True))
    else:
        print(format_matrix_text(report), end="")
        for issue in report.errors:
            print(f"FAIL: {issue.path}: {issue.message}", file=sys.stderr)
    if args.check and report.errors:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(cli())
