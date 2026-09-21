"""Read-only SCIP snapshot and requirement-code-test composition (QSP-B4/B5)."""

from __future__ import annotations

import json
from pathlib import Path, PurePosixPath
from typing import Any, Iterator, Optional
from urllib.parse import unquote, urlparse

from okf_validation import load_frontmatter

_SCIP_ROLE_DEFINITION = 0x1
_SCIP_ROLE_IMPORT = 0x2
_SCIP_ROLE_READ = 0x8
_SNAPSHOT_NOTE = "Generated cache. Not graph of record. Not gate authority."

DEFAULT_CODE_FACTS = Path(".okf-runtime/scip/index.normalized.json")
DEFAULT_BINDINGS = Path(".okf/references/requirement-code-bindings.md")
CODE_BINDINGS_NOTE = (
    "Passing test is not requirement or gate pass. Not gate authority. "
    "Extracted bindings are not accepted implementation."
)
SUSPECTS_NOTE = (
    "Potential only. Not confirmed impact. Not CR affects. Not gate authority."
)


def empty_snapshot() -> dict[str, Any]:
    return {
        "schema_version": "1",
        "authority": "generated-code-fact-snapshot",
        "provenance": {"class": "extracted"},
        "revision": "",
        "symbols": [],
        "documents": [],
        "relationships": [],
        "note": "No normalized snapshot. Not gate authority.",
    }


def load_normalized_snapshot(path: Optional[Path]) -> dict[str, Any]:
    if path is None or not path.is_file():
        return empty_snapshot()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return empty_snapshot()
    if not isinstance(data, dict):
        return empty_snapshot()
    symbols = data.get("symbols") if isinstance(data.get("symbols"), list) else []
    relationships = data.get("relationships") if isinstance(data.get("relationships"), list) else []
    documents = data.get("documents") if isinstance(data.get("documents"), list) else []
    return {
        "schema_version": str(data.get("schema_version") or "1"),
        "authority": str(data.get("authority") or "generated-code-fact-snapshot"),
        "provenance": data.get("provenance") if isinstance(data.get("provenance"), dict) else {"class": "extracted"},
        "revision": str(data.get("revision") or ""),
        "symbols": [item for item in symbols if isinstance(item, dict) and item.get("id")],
        "documents": [str(item) for item in documents],
        "relationships": [item for item in relationships if isinstance(item, dict)],
        "note": str(data.get("note") or "Generated cache. Not graph of record. Not gate authority."),
    }


def _read_varint(buf: bytes, index: int) -> tuple[int, int]:
    shift = 0
    value = 0
    while index < len(buf):
        byte = buf[index]
        index += 1
        value |= (byte & 0x7F) << shift
        if not byte & 0x80:
            return value, index
        shift += 7
        if shift > 70:
            raise ValueError("varint overflow")
    raise ValueError("truncated varint")


def _iter_fields(buf: bytes) -> Iterator[tuple[int, int, int | bytes]]:
    index = 0
    length = len(buf)
    while index < length:
        key, index = _read_varint(buf, index)
        field = key >> 3
        wire = key & 7
        if wire == 0:
            value, index = _read_varint(buf, index)
            yield field, wire, value
            continue
        if wire == 1:
            if index + 8 > length:
                raise ValueError("truncated fixed64")
            yield field, wire, buf[index : index + 8]
            index += 8
            continue
        if wire == 2:
            size, index = _read_varint(buf, index)
            end = index + size
            if end > length:
                raise ValueError("truncated length-delimited")
            yield field, wire, buf[index:end]
            index = end
            continue
        if wire == 5:
            if index + 4 > length:
                raise ValueError("truncated fixed32")
            yield field, wire, buf[index : index + 4]
            index += 4
            continue
        raise ValueError(f"unsupported wire type {wire}")


def _utf8(payload: bytes) -> str:
    return payload.decode("utf-8", errors="replace")


def _packed_varints(payload: bytes) -> list[int]:
    values: list[int] = []
    index = 0
    while index < len(payload):
        value, index = _read_varint(payload, index)
        values.append(value)
    return values


def _decode_string(payload: bytes) -> Optional[str]:
    try:
        text = payload.decode("utf-8")
    except UnicodeDecodeError:
        return None
    if "\x00" in text:
        return None
    return text


def _is_path_string(text: str) -> bool:
    lowered = text.lower()
    return "/" in text or lowered.endswith((".py", ".pyi", ".ts", ".js", ".go", ".rs"))


def _symbol_leaf(symbol: str) -> str:
    return symbol.rsplit("/", 1)[-1]


