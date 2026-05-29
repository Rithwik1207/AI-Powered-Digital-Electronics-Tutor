"""
=========================================================
RETRIEVAL PIPELINE MODULE
=========================================================

Purpose:
--------
Acts as the central retrieval orchestration layer.

Responsibilities:
-----------------
1. Query normalization
2. Follow-up query reconstruction
3. Topic tracking
4. Complexity detection
5. Hybrid retrieval execution
6. Structured context generation

Pipeline:
---------
User Query
    ↓
Normalization
    ↓
Follow-up Handling
    ↓
Topic Detection
    ↓
Complexity Detection
    ↓
Hybrid Retrieval
    ↓
Context Orchestration
    ↓
Return Retrieval Package

Project Role:
-------------
Core Retrieval Layer

This module intentionally does NOT:
- call the LLM
- render Streamlit UI
- generate quizzes
- manage session state

=========================================================
"""

from app.retrieval.hybrid_search import (
    retrieve_context
)

from app.tutoring.intent_router import (
    normalize_query,
    detect_complexity,
    is_followup,
    is_valid_topic
)
from app.core.debug import (
    debug_log
)
from app.retrieval.context_orchestrator import (
    build_structured_context
)

def execute_retrieval_pipeline(

    user_question,

    reconstruct_followup_query,

    current_topic

):

    rewritten_query = normalize_query(
        user_question
    )

    debug_log(
    "Normalized Query",
    rewritten_query
    )

    followup = is_followup(
        user_question
    )

    debug_log(
    "Followup Detection",
    followup
    )

    if followup:

        rewritten_query = (
            reconstruct_followup_query(
                current_topic,
                user_question
            )
        )

    if is_valid_topic(rewritten_query):

        current_topic = rewritten_query

    complexity = detect_complexity(
        rewritten_query
    )

    debug_log(
    "Detected Complexity",
    complexity
    )

    retrieved_chunks = retrieve_context(
        rewritten_query,
        complexity
    )

    debug_log(
    "Retrieved Chunks Count",   
    len(retrieved_chunks)
    )

    # Build structured educational context
    context_text = build_structured_context(
        retrieved_chunks
    )

    return {

        "rewritten_query": rewritten_query,

        "complexity": complexity,

        "context_text": context_text,

        "current_topic": current_topic
    }