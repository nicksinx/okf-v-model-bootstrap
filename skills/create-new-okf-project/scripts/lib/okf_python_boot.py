"""Re-exec under a Python that has PyYAML when Homebrew python3 does not."""

from __future__ import annotations

import os
import sys


def ensure_yaml_python() -> None:
    try:
        import yaml  # noqa: F401
        return
    except ImportError:
        pass
    for candidate in ("/usr/bin/python3", "/usr/local/bin/python3"):
        if os.access(candidate, os.X_OK) and candidate != sys.executable:
            os.execv(candidate, [candidate, *sys.argv])
    raise SystemExit(
        "PyYAML is required for OKF tooling. Install it with: python3 -m pip install PyYAML"
    )
