import asyncio
from typing import List


class BoundedWorkerPool:
    """Manages execution of async tasks with a strict concurrency limit."""

    def __init__(self, limit: int):
        self.semaphore = asyncio.Semaphore(limit)
        self.active_count = 0
        self.peak_count = 0
        self._lock = asyncio.Lock()

    async def run(self, coro):
        async with self.semaphore:
            async with self._lock:
                self.active_count += 1
                if self.active_count > self.peak_count:
                    self.peak_count = self.active_count
            try:
                return await coro
            finally:
                async with self._lock:
                    self.active_count -= 1


async def sample_task(delay: float, value: int) -> int:
    await asyncio.sleep(delay)
    return value * 2


async def main():
    pool = BoundedWorkerPool(limit=2)
    tasks = [
        pool.run(sample_task(0.05, 1)),
        pool.run(sample_task(0.05, 2)),
        pool.run(sample_task(0.05, 3)),
        pool.run(sample_task(0.05, 4))
    ]
    results = await asyncio.gather(*tasks)
    assert results == [2, 4, 6, 8]
    assert pool.peak_count <= 2
    assert pool.active_count == 0
    print("Asyncio Bounded Worker Pool tests passed successfully!")


if __name__ == "__main__":
    asyncio.run(main())
