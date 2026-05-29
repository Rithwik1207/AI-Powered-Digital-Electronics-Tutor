# AI-Powered Digital Electronics Tutoring System

An educational AI tutoring platform that combines Retrieval-Augmented Generation (RAG), Hybrid Retrieval, Cross-Encoder Reranking, Adaptive Tutoring, Conversational Memory, and Educational Diagnostics to support learning in Digital Electronics and VLSI Design.

---
## Live Demo

🚀 Try the application here:

**https://ai-powered-digital-electronics-tutor.streamlit.app/**

---

# Overview

This project was developed to improve the quality of AI-assisted learning for Digital Electronics and VLSI education.

Traditional chatbot-based educational systems often produce generic responses, lack grounding in course material, and struggle to provide structured learning experiences.

To address these limitations, this project combines:

- Hybrid Retrieval (FAISS + BM25)
- Cross-Encoder Reranking
- Confidence Gating
- Structured Context Orchestration
- Adaptive Tutoring Modes
- Conversational Memory
- Lesson-Aware Quiz Generation
- Educational Progress Tracking
- Retrieval Diagnostics

The goal is to provide reliable, context-grounded tutoring rather than generic LLM responses.

---

# Motivation

Large Language Models can explain engineering concepts effectively, but often suffer from hallucinations, shallow explanations, and inconsistent educational quality.

This project was developed to investigate how retrieval engineering, context orchestration, and adaptive tutoring techniques can improve educational reliability in Digital Electronics and VLSI learning environments.

The system evolved from a simple RAG chatbot into a modular educational AI platform featuring retrieval diagnostics, hybrid retrieval, lesson-aware assessments, conversational memory, and structured course delivery.

---

# System Flow


                         User Query
                              │
                              ▼
                     Intent Detection
                              │
                              ▼
                   Query Reconstruction
                              │
                              ▼
                    Hybrid Retrieval
                   (FAISS + BM25)
                              │
                              ▼
                 Cross-Encoder Reranking
                              │
                              ▼
                    Confidence Gating
                              │
                              ▼
                Context Orchestration
                              │
                              ▼
                      Prompt Builder
                              │
                              ▼
                     GPT-OSS-120B
                              │
                              ▼
                      Tutor Response
                              │
            ┌─────────────────┼─────────────────┐
            ▼                                   ▼
      Conversational                     Course Mode
          Memory                               │
                                                ▼
                                      Learning Objectives
                                                │
                                                ▼
                                         Lesson Content
                                                │
                                                ▼
                                           Quiz Generation
                                                │
                                                ▼
                                          Answer Evaluation
                                                │
                                                ▼
                                           Topic Summary


---

  # Retrieval Pipeline

                                    User Query
                                          ↓
                                    Intent Routing
                                          ↓
                                    Query Reconstruction
                                          ↓
                                    Hybrid Retrieval
                                    (FAISS + BM25)
                                          ↓
                                    Cross-Encoder Reranking
                                          ↓
                                    Confidence Gating
                                          ↓
                                    Structured Context Generation
                                          ↓
                                    LLM Tutoring Response
                                    

---

# Key Features

## Hybrid Retrieval

Combines:

- FAISS Semantic Search
- BM25 Keyword Search

to improve retrieval robustness across conceptual and keyword-heavy engineering questions.

---

## Cross-Encoder Reranking

Retrieved chunks are reranked using a cross-encoder model before being sent to the LLM, improving contextual relevance and response quality.

---

## Confidence Gating

Detects weak retrieval situations and reduces hallucination risk by preventing generation from low-confidence contexts.

---

## Structured Context Orchestration

Retrieved chunks are reorganized into educationally meaningful sections before generation.

This improves:

- Context coherence
- Educational flow
- Explanation quality

---

## Adaptive Tutoring

Automatically adjusts tutoring behavior based on user intent and query complexity.

Supported modes:

- Beginner Mode
- Technical Mode
- Clarification Mode

---

## Conversational Memory

Maintains lightweight session-based memory including:

- User name
- Recent topics
- Recent conversational history

This enables more natural tutoring interactions without requiring long-term vector memory systems.

---

## Course Mode

Structured Digital Electronics learning path including:

- Learning Objectives
- Lesson Generation
- Lesson-Aware Quiz Generation
- Personalized Feedback
- Topic Summaries
- Progress Tracking

---

## Retrieval Diagnostics

Generates retrieval traces containing:

- Query reconstruction output
- Retrieval scores
- Reranker scores
- Confidence estimates
- Final selected context

These traces support debugging, evaluation, and retrieval analysis.

---

# Educational Workflow

```text
Learning Objectives
        ↓
Lesson Generation
        ↓
Tutor Explanation
        ↓
Quiz Generation
        ↓
Answer Evaluation
        ↓
Topic Summary
        ↓
Next Topic
```

---

