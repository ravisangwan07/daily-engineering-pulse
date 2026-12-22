# Designing Idempotent Webhook Consumers in FastAPI + PostgreSQL (2026-12-22)

# Designing Idempotent Webhook Consumers in FastAPI + PostgreSQL

Webhook delivery is at-least-once. Consumers must handle duplicate events gracefully without race conditions.

## Architecture
1. **Deduplication Table:** Store unique provider event IDs in a PostgreSQL table with a `PRIMARY KEY` or `UNIQUE` constraint.
2. **FastAPI Flow:** Receive the payload, compute/extract the event ID, and attempt an atomic `INSERT ... ON CONFLICT DO NOTHING` (or handle `IntegrityError`).
3. **State Machine:** Track processing state (`pending`, `processed`, `failed`) to allow retries for transient failures while blocking duplicates.

## Pitfalls
* **Read-then-Write Races:** Checking `SELECT` before `INSERT` introduces race conditions under concurrent deliveries. Always rely on DB constraints.
* **Long-Running Transactions:** Keep transactions short. Do not execute heavy third-party API calls inside the database lock.

## Trade-offs
Using DB constraints guarantees consistency but couples durability tightly to PostgreSQL storage performance. Ensure webhook payload metadata is indexed properly.

## Live Market Skill Snapshot (Anonymized)
- **Python**: 213 JDs
- **SQL**: 142 JDs
- **Docker**: 139 JDs
- **FastAPI**: 138 JDs
- **PostgreSQL**: 128 JDs
- **Machine Learning**: 79 JDs
- **Generative AI**: 77 JDs
- **Deep Learning**: 77 JDs
- **ETL**: 66 JDs
- **RESTful APIs**: 66 JDs
- **Data Science**: 65 JDs
- **Pandas**: 64 JDs
