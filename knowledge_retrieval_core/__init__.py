# Decision Ecosystem — knowledge-retrieval-core
# Copyright (c) 2026 Mücahit Muzaffer Karafil (MchtMzffr)
# SPDX-License-Identifier: MIT
"""Knowledge Retrieval Core: question/context → FeatureDict for mdm-engine. Schema-only; fail-closed."""

from knowledge_retrieval_core.version import __version__
from knowledge_retrieval_core.model import FeatureDict
from knowledge_retrieval_core.query import query

__all__ = [
    "__version__",
    "FeatureDict",
    "query",
]
