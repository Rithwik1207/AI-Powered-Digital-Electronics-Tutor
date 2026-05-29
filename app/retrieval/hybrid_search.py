"""
=========================================================
HYBRID RETRIEVAL ENGINE
=========================================================

Purpose:
--------
Implements the complete retrieval stack used by the
AI tutoring system.

Retrieval Pipeline:
------------------
User Query
    ↓
Embedding Generation
    ↓
FAISS Retrieval
    ↓
BM25 Retrieval
    ↓
Hybrid Merge
    ↓
Cross-Encoder Reranking
    ↓
Confidence Gating
    ↓
Final Context Selection

Components:
-----------
- FAISS semantic retrieval
- BM25 keyword retrieval
- Cross-encoder reranking
- Confidence estimation
- Retrieval diagnostics

Design Philosophy:
------------------
Combines semantic retrieval and lexical retrieval
to improve robustness across conceptual and
keyword-heavy engineering queries.

Project Role:
-------------
Core Retrieval Engine

=========================================================
"""
import faiss
import pickle
from app.config.settings import (
    EMBEDDING_MODEL,
    RERANK_MODEL,
    FAISS_INDEX_PATH,
    TEXT_CHUNKS_PATH,
    BM25_PATH,
    SIMPLE_RETRIEVAL_K,
    ADVANCED_RETRIEVAL_K,
    BM25_TOP_K,
    FINAL_SIMPLE_CHUNKS,
    FINAL_ADVANCED_CHUNKS
)
from sentence_transformers import (
    SentenceTransformer,
    CrossEncoder
)
from app.retrieval.retrieval_logger import (
    save_retrieval_trace
)

# --- Load Backend ---

def load_backend():

    embedding_model = SentenceTransformer(
        EMBEDDING_MODEL
    )

    reranker = CrossEncoder(
        RERANK_MODEL
    )

    index = faiss.read_index(
        FAISS_INDEX_PATH
    )

    with open(TEXT_CHUNKS_PATH, "rb") as f:
        chunks = pickle.load(f)

    with open(BM25_PATH, "rb") as f:
        bm25 = pickle.load(f)

    return embedding_model, reranker, index, chunks, bm25


embedding_model, reranker, index, text_chunks, bm25 = load_backend()


# --- Retrieval Function ---

