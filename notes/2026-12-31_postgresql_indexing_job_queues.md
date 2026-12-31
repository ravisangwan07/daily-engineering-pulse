# PostgreSQL Indexing: B-Tree vs GIN vs Partial Indexes for Job Queues (2026-12-31)

# PostgreSQL Indexing: Job Queues

High-throughput job queues suffer from index bloat and high write contention due to frequent `UPDATE` and `DELETE` operations on status columns.

### Indexing Strategies

*   **Standard B-Tree (`status, run_at`):** Efficient for point lookups, but suffers from severe bloat when rows transition rapidly between `pending`, `processing`, and `completed`.
*   **Partial Indexes (`WHERE status = 'pending'`):** The gold standard for queues. By indexing only pending jobs, the index footprint stays extremely small, fitting entirely in RAM, which drastically accelerates `SELECT ... FOR UPDATE SKIP LOCKED` queries.
*   **GIN (Generalized Inverted Index):** Ideal for querying complex job payloads (JSONB metadata), but too expensive for simple transactional queue state transitions due to high write amplification.

### Architecture Pitfalls

*   **Bloat & Autovacuum Lag:** High write volumes cause dead tuples. Aggressive autovacuum tuning is mandatory.
*   **Sort Order:** Ensure `run_at` ordering matches worker polling patterns to avoid sequential scans.

### Trade-offs

Partial indexes trade write overhead for lightning-fast reads, making them the default choice for modern Postgres job processing.

## Live Market Skill Snapshot (Anonymized)
- **Python**: 260 JDs
- **SQL**: 178 JDs
- **FastAPI**: 169 JDs
- **Docker**: 169 JDs
- **PostgreSQL**: 161 JDs
- **Machine Learning**: 94 JDs
- **Generative AI**: 93 JDs
- **Deep Learning**: 91 JDs
- **ETL**: 85 JDs
- **Data Science**: 84 JDs
- **Pandas**: 83 JDs
- **Snowflake**: 83 JDs
