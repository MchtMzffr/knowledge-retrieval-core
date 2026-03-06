# Decision Ecosystem — knowledge-retrieval-core
# Copyright (c) 2026 Mücahit Muzaffer Karafil (MchtMzffr)
# SPDX-License-Identifier: MIT
"""Tests for query(): fail-closed default (INV-RET-2), FeatureDict shape."""

import pytest

from knowledge_retrieval_core import query


def test_query_returns_dict_with_retrieval_failed() -> None:
    """query() always returns a dict; stub returns retrieval_failed=True."""
    out = query("any question")
    assert isinstance(out, dict)
    assert out.get("retrieval_failed") is True


def test_query_fail_closed_default_scores_in_bounds() -> None:
    """INV-RET-1: retrieval scores in [0.0, 1.0]; fail-closed default has zeros."""
    out = query("any", context=None)
    assert out["signal_0"] == 0.0
    assert out["signal_1"] == 0.0
    assert out["source_trust"] == 0.0
    assert out["recency_score"] == 0.0
    assert out["cross_validation"] == 0.0
    assert out["graph_connectivity"] == 0.0
    assert out["retrieval_count"] == 0


def test_query_accepts_empty_context() -> None:
    """query(question, context=None) does not raise."""
    out = query("question", context=None)
    assert "retrieval_failed" in out
