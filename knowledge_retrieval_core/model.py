# Decision Ecosystem — knowledge-retrieval-core
# Copyright (c) 2026 Mücahit Muzaffer Karafil (MchtMzffr)
# SPDX-License-Identifier: MIT
"""Domain-agnostic feature dict for mdm-engine (INV-RET-1, INV-RET-2)."""

from typing import TypedDict


class FeatureDict(TypedDict, total=False):
    """Output of retrieval: consumable by mdm-engine. All scores in [0.0, 1.0] per INV-RET-1."""

    signal_0: float  # retrieval_confidence: max(trust_final) over top chunks
    signal_1: float  # semantic_relevance: mean(sem_score) over top-k
    source_trust: float
    recency_score: float
    cross_validation: float
    graph_connectivity: float
    retrieval_count: int
    retrieval_failed: bool  # True => fail-closed safe default (INV-RET-2)
