# RAG Chunking, Hybrid BM25 + Vector Retrieval & Reranking Trade-offs (2026-12-16)

### Architectural Overview
Modern RAG pipelines rely on a three-tier retrieval strategy to balance recall and precision. 

1. **Chunking Strategy**: Avoid fixed-size windows. Implement semantic chunking or parent-document retrieval to maintain context. Small chunks improve vector precision, while parent-document retrieval ensures the LLM receives sufficient context.

2. **Hybrid Retrieval**: Combine vector search (semantic similarity) with BM25 (keyword matching). This mitigates the 'lost in the middle' phenomenon and ensures high-precision retrieval for technical jargon or specific IDs that embeddings often miss. Use Reciprocal Rank Fusion (RRF) to normalize disparate scoring distributions.

3. **Reranking**: The final bottleneck. Use a cross-encoder (e.g., BGE-Reranker) to re-score the top-k candidates. While computationally expensive, it is essential for filtering out noise introduced by semantic drift.

### Pitfalls & Trade-offs
- **Latency**: Reranking adds significant overhead. Cache reranked results for frequent queries.
- **Complexity**: Managing two indices (vector + sparse) increases infrastructure maintenance and synchronization requirements.
- **Optimization**: Prioritize optimizing the embedding model over increasing chunk size; excessive context often degrades LLM attention performance.

## Live Market Skill Snapshot (Anonymized)
- **Python**: 118 JDs
- **FastAPI**: 86 JDs
- **Docker**: 84 JDs
- **SQL**: 67 JDs
- **PostgreSQL**: 62 JDs
- **Machine Learning**: 50 JDs
- **Generative AI**: 49 JDs
- **Deep Learning**: 46 JDs
- **Django**: 42 JDs
- **RESTful APIs**: 41 JDs
- **Flask**: 39 JDs
- **Git**: 39 JDs
