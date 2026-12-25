"""Thread-safe Token Bucket rate limiter using monotonic clock."""

from __future__ import annotations
import threading
import time


class TokenBucket:
    def __init__(self, capacity: float, refill_per_sec: float) -> None:
        self.capacity = capacity
        self.tokens = capacity
        self.refill_per_sec = refill_per_sec
        self.last_ts = time.monotonic()
        self._lock = threading.Lock()

    def allow(self, cost: float = 1.0, now: float | None = None) -> bool:
        with self._lock:
            cur = time.monotonic() if now is None else now
            elapsed = max(0.0, cur - self.last_ts)
            self.tokens = min(self.capacity, self.tokens + elapsed * self.refill_per_sec)
            self.last_ts = cur
            if self.tokens >= cost:
                self.tokens -= cost
                return True
            return False


if __name__ == "__main__":
    tb = TokenBucket(capacity=3.0, refill_per_sec=1.0)
    assert tb.allow(now=0.0)
    assert tb.allow(now=0.0)
    assert tb.allow(now=0.0)
    assert not tb.allow(now=0.1)
    assert tb.allow(now=1.5)
    print("TokenBucket tests passed.")
