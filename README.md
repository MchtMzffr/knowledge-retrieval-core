# knowledge-retrieval-core

Domain-agnostic retrieval for the Decision Ecosystem: question/context → chunking, embedding, hybrid search, rerank & trust scoring → FeatureDict for mdm-engine. Depends only on decision-schema; fail-closed on retrieval failure.

## Install

```bash
pip install decision-schema>=0.2.2
pip install -e .
```

## Usage

```python
from knowledge_retrieval_core import query, FeatureDict

out: FeatureDict = query("your question", context=None)
# Stub v0.1.0: returns fail-closed default (retrieval_failed=True, all scores 0).
# Future: real retrieval → signal_0, source_trust, recency_score, etc.
```

## Invariants

- **INV-CORE-DEP-1:** Depends only on decision-schema (no cross-core imports).
- **INV-RET-1:** All retrieval scores in [0.0, 1.0].
- **INV-RET-2:** On failure or low trust → safe default with `retrieval_failed=True` (no exception, no empty dict).