def _is_bindable_symbol(symbol: str) -> bool:
    if not symbol or symbol.startswith("local "):
        return False
    leaf = _symbol_leaf(symbol)
    if ".(" in leaf:
        return False
    if leaf.endswith("().") or leaf.endswith("#"):
        return True
    return leaf.endswith(":") and "`" in symbol


def _is_container_symbol(symbol: str) -> bool:
    if not _is_bindable_symbol(symbol):
        return False
    leaf = _symbol_leaf(symbol)
    return leaf.endswith("().") or leaf.endswith("#")


def _symbol_kind(symbol: str) -> str:
    leaf = _symbol_leaf(symbol)
    if leaf.endswith("()."):
        return "function"
    if leaf.endswith("#"):
        return "class"
    if leaf.endswith(":"):
        return "module"
    return "symbol"


def _rel_kind(role: int, to_symbol: str) -> str:
    if role & _SCIP_ROLE_IMPORT:
        return "import"
    if _symbol_leaf(to_symbol).endswith("()."):
        return "call"
    return "reference"


def _document_path(relative: str, project_root: str) -> str:
    rel = relative.replace("\\", "/").lstrip("/")
    if not project_root:
        return rel
    parsed = urlparse(project_root)
    root_path = unquote(parsed.path if parsed.scheme == "file" else project_root)
    parent = PurePosixPath(root_path.rstrip("/")).name
    if parent and not rel.startswith(f"{parent}/"):
        return f"{parent}/{rel}"
    return rel


def _parse_occurrence(payload: bytes) -> Optional[dict[str, Any]]:
    line = 0
    symbol = ""
    role = 0
    for field, wire, value in _iter_fields(payload):
        if field == 1 and wire == 2 and isinstance(value, bytes):
            nums = _packed_varints(value)
            if nums:
                line = int(nums[0])
        elif field == 2 and wire == 2 and isinstance(value, bytes):
            symbol = _utf8(value)
        elif field == 3 and wire == 0 and isinstance(value, int):
            role = value
    if not symbol:
        return None
    return {"line": line, "symbol": symbol, "role": role}


def _parse_relationship_message(payload: bytes) -> Optional[str]:
    target = ""
    flags = False
    for field, wire, value in _iter_fields(payload):
        if field == 1 and wire == 2 and isinstance(value, bytes):
            target = _utf8(value)
        elif field in {2, 3, 4, 5} and wire == 0:
            flags = True
    if target and (flags or _is_bindable_symbol(target)):
        return target
    return None


def _parse_symbol_information(payload: bytes) -> tuple[str, list[str]]:
    symbol = ""
    related: list[str] = []
    strings_by_field: dict[int, list[str]] = {}
    messages_by_field: dict[int, list[bytes]] = {}
    for field, wire, value in _iter_fields(payload):
        if wire != 2 or not isinstance(value, bytes):
            continue
        text = _decode_string(value)
        if text is not None and (text.isprintable() or "\n" in text):
            strings_by_field.setdefault(field, []).append(text)
        else:
            messages_by_field.setdefault(field, []).append(value)
    if 1 in strings_by_field:
        symbol = strings_by_field[1][0]
    for blob in messages_by_field.get(3, []):
        try:
            target = _parse_relationship_message(blob)
        except ValueError:
            continue
        if target:
            related.append(target)
    return symbol, related


def _parse_document(payload: bytes) -> tuple[str, list[dict[str, Any]], list[tuple[str, list[str]]]]:
    path = ""
    language = ""
    grouped: dict[int, list[bytes]] = {}
    for field, wire, value in _iter_fields(payload):
        if wire != 2 or not isinstance(value, bytes):
            continue
        text = _decode_string(value)
        if field == 1 and text is not None and not grouped.get(1):
            if _is_path_string(text):
                path = text
            else:
                language = text
            continue
        if field == 2 and text is not None and _is_path_string(text) and not path:
            path = text
            continue
        grouped.setdefault(field, []).append(value)
    if language and path:
        occ_field, sym_field = 3, 4
    else:
        occ_field, sym_field = 2, 3
    if language and not path:
        path = language
    occurrences: list[dict[str, Any]] = []
    for blob in grouped.get(occ_field, []):
        if _decode_string(blob) is not None and len(blob) < 8:
            continue
        try:
            occ = _parse_occurrence(blob)
        except ValueError:
            continue
        if occ:
            occurrences.append(occ)
    symbols: list[tuple[str, list[str]]] = []
    for blob in grouped.get(sym_field, []):
        try:
            info = _parse_symbol_information(blob)
        except ValueError:
            continue
        if info[0]:
            symbols.append(info)
    return path, occurrences, symbols


