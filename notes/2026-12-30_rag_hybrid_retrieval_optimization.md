# RAG Chunking, Hybrid BM25 + Vector Retrieval & Reranking Trade-offs (2026-12-30)

### Architectural Overview
Modern RAG pipelines rely on a three-tier retrieval strategy to balance recall and precision. 

1. **Chunking Strategy**: Fixed-size windows often break semantic context. Prefer **semantic chunking** or **recursive character splitting** with overlap (e.g., 15-20%) to preserve local coherence. 
2. **Hybrid Retrieval**: Combining **BM25 (lexical)** with **Dense Vector (semantic)** search is essential. BM25 excels at specific keyword/acronym matching, while vectors capture intent. Use **Reciprocal Rank Fusion (RRF)** to normalize scores without needing complex hyperparameter tuning for weight balancing.
3. **Reranking**: The final stage. Use a Cross-Encoder to re-score the top-k candidates. This is computationally expensive but critical for filtering out noise introduced by vector similarity drift.

### Pitfalls & Trade-offs
- **Latency**: Each stage adds overhead. Cache reranker results for frequent queries.
- **Embedding Drift**: Fine-tuning embeddings for domain-specific jargon is often more effective than complex chunking logic.
- **Complexity**: Hybrid systems require maintaining two indices. Ensure synchronization between your vector store and inverted index to avoid stale retrieval results.

## Live Market Skill Snapshot (Anonymized)
- **Python**: 247 JDs
- **SQL**: 167 JDs
- **FastAPI**: 160 JDs
- **Docker**: 160 JDs
- **PostgreSQL**: 153 JDs
- **Generative AI**: 92 JDs
- **Machine Learning**: 91 JDs
- **Deep Learning**: 87 JDs
- **Data Science**: 82 JDs
- **Pandas**: 79 JDs
- **Snowflake**: 79 JDs
- **ETL**: 79 JDs
