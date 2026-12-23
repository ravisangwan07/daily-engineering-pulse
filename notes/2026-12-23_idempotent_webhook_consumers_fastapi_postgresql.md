# Designing Idempotent Webhook Consumers in FastAPI + PostgreSQL (2026-12-23)

## Architecture & Key Points
- **Deduplication Key:** Extract a unique deterministic event ID from incoming webhook payloads (or headers) to serve as a primary isolation key.
- **Transaction Isolation:** Use PostgreSQL explicit transactions (`SERIALIZABLE` or `READ COMMITTED` with unique constraints) to ensure atomic processing and save state.
- **FastAPI Lifecycle:** Acknowledge receipts early with HTTP 200/222 after persisting the raw event payload in an `events_inbox` table, then process asynchronously via background tasks or message brokers.

## Pitfalls
- **At-Least-Once Delivery Race Conditions:** Concurrent retries for the same event ID can bypass naive existence checks if not protected by a database unique constraint.
- **Side-Effect Duplication:** Dispatching external API calls before committing the idempotency state token results in ghost side-effects.

## Complexity & Trade-offs
- **Storage Overhead:** Storing every processed event ID perpetually requires retention pruning policies or partitioning.
- **Latency vs Safety:** Enforcing strict synchronous uniqueness checks adds DB round-trip overhead but guarantees zero-duplicate execution states.

## Live Market Skill Snapshot (Anonymized)
- **Python**: 220 JDs
- **SQL**: 149 JDs
- **FastAPI**: 145 JDs
- **Docker**: 145 JDs
- **PostgreSQL**: 134 JDs
- **Generative AI**: 81 JDs
- **Machine Learning**: 80 JDs
- **Deep Learning**: 79 JDs
- **Snowflake**: 68 JDs
- **Data Science**: 67 JDs
- **Pandas**: 67 JDs
- **ETL**: 67 JDs