def _edges_from_occurrences(occurrences: list[dict[str, Any]]) -> list[dict[str, str]]:
    containers = [
        item
        for item in occurrences
        if item["role"] & _SCIP_ROLE_DEFINITION and _is_container_symbol(str(item["symbol"]))
    ]
    containers.sort(key=lambda item: int(item["line"]))
    edges: dict[tuple[str, str, str], dict[str, str]] = {}
    for occ in occurrences:
        role = int(occ["role"])
        if not (role & (_SCIP_ROLE_READ | _SCIP_ROLE_IMPORT)):
            continue
        to_symbol = str(occ["symbol"])
        if not _is_bindable_symbol(to_symbol):
            continue
        line = int(occ["line"])
        current = ""
        for item in containers:
            if int(item["line"]) <= line:
                current = str(item["symbol"])
            else:
                break
        if not current or current == to_symbol:
            continue
        kind = _rel_kind(role, to_symbol)
        key = (current, to_symbol, kind)
        edges[key] = {"from": current, "to": to_symbol, "kind": kind}
    return list(edges.values())


def parse_scip_protobuf(raw: bytes, revision: str = "") -> Optional[dict[str, Any]]:
    """Decode a SCIP Index protobuf into a generated snapshot. Not graph of record."""
    try:
        fields = list(_iter_fields(raw))
    except ValueError:
        return None
    project_root = ""
    parsed_revision = revision
    documents: list[bytes] = []
    for field, wire, value in fields:
        if field == 1 and wire == 2 and isinstance(value, bytes):
            for meta_field, meta_wire, meta_value in _iter_fields(value):
                if meta_field == 3 and meta_wire == 2 and isinstance(meta_value, bytes):
                    project_root = _utf8(meta_value)
        elif field == 2 and wire == 2 and isinstance(value, bytes):
            documents.append(value)
    if not documents:
        return None
    symbols: dict[str, str] = {}
    relationships: dict[tuple[str, str, str], dict[str, str]] = {}
    document_paths: list[str] = []
    for blob in documents:
        try:
            relative, occurrences, infos = _parse_document(blob)
        except ValueError:
            continue
        if relative:
            document_paths.append(_document_path(relative, project_root))
        for occ in occurrences:
            symbol = str(occ["symbol"])
            if occ["role"] & _SCIP_ROLE_DEFINITION and _is_bindable_symbol(symbol):
                symbols[symbol] = _symbol_kind(symbol)
                if not parsed_revision:
                    parts = symbol.split()
                    if len(parts) >= 4:
                        parsed_revision = parts[3]
        for source, related in infos:
            if source and _is_bindable_symbol(source):
                symbols[source] = _symbol_kind(source)
            for target in related:
                if not source or not _is_bindable_symbol(target):
                    continue
                kind = _rel_kind(0, target)
                relationships[(source, target, kind)] = {"from": source, "to": target, "kind": kind}
        for edge in _edges_from_occurrences(occurrences):
            relationships[(edge["from"], edge["to"], edge["kind"])] = edge
            symbols.setdefault(edge["from"], _symbol_kind(edge["from"]))
            symbols.setdefault(edge["to"], _symbol_kind(edge["to"]))
    if not symbols and not relationships:
        return None
    return {
        "schema_version": "1",
        "authority": "generated-code-fact-snapshot",
        "provenance": {"class": "extracted"},
        "revision": parsed_revision,
        "symbols": [{"id": key, "kind": symbols[key]} for key in sorted(symbols)],
        "documents": sorted(set(document_paths)),
        "relationships": sorted(relationships.values(), key=lambda item: (item["from"], item["to"], item["kind"])),
        "note": f"{_SNAPSHOT_NOTE} SCIP protobuf extract.",
    }


def try_normalize_scip_index(index_path: Path, revision: str = "") -> Optional[dict[str, Any]]:
    """Return a snapshot from JSON or SCIP protobuf. None if neither can be read."""
    if not index_path.is_file():
        return None
    raw = index_path.read_bytes()
    stripped = raw.lstrip()
    if stripped.startswith(b"{"):
        try:
            data = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            return None
        if not isinstance(data, dict):
            return None
        if "symbols" in data or data.get("authority") == "generated-code-fact-snapshot":
            return load_normalized_snapshot(index_path)
        return None
    return parse_scip_protobuf(raw, revision=revision)


