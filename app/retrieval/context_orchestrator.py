"""
context_orchestrator.py

Purpose:
Transforms retrieved chunks into structured educational context
before passing them to the tutoring LLM.

Goals:
- improve explanation coherence
- improve educational sequencing
- reduce context chaos
- improve grounding quality
- improve tutoring consistency

"""
def build_structured_context(retrieved_chunks):

    """
    Organizes retrieved chunks into structured tutoring context.
    """

    if not retrieved_chunks:

        return "No reliable educational context retrieved."

    structured_context = ""

    # Primary concept chunk
    primary_chunk = retrieved_chunks[0]

    structured_context += (
        "=== CORE CONCEPT ===\n\n"
        f"{primary_chunk['text']}\n\n"
    )

    # Supporting chunks
    if len(retrieved_chunks) > 1:

        structured_context += (
            "=== SUPPORTING TECHNICAL DETAILS ===\n\n"
        )

        for chunk in retrieved_chunks[1:]:

            structured_context += (
                f"{chunk['text']}\n\n"
            )

    return structured_context

# =========================================================
# MODULE SUMMARY
# =========================================================
#
# Input:
# Retrieved chunks from retrieval layer.
#
# Output:
# Educationally structured context for tutoring.
#
# This module improves:
# - grounding quality
# - explanation coherence
# - tutoring consistency
#
# It does NOT:
# - retrieve chunks
# - rerank chunks
# - call the LLM
#
# =========================================================