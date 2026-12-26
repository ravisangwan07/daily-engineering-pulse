# RAG Chunking, Hybrid BM25 + Vector Retrieval & Reranking Trade-offs (2026-12-26)

## Architecture & Strategy
- **Chunking:** Semantic or sliding-window chunking preserves context boundaries. Avoid static character splitting to prevent token truncation mid-thought.
- **Hybrid Retrieval:** Combine dense vector search (semantic) with sparse BM25 (exact keyword match) via Reciprocal Rank Fusion (RRF) to handle both conceptual queries and specific IDs/terms.
- **Cross-Encoder Reranking:** Pass top-k results through a heavier cross-encoder model to re-score relevance before context window injection.

## Pitfalls & Complexity
- **Latency Bottleneck:** Sequential execution of embedding generation, dual retrieval, RRF, and cross-encoder reranking easily exceeds 500ms.
- **Token Bloat:** Over-retrieval degrades LLM utilization and increases cost.

## Trade-offs
- *Accuracy vs. Cost:* Rerankers dramatically improve Precision@K but add infrastructure overhead and inference latency.
- *Tuning Complexity:* Balancing BM25 and vector weights requires continuous evaluation against domain-specific golden test sets.

## Live Market Skill Snapshot (Anonymized)
- **Python**: 237 JDs
- **SQL**: 163 JDs
- **FastAPI**: 154 JDs
- **Docker**: 154 JDs
- **PostgreSQL**: 147 JDs
- **Generative AI**: 88 JDs
- **Machine Learning**: 87 JDs
- **Deep Learning**: 85 JDs
- **Data Science**: 78 JDs
- **Pandas**: 77 JDs
- **Snowflake**: 77 JDs
- **ETL**: 77 JDs