def load_binding_register(root: Path, register_path: Optional[Path] = None) -> list[dict[str, Any]]:
    path = register_path or (root / DEFAULT_BINDINGS)
    if not path.is_file():
        return []
    data, _body = load_frontmatter(path)
    if not isinstance(data, dict):
        return []
    rows = data.get("bindings")
    if not isinstance(rows, list):
        return []
    result: list[dict[str, Any]] = []
    for item in rows:
        if not isinstance(item, dict):
            continue
        req_id = str(item.get("req_id") or "").strip()
        symbol_id = str(item.get("symbol_id") or "").strip()
        if not req_id or not symbol_id:
            continue
        result.append(
            {
                "req_id": req_id,
                "symbol_id": symbol_id,
                "revision": str(item.get("revision") or ""),
                "dirty": bool(item.get("dirty")),
                "provenance": str(item.get("provenance") or "extracted"),
                "review_state": str(item.get("review_state") or "unreviewed"),
                "notes": str(item.get("notes") or ""),
            }
        )
    return result


def _symbol_ids(snapshot: dict[str, Any]) -> set[str]:
    return {str(item.get("id")) for item in snapshot.get("symbols") or [] if item.get("id")}


def _rel_key(item: dict[str, Any]) -> tuple[str, str, str]:
    return (str(item.get("from") or ""), str(item.get("to") or ""), str(item.get("kind") or ""))


def _binding_provenance_class(row: dict[str, Any]) -> str:
    if row.get("review_state") == "reviewed":
        return "explicit"
    return "extracted"


def _is_stale(row: dict[str, Any], snapshot: dict[str, Any]) -> bool:
    ids = _symbol_ids(snapshot)
    if not ids and not snapshot.get("revision"):
        return False
    if row["symbol_id"] not in ids:
        return True
    snap_rev = str(snapshot.get("revision") or "")
    bind_rev = str(row.get("revision") or "")
    if snap_rev and bind_rev and snap_rev != bind_rev and not bind_rev.startswith(snap_rev):
        if snap_rev not in bind_rev and bind_rev not in snap_rev:
            return True
    return False


def query_code_bindings(
    report: Any,
    snapshot: dict[str, Any],
    bindings: list[dict[str, Any]],
    req_id: Optional[str] = None,
) -> dict[str, Any]:
    by_req: dict[str, list[dict[str, Any]]] = {}
    for row in bindings:
        by_req.setdefault(row["req_id"], []).append(row)
    rows: list[dict[str, Any]] = []
    reverse: list[dict[str, Any]] = []
    req_ids = [req_id] if req_id else sorted(report.requirements)
    for current in req_ids:
        record = report.requirements.get(current)
        if record is None:
            continue
        hops: list[dict[str, Any]] = []
        for path in record.data.get("implemented_in") or []:
            hops.append(
                {
                    "kind": "implemented_in",
                    "target": str(path),
                    "provenance": {"class": "explicit"},
                    "stale": False,
                }
            )
        for binding in by_req.get(current, []):
            stale = _is_stale(binding, snapshot)
            hop = {
                "kind": "binding",
                "target": binding["symbol_id"],
                "review_state": binding["review_state"],
                "provenance": {"class": _binding_provenance_class(binding)},
                "stale": stale,
                "revision": binding["revision"],
            }
            hops.append(hop)
            reverse.append(
                {
                    "symbol_id": binding["symbol_id"],
                    "req_id": current,
                    "review_state": binding["review_state"],
                    "provenance": hop["provenance"],
                    "stale": stale,
                }
            )
        matrix = next((item for item in report.rows if item["req_id"] == current), None)
        if matrix:
            for item in matrix.get("verified_by") or []:
                hops.append(
                    {
                        "kind": "verified_by",
                        "target": item.get("test_id"),
                        "result": item.get("result"),
                        "provenance": {"class": "explicit"},
                        "stale": False,
                    }
                )
        else:
            for test in record.data.get("verified_by") or []:
                hops.append(
                    {
                        "kind": "verified_by",
                        "target": str(test),
                        "result": "unrun",
                        "provenance": {"class": "explicit"},
                        "stale": False,
                    }
                )
        if hops:
            rows.append({"req_id": current, "hops": hops})
    reverse.sort(key=lambda item: (item["symbol_id"], item["req_id"]))
    rows.sort(key=lambda item: item["req_id"])
    return {
        "query": "code_bindings",
        "mode": report.mode,
        "note": CODE_BINDINGS_NOTE,
        "n_over_N": {
            "rows": f"{len(rows)}/{len(report.requirements)}",
            "stale_bindings": f"{sum(1 for item in reverse if item['stale'])}/{len(reverse) or 0}",
        },
        "rows": rows,
        "reverse": reverse,
        "confirmed": [],
    }


