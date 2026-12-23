import asyncio
from typing import List


class BoundedWorkerPool:
    """Manages concurrent execution of coroutines using a bounded semaphore."""

    def __init__(self, limit: int):
        self.semaphore = asyncio.Semaphore(limit)
        self.active_workers = 0
        self.max_concurrent_seen = 0

    async def run_task(self, coro):
        async with self.semaphore:
            self.active_workers += 1
            self.max_concurrent_seen = max(
                self.max_concurrent_seen, self.active_workers
            )
            try:
                return await coro
            finally:
                self.active_workers -= 1

    async def map(self, coros: List) -> List:
        """Run multiple coroutines concurrently bounded by the pool limit."""
        tasks = [self.run_task(c) for c in coros]
        return await asyncio.gather(*tasks)


if __name__ == "__main__":
    async def sample_task(val: int, delay: float = 0.01) -> int:
        await asyncio.sleep(delay)
        return val * 2

    async def main():
        pool = BoundedWorkerPool(limit=2)
        coros = [sample_task(i) for i in range(5)]
        results = await pool.map(coros)
        assert results == [0, 2, 4, 6, 8], f"Unexpected results: {results}"
        assert pool.max_concurrent_seen <= 2, f"Concurrency exceeded limit: {pool.max_concurrent_seen}"
        assert pool.active_workers == 0, f"Workers leaked: {pool.active_workers}"
        print("Asyncio Bounded Worker Pool tests passed successfully.")

    asyncio.run(main())
