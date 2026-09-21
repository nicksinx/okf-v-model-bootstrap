PYTHON := $(shell if python3 -c 'import yaml' >/dev/null 2>&1; then command -v python3; elif /usr/bin/python3 -c 'import yaml' >/dev/null 2>&1; then echo /usr/bin/python3; else command -v python3; fi)

.PHONY: test-contracts test-launch-smoke test-intake test-okf-conformance test-okf-migration test-scaffold-consolidation test-skill-contracts test-okf-tooling test-openwiki-sidecar test-okf-mcp test-attested-computation test-v-model okf-validate-strict okf-migrate-check okf-index-check okf-freshness-check okf-adapter-check check

test-contracts:
	$(PYTHON) tests/test_contracts.py

test-launch-smoke:
	$(PYTHON) tests/test_launch_smoke.py

test-intake:
	$(PYTHON) tests/test_project_intake.py

test-okf-conformance:
	$(PYTHON) tests/test_okf_conformance.py

test-okf-migration:
	$(PYTHON) tests/test_okf_migration.py

test-scaffold-consolidation:
	$(PYTHON) tests/test_scaffold_consolidation.py

test-skill-contracts:
	$(PYTHON) tests/test_skill_contracts.py

test-okf-tooling:
	$(PYTHON) tests/test_okf_tooling.py

test-openwiki-sidecar:
	$(PYTHON) tests/test_openwiki_sidecar.py

test-okf-mcp:
	$(PYTHON) tests/test_okf_mcp.py

test-attested-computation:
	$(PYTHON) tests/test_attested_computation.py

test-v-model:
	$(PYTHON) -m unittest tests.okf_traceability.test_traceability

okf-validate-strict:
	scripts/okf-validate --strict

okf-migrate-check:
	scripts/okf-migrate --check

okf-index-check:
	scripts/okf-index --check

okf-freshness-check:
	scripts/okf-freshness --check

okf-adapter-check:
	scripts/okf-check-adapters

check: test-contracts test-launch-smoke test-intake test-okf-conformance test-okf-migration test-scaffold-consolidation test-skill-contracts test-okf-tooling test-openwiki-sidecar test-okf-mcp test-attested-computation test-v-model okf-validate-strict okf-migrate-check okf-index-check okf-freshness-check okf-adapter-check