def _reqs_for_symbols(
    symbols: set[str],
    bindings: list[dict[str, Any]],
    report: Any,
    documents: Optional[set[str]] = None,
) -> dict[str, set[str]]:
    mapping: dict[str, set[str]] = {}
    for row in bindings:
        if row["symbol_id"] in symbols:
            mapping.setdefault(row["req_id"], set()).add(row["symbol_id"])
    if documents:
        for req_id, record in report.requirements.items():
            for path in record.data.get("implemented_in") or []:
                if str(path) in documents:
                    mapping.setdefault(req_id, set()).add(f"file:{path}")
    return mapping


def query_suspects(
    report: Any,
    from_snapshot: dict[str, Any],
    to_snapshot: dict[str, Any],
    bindings: list[dict[str, Any]],
    prune: Optional[list[dict[str, Any]]] = None,
) -> dict[str, Any]:
    from_ids = _symbol_ids(from_snapshot)
    to_ids = _symbol_ids(to_snapshot)
    deleted = from_ids - to_ids
    added = to_ids - from_ids
    from_rels = {_rel_key(item) for item in from_snapshot.get("relationships") or []}
    to_rels = {_rel_key(item) for item in to_snapshot.get("relationships") or []}
    rel_removed = from_rels - to_rels
    rel_added = to_rels - from_rels
    changed_symbols: set[str] = set(deleted) | set(added)
    for src, dst, _kind in rel_removed | rel_added:
        if src:
            changed_symbols.add(src)
        if dst:
            changed_symbols.add(dst)
    reasons: dict[str, list[str]] = {}
    req_symbols = _reqs_for_symbols(changed_symbols, bindings, report)
    for req_id, symbols in req_symbols.items():
        why: list[str] = []
        if symbols & deleted:
            why.append("deleted_symbol")
        if symbols & added:
            why.append("added_symbol")
        if any(src in symbols or dst in symbols for src, dst, _kind in rel_removed | rel_added):
            if not (symbols & deleted) and not (symbols & added):
                why.append("relationship_only")
            elif rel_removed or rel_added:
                why.append("call_or_relationship_change")
        if not why and (rel_removed or rel_added):
            why.append("call_or_relationship_change")
        reasons[req_id] = why or ["symbol_diff"]
    potential: list[dict[str, Any]] = []
    for req_id in sorted(reasons):
        tests = []
        matrix = next((item for item in report.rows if item["req_id"] == req_id), None)
        if matrix:
            tests = [f"{item.get('test_id')}:{item.get('result')}" for item in matrix.get("verified_by") or []]
        potential.append(
            {
                "req_id": req_id,
                "impact_class": "potential",
                "provenance": {"class": "inferred"},
                "reasons": reasons[req_id],
                "symbols": sorted(req_symbols.get(req_id) or []),
                "tests": tests,
            }
        )
    prune_rows = [item for item in (prune or []) if isinstance(item, dict) and item.get("req_id")]
    prune_ids = {str(item.get("req_id")) for item in prune_rows if str(item.get("rationale") or "").strip()}
    pruned = [
        {
            "req_id": str(item.get("req_id")),
            "rationale": str(item.get("rationale") or ""),
            "by": str(item.get("by") or ""),
        }
        for item in prune_rows
        if str(item.get("req_id")) in prune_ids
    ]
    remaining = [item for item in potential if item["req_id"] not in prune_ids]
    return {
        "query": "suspects",
        "mode": report.mode,
        "note": SUSPECTS_NOTE,
        "impact_class": "potential",
        "n_over_N": {
            "potential": f"{len(potential)}/{len(report.requirements)}",
            "remaining": f"{len(remaining)}/{len(potential) or 0}",
        },
        "confirmed": [],
        "potential": potential,
        "pruned": pruned,
        "remaining": remaining,
        "diff": {
            "deleted_symbols": sorted(deleted),
            "added_symbols": sorted(added),
            "relationships_removed": sorted(f"{a}->{b}:{k}" for a, b, k in rel_removed),
            "relationships_added": sorted(f"{a}->{b}:{k}" for a, b, k in rel_added),
        },
    }


def load_prune(path: Optional[Path]) -> list[dict[str, Any]]:
    if path is None or not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    if isinstance(data, list):
        return [item for item in data if isinstance(item, dict)]
    if isinstance(data, dict) and isinstance(data.get("prune"), list):
        return [item for item in data["prune"] if isinstance(item, dict)]
    return []
