# Decision Ecosystem — knowledge-retrieval-core
# Copyright (c) 2026 Mücahit Muzaffer Karafil (MchtMzffr)
# SPDX-License-Identifier: MIT
"""
INV-CORE-DEP-1: No cross-core imports.

knowledge_retrieval_core/** may only import decision_schema (and stdlib).
"""

import ast
from pathlib import Path

FORBIDDEN = {
    "mdm_engine",
    "dmc_core",
    "ops_health_core",
    "eval_calibration_core",
    "execution_orchestration_core",
    "explainability_audit_core",
}


def test_invariant_no_cross_core_imports() -> None:
    """AST scan: no cross-core imports in knowledge_retrieval_core."""
    root = Path(__file__).resolve().parent.parent
    core_root = root / "knowledge_retrieval_core"
    if not core_root.is_dir():
        return
    violations = []
    for py_path in core_root.rglob("*.py"):
        if "__pycache__" in str(py_path) or py_path.name.startswith("_"):
            continue
        try:
            tree = ast.parse(py_path.read_text(encoding="utf-8"))
        except Exception:
            continue
        rel = py_path.relative_to(root)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name.split(".")[0] in FORBIDDEN:
                        violations.append((str(rel), node.lineno or 0, alias.name))
            elif isinstance(node, ast.ImportFrom) and node.module:
                if node.module.split(".")[0] in FORBIDDEN:
                    violations.append((str(rel), node.lineno or 0, node.module))
    assert not violations, "INV-CORE-DEP-1 violated: " + str(violations)
