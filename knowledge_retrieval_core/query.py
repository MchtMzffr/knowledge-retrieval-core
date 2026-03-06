# Decision Ecosystem — knowledge-retrieval-core
# Copyright (c) 2026 Mücahit Muzaffer Karafil (MchtMzffr)
# SPDX-License-Identifier: MIT
"""Query entry point: question/context → FeatureDict. Fail-closed on failure (INV-RET-2)."""

from knowledge_retrieval_core.model import FeatureDict


def query(question: str, context: str | None = None) -> FeatureDict:
    """Retrieve and score; return domain-agnostic feature dict for mdm-engine.

    Fail-closed: on retrieval failure or trust below threshold, returns safe default
    with retrieval_failed=True (INV-RET-2). No exception; no empty dict.

    Args:
        question: Raw question or query.
        context: Optional context string (e.g. session or domain hint).

    Returns:
        FeatureDict with at least retrieval_failed; when False, signal_0..retrieval_count.
    """
    # Stub: no retrieval backend yet; fail-closed default.
    return _safe_default()


def _safe_default() -> FeatureDict:
    """Safe default when retrieval is unavailable or trust below threshold."""
    return {
        "signal_0": 0.0,
        "signal_1": 0.0,
        "source_trust": 0.0,
        "recency_score": 0.0,
        "cross_validation": 0.0,
        "graph_connectivity": 0.0,
        "retrieval_count": 0,
        "retrieval_failed": True,
    }