def retrieve_context(rewritten_query, complexity):

    question_vector = embedding_model.encode(
        [rewritten_query]
    ).astype('float32')

    # --- Initialize Trace Data ---

    trace_data = {

    "rewritten_query": rewritten_query,

    "complexity": complexity,

    "faiss_results": [],

    "bm25_results": [],

    "reranker_results": [],

    "final_chunks": []
    }

    if complexity == "simple":
        retrieval_k = SIMPLE_RETRIEVAL_K
    else:
        retrieval_k = ADVANCED_RETRIEVAL_K

    distances, indices = index.search(
        question_vector,
        k=retrieval_k
    )

    # --- Log FAISS Retrieval Results ---
    #
    # This block stores:
    # 1. Which chunks FAISS retrieved
    # 2. Their ranking order
    # 3. Their semantic distance scores
    #
    # This helps us later analyze:
    # - retrieval quality
    # - semantic matching behavior
    # - bad retrievals
    # - hallucination sources
    #
    # NOTE:
    # Lower L2 distance = better semantic similarity

    for rank, (idx, distance) in enumerate(
    zip(indices[0], distances[0])
    ):

        trace_data["faiss_results"].append({

            "rank": rank + 1,

            "chunk_id": int(idx),

            "distance": float(distance),

            # Store only preview text
            # to keep trace files readable
            "text_preview":
                text_chunks[idx]["text"][:300]
        })

    # --- BM25 Retrieval ---

    tokenized_query = rewritten_query.lower().split()

    bm25_scores = bm25.get_scores(tokenized_query)

    bm25_top_indices = sorted(
        range(len(bm25_scores)),
        key=lambda i: bm25_scores[i],
        reverse=True
    )[:BM25_TOP_K]

        # --- Log BM25 Retrieval Results ---
    #
    # This block stores:
    # 1. Which chunks BM25 retrieved
    # 2. Their keyword relevance scores
    # 3. Their ranking order
    #
    # BM25 is a sparse retriever.
    # It retrieves chunks using keyword overlap
    # rather than semantic understanding.
    #
    # Higher BM25 score = better keyword match

    for rank, idx in enumerate(bm25_top_indices):

        trace_data["bm25_results"].append({

            "rank": rank + 1,

            "chunk_id": int(idx),

            "score": float(bm25_scores[idx]),

            # Store preview text only
            # to keep trace files compact
            "text_preview":
                text_chunks[idx]["text"][:300]
        })

    # --- Hybrid Merge ---

    combined_indices = (
        list(indices[0]) + bm25_top_indices
    )

    unique_indices = list(
        dict.fromkeys(combined_indices)
    )

    initial_chunks = [
        text_chunks[i]
        for i in unique_indices[:15]
    ]

    # --- Reranking ---

    rerank_pairs = [
        (rewritten_query, chunk["text"])
        for chunk in initial_chunks
    ]

    rerank_scores = reranker.predict(
        rerank_pairs
    )

    scored_chunks = list(
        zip(rerank_scores, initial_chunks)
    )

    scored_chunks.sort(
        key=lambda x: x[0],
        reverse=True
    )

    # Top reranker score acts as retrieval confidence
    top_rerank_score = scored_chunks[0][0]

    # Retrieval confidence thresholds
    HIGH_CONFIDENCE_THRESHOLD = 2.5
    LOW_CONFIDENCE_THRESHOLD = 0.5

    if top_rerank_score >= HIGH_CONFIDENCE_THRESHOLD:

        retrieval_confidence = "high"

    elif top_rerank_score >= LOW_CONFIDENCE_THRESHOLD:

        retrieval_confidence = "medium"

    else:

        retrieval_confidence = "low"

    # Store retrieval confidence diagnostics
    trace_data["retrieval_confidence"] = (
        retrieval_confidence
    )

    trace_data["top_rerank_score"] = float(
        top_rerank_score
    )

    # --- Log Reranker Results ---
    #
    # The reranker is the final relevance filter
    # before chunks are sent to the LLM.
    #
    # Unlike FAISS/BM25 retrieval:
    # the cross-encoder directly compares:
    #
    #   query <-> chunk
    #
    # This produces more accurate relevance scoring.
    #
    # Higher reranker score = better relevance

    for score, chunk in scored_chunks:

        trace_data["reranker_results"].append({

            "score": float(score),

            "chunk_id":
                chunk["metadata"]["chunk_id"],

            # Store preview text only
            # to keep traces readable
            "text_preview":
                chunk["text"][:300]
        })

    if complexity == "simple":
        final_chunk_count = FINAL_SIMPLE_CHUNKS
    else:
        final_chunk_count = FINAL_ADVANCED_CHUNKS

    retrieved_chunks = [
        chunk
        for score, chunk in scored_chunks[:final_chunk_count]
    ]

        # --- Log Final Selected Chunks ---
    #
    # These are the FINAL chunks that will
    # actually be sent to the LLM.
    #
    # This stage is extremely important because:
    #
    # Retrieval quality ultimately depends on:
    # "What context finally reaches the model?"
    #
    # These chunks directly influence:
    # - tutoring quality
    # - hallucinations
    # - explanation coherence
    # - conversational stability

    for chunk in retrieved_chunks:

        metadata = chunk["metadata"]

        trace_data["final_chunks"].append({

            "chunk_id":
                metadata.get("chunk_id"),

            "source":
                metadata.get("source", "Unknown"),

            "subject":
                metadata.get("subject", "Unknown"),

            "difficulty":
                metadata.get("difficulty", "Unknown"),

            # Store preview text only
            # to keep traces compact
            "text_preview":
                chunk["text"][:500]
        })

        # --- Save Retrieval Trace ---
        #
        # Persist the complete retrieval diagnostics
        # into a structured JSON trace file.
        #
        # Each query will generate its own trace file.
        #
        # These traces will later help us:
        # - debug retrieval failures
        # - inspect hallucination causes
        # - compare retrievers
        # - benchmark embeddings
        # - analyze reranker behavior

    save_retrieval_trace(trace_data)
    # Reject very weak retrievals
    if retrieval_confidence == "low":

        save_retrieval_trace(trace_data)

        return []
    
    # Save retrieval diagnostics
    save_retrieval_trace(trace_data)

    return retrieved_chunks