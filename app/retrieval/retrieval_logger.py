
"""
=========================================================
RETRIEVAL DIAGNOSTICS LOGGER
=========================================================

Purpose:
--------
Persists retrieval traces for debugging,
evaluation, and retrieval analysis.

Stored Information:
------------------
- rewritten query
- retrieval complexity
- FAISS results
- BM25 results
- reranker scores
- confidence levels
- final selected chunks

Why This Exists:
----------------
Retrieval systems are difficult to debug without
observability.

This module provides visibility into:
- retrieval failures
- hallucination causes
- reranking behavior
- confidence gating decisions

Project Role:
-------------
Retrieval Observability Layer

=========================================================
"""
import json
import os
from datetime import datetime


TRACE_DIR = "retrieval_traces"

os.makedirs(TRACE_DIR, exist_ok=True)


def save_retrieval_trace(trace_data):

    timestamp = datetime.now().strftime(
    "%H-%M-%S--%d-%m-%y"
    )

    filename = f"trace_{timestamp}.json"

    filepath = os.path.join(
        TRACE_DIR,
        filename
    )

    with open(filepath, "w", encoding="utf-8") as f:

        json.dump(
            trace_data,
            f,
            indent=4,
            ensure_ascii=False
        )