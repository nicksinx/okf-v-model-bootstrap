"""Launch/worker smoke checks for bootstrap templates."""

from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
LAUNCH = ROOT / "scripts" / "launch_project.sh"


def run(cmd: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=str(cwd or ROOT),
        text=True,
        capture_output=True,
        check=False,
    )


def test_launch_and_validate() -> None:
    with tempfile.TemporaryDirectory(prefix="bootstrap-smoke-") as td:
        target = Path(td) / "demo-proj"
        out = run(
            [
                str(LAUNCH),
                "--name",
                "demo-proj",
                "--profile",
                "default",
                "--target-dir",
                str(target),
                "--non-interactive",
            ]
        )
        if out.returncode != 0:
            raise SystemExit(
                "launch failed\nstdout:\n"
                + out.stdout
                + "\nstderr:\n"
                + out.stderr
            )

        validate = run([str(target / "scripts" / "validate_launch.sh")], cwd=target)
        if validate.returncode != 0:
            raise SystemExit(
                "validate failed\nstdout:\n"
                + validate.stdout
                + "\nstderr:\n"
                + validate.stderr
            )

        expected_okf = [
            ".okf/index.md",
            ".okf/project.md",
            ".okf/requirements/index.md",
            ".okf/context-packs/INDEX.md",
            ".okf/handoffs/README.md",
            ".okf/handoffs/TEMPLATE-tester.md",
            ".okf/agents/perplexity.md",
            ".okf/agents/perplexity-overflow.md",
            ".okf/agents/xcode-claude.md",
            ".okf/prompts/perplexity-custom-instructions.md",
            ".okf/prompts/perplexity-post-curation-smoke-test.md",
            ".okf/prompts/xcode-step4-verification-checklist.md",
            ".okf/risks/xcode-live-verification-pending.md",
            ".okf/improvements/continuous-improvement-repository.md",
            "AGENTS.md",
            "CLAUDE.md",
            ".cursor/rules/okf.mdc",
            "docs/okf-integration.md",
            "docs/okf-service-operator-skills.md",
            "docs/perplexity-project-files-and-skills.md",
            "CODEX-SKILL-INSTALL.md",
            "scripts/okf-validate",
            "scripts/okf-index",
            "scripts/okf-freshness",
            "scripts/okf-visualize",
            "scripts/okf-traceability",
            "scripts/okf-snapshot",
            "scripts/okf-scip-index",
            ".okf/gates/G5-delivery-ready.md",
            ".okf/requirements/STK-001-example.md",
            "docs/okf-v-model-refresher.md",
            "scripts/okf-dispatch",
            "scripts/okf-mcp-server",
            "scripts/okf-attest-experiment",
            "scripts/openwiki-sidecar",
            "mcp_server/okf_readonly_server.py",
            ".okf/computations/bootstrap-integrity.md",
            ".okf/decisions/0003-curated-okf-integration-boundary.md",
            ".okf/features/okf-integration-pilots.md",
            ".okf/references/integration-protocol-boundaries.md",
            "docs/okf-readonly-mcp.md",
            "docs/okf-attested-computation-experiment.md",
            "docs/openwiki-okf-sidecar.md",
            "skills/okf-reader/SKILL.md",
            "skills/codex-okf-operator/SKILL.md",
            "scripts/operator-ready-check.sh",
            ".cursor/mcp.json",
        ]
        missing = [rel for rel in expected_okf if not (target / rel).exists()]
        if missing:
            raise SystemExit(f"missing OKF scaffold files: {missing}")


def test_okf_dispatch_status() -> None:
    with tempfile.TemporaryDirectory(prefix="bootstrap-dispatch-") as td:
        target = Path(td) / "demo-proj"
        out = run(
            [
                str(LAUNCH),
                "--name",
                "demo-proj",
                "--profile",
                "default",
                "--target-dir",
                str(target),
                "--non-interactive",
            ]
        )
        if out.returncode != 0:
            raise SystemExit(out.stderr)

        status = run([str(target / "scripts" / "okf-dispatch"), "status"], cwd=target)
        if status.returncode != 0:
            raise SystemExit(
                "okf-dispatch status failed\nstdout:\n"
                + status.stdout
                + "\nstderr:\n"
                + status.stderr
            )


def test_forge_lifecycle_alias_launch_and_validate() -> None:
    with tempfile.TemporaryDirectory(prefix="bootstrap-forge-") as td:
        target = Path(td) / "forge-demo"
        out = run(
            [
                str(LAUNCH),
                "--name",
                "forge-demo",
                "--profile",
                "forge-lifecycle",
                "--target-dir",
                str(target),
                "--non-interactive",
            ]
        )
        if out.returncode != 0:
            raise SystemExit(
                "forge-lifecycle launch failed\nstdout:\n"
                + out.stdout
                + "\nstderr:\n"
                + out.stderr
            )

        validate = run([str(target / "scripts" / "validate_launch.sh")], cwd=target)
        if validate.returncode != 0:
            raise SystemExit(
                "forge-lifecycle validate failed\nstdout:\n"
                + validate.stdout
                + "\nstderr:\n"
                + validate.stderr
            )

        expected_forge = [
            "docs/forge-lifecycle-integration.md",
            "scripts/forgerelay-mcp.sh",
            "scripts/forge-clone-siblings.sh",
            ".okf/decisions/0002-okf-forge-integration.md",
            ".cursor/mcp-forge-lifecycle.json.example",
            ".cursor/mcp.json",
        ]
        missing = [rel for rel in expected_forge if not (target / rel).exists()]
        if missing:
            raise SystemExit(f"missing forge-lifecycle scaffold files: {missing}")


def main() -> int:
    test_launch_and_validate()
    test_forge_lifecycle_alias_launch_and_validate()
    test_okf_dispatch_status()
    print("launch smoke tests passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
