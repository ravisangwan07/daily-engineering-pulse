# RAG Chunking, Hybrid BM25 + Vector Retrieval & Reranking Trade-offs (2027-01-01)

# RAG Chunking, Hybrid BM25 + Vector Retrieval & Reranking Trade-offs

Effective Retrieval-Augmented Generation (RAG) relies on three foundational pillars: deterministic chunking, hybrid retrieval, and neural reranking.

## Architecture & Key Components
1. **Chunking**: Prefer semantic chunking over fixed-size token splitting to preserve context boundaries. Aim for 256-512 token windows with 15-20% overlap.
2. **Hybrid Retrieval**: Combine dense vector embeddings (capturing semantic intent) with sparse BM25/SPLADE (capturing exact keyword matches, error codes, and IDs). Fuse scores using Reciprocal Rank Fusion (RRF).
3. **Reranking**: Pass the top-50 candidates through a cross-encoder (e.g., BGE-Reranker) to select the final top-5 for the LLM context.

## Pitfalls & Trade-offs
* **Latency Overhead**: Cross-encoders add 50-150ms of inference latency per query. Cache frequent retrieval results via Redis.
* **Memory Footprint**: Sparse indices scale linearly with vocabulary size and corpus growth; vector indices require quantized HNSW graphs (e.g., FP16/INT8) to control RAM consumption.
* **Context Fragmentation**: Over-aggressive chunking discards global document narrative; under-chunking dilutes dense embedding specificity.

## Live Market Skill Snapshot (Anonymized)
- **Python**: 265 JDs
- **SQL**: 181 JDs
- **FastAPI**: 171 JDs
- **Docker**: 171 JDs
- **PostgreSQL**: 164 JDs
- **Machine Learning**: 98 JDs
- **Generative AI**: 94 JDs
- **Deep Learning**: 93 JDs
- **ETL**: 86 JDs
- **Data Science**: 85 JDs
- **Pandas**: 85 JDs
- **Snowflake**: 85 JDs
