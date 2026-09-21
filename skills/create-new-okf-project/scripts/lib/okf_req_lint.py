#!/usr/bin/env python3
"""Advisory controlled-language checks for V-model requirements."""

from __future__ import annotations

import argparse
import json
import re
from typing import Any

from okf_validation import Issue, find_project_root
from okf_traceability import ConceptRecord, load_okf_concepts

AMBIGUOUS = (
    "appropriate",
    "adequate",
    "efficient",
    "easy",
    "fast",
    "flexible",
    "intuitive",
    "normally",
    "reasonable",
    "robust",
    "sufficient",
    "suitable",
    "user-friendly",
    "as necessary",
    "as appropriate",
    "where possible",
    "and so on",
    "etcetera",
)
STK_SOLUTION_BIAS = (
    "database",
    "microservice",
    "rest api",
    "graphql",
    "kubernetes",
    "react",
    "postgres",
    "mongodb",
    "class ",
    "function ",
    "endpoint",
)
SECTION_RE = re.compile(
    r"^# Requirement\s*\n(?P<body>.*?)(?=^# |\Z)",
    re.MULTILINE | re.DOTALL,
)


def _requirement_statement(body: str) -> str:
    match = SECTION_RE.search(body or "")
    return (match.group("body") if match else body or "").strip()


def lint_requirement(record: ConceptRecord) -> list[Issue]:
    if record.data.get("type") != "Requirement":
        return []
    req_id = record.data.get("req_id")
    if not isinstance(req_id, str):
        return []
    statement = _requirement_statement(record.body)
    lowered = statement.lower()
    issues: list[Issue] = []
    if "shall" not in lowered:
        issues.append(
            Issue("warning", record.rel, f"{req_id} # Requirement has no binding shall")
        )
    layer = record.data.get("requirement_layer")
    if layer == "stakeholder":
        if "shall be able to" not in lowered and "shall" in lowered:
            issues.append(
                Issue(
                    "warning",
                    record.rel,
                    f"{req_id} is STK but is not worded as a stakeholder capability "
                    "(prefer 'shall be able to')",
                )
            )
        for token in STK_SOLUTION_BIAS:
            if token in lowered:
                issues.append(
                    Issue(
                        "warning",
                        record.rel,
                        f"{req_id} may introduce solution detail ({token.strip()})",
                    )
                )
                break
    for phrase in AMBIGUOUS:
        if phrase in lowered:
            issues.append(
                Issue("warning", record.rel, f"{req_id} uses ambiguous wording ({phrase})")
            )
            break
    return issues


def lint_bundle(root: Any) -> list[Issue]:
    findings: list[Issue] = []
    for record in load_okf_concepts(root):
        findings.extend(lint_requirement(record))
    return findings


def cli(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Advisory controlled-language lint for OKF requirements."
    )
    parser.add_argument("--root", help="Project root containing .okf")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)
    root = find_project_root(args.root)
    findings = lint_bundle(root)
    if args.format == "json":
        print(json.dumps([item.as_dict() for item in findings], indent=2))
    else:
        if not findings:
            print("okf-req-lint: no language findings")
        for item in findings:
            print(f"{item.severity.upper()}: {item.path}: {item.message}")
    return 0


if __name__ == "__main__":
    raise SystemExit(cli())