# Project Outcomes

Implemented:

- Hybrid Retrieval (FAISS + BM25)
- Cross-Encoder Reranking
- Confidence Gating
- Retrieval Trace Logging
- Adaptive Tutoring Modes
- Lesson-Aware Quiz Generation
- Topic Summaries
- Conversational Memory
- Educational Course Mode

Key observations:

- Hybrid retrieval significantly improved retrieval quality.
- Reranking improved chunk relevance and response grounding.
- Prompt engineering produced diminishing returns after a certain point.
- Context organization had a noticeable impact on educational quality.
- Educational UX improvements eventually provided more value than further retrieval optimization.

---

# Evaluation Framework

The system was evaluated using benchmark queries covering:

- Conceptual Questions
- Technical Questions
- Retrieval-Dependent Questions
- Follow-Up Questions
- Educational Tutoring Scenarios
- Visual Tutoring Queries

Evaluation artifacts are stored in:

```
evaluation/
├── benchmark_queries.json
├── benchmark_results.json
```

Evaluation Metrics:

- Retrieval Relevance
- Hallucination Resistance
- Tutoring Clarity
- Engineering Accuracy
- Conversational Coherence

---

# Engineering Decisions

## Why FAISS Instead of ChromaDB?

FAISS was selected because:

- Lightweight deployment
- Fast local retrieval
- No database server dependency
- Suitable for the project's educational corpus size

---

## Why Hybrid Retrieval?

Semantic retrieval alone often struggles with keyword-heavy engineering queries.

Combining BM25 and FAISS improves retrieval coverage and robustness.

---

## Why Confidence Gating?

Retrieval systems occasionally return weak or irrelevant context.

Confidence gating helps identify such situations and reduces hallucination risk.

---

## Why Lightweight Session Memory?

The objective was to preserve conversational continuity without introducing unnecessary complexity.

Instead of implementing vector-based long-term memory, the system maintains:

- User name
- Recent topics
- Recent conversation history

This provides sufficient tutoring continuity while remaining simple, interpretable, and computationally efficient.

---

## Why Not Graph RAG or Multi-Agent Systems?

During development, the project intentionally avoided:

- Graph RAG
- Multi-Agent Architectures
- Long-Term Vector Memory
- Complex Agentic Workflows

The goal was to maximize educational value while keeping the architecture understandable, maintainable, and deployable.

---

# Limitations

Current limitations include:

- Knowledge restricted to uploaded educational corpus
- No domain-specific fine-tuning
- No worked-solution dataset
- Limited visual tutoring support
- Educational quality remains bounded by the underlying LLM

---

# Lessons Learned

Throughout development several engineering insights emerged:

- Retrieval quality and reasoning quality are separate challenges.
- Hybrid retrieval consistently outperformed semantic retrieval alone.
- Prompt engineering eventually reaches diminishing returns.
- Context organization significantly impacts response quality.
- Model limitations become apparent once retrieval quality is sufficiently high.
- Educational UX can provide greater value than additional retrieval complexity.

---
## Data Sources

The tutoring corpus was created from standard Digital Electronics and VLSI educational references.

Due to copyright restrictions, source PDFs are not included in this repository.

Users can provide their own educational material and rebuild the retrieval database using:

```bash
python build_database.py

# Tech Stack

### Frontend

- Streamlit

### LLM

Inference Provider:
- Groq API

Models Evaluated:
- Llama 3.3 70B
- GPT-OSS-120B

Final Generation Model:
- GPT-OSS-120B

### Retrieval

- FAISS
- BM25

### Embeddings

- Sentence Transformers
- all-MiniLM-L6-v2

### Reranking

- Cross Encoder
- ms-marco-MiniLM-L-6-v2

### Language

- Python

---

# Project Structure

```text
app/
├── config/
├── core/
├── retrieval/
├── tutoring/
├── quizzes/
├── ui/

evaluation/
├── benchmark_queries.json
├── benchmark_results.json

assets/

main.py
requirements.txt
README.md
```

---

# Installation

Clone the repository:

```bash
git clone <repository-url>
cd <repository-name>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create:

```bash
.env
```

Add:

```env
GROQ_API_KEY=your_api_key_here
```

Run the application:

```bash
streamlit run main.py
```

---

# Future Work

Potential future improvements include:

- Expanded visual tutoring support
- Automated evaluation dashboard
- Additional Digital Design coursework
- Enhanced engineering problem-solving datasets
- Multi-course educational support

---

# Author

**Gundu Sai Rithwik**

Final Year Electronics and Communication Engineering Student

VIT Vellore

---

# Acknowledgements

This project was developed as a practical exploration of:

- Retrieval-Augmented Generation (RAG)
- Retrieval Engineering
- Educational AI Systems
- LLM-Based Tutoring
- Human-AI Learning Workflows

with a focus on Digital Electronics and VLSI education.