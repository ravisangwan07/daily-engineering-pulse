import asyncio
import functools
import random
from typing import Any, Callable, TypeVar, ParamSpec

P = ParamSpec("P")
R = TypeVar("R")

def retry_with_backoff(
    max_retries: int = 3,
    initial_delay: float = 0.01,
    backoff_factor: float = 2.0,
    jitter: bool = True,
    retry_exceptions: tuple[type[BaseException], ...] = (Exception,),
) -> Callable[[Callable[P, Any]], Callable[P, Any]]:
    """Decorator that retries async endpoint functions using exponential backoff and jitter."""
    def decorator(func: Callable[P, Any]) -> Callable[P, Any]:
        @functools.wraps(func)
        async def wrapper(*args: P.args, **kwargs: P.kwargs) -> Any:
            delay = initial_delay
            for attempt in range(max_retries + 1):
                try:
                    return await func(*args, **kwargs)
                except retry_exceptions as exc:
                    if attempt == max_retries:
                        raise exc
                    sleep_time = random.uniform(0, delay) if jitter else delay
                    await asyncio.sleep(sleep_time)
                    delay *= backoff_factor
            raise RuntimeError("Unreachable state in retry wrapper")
        return wrapper
    return decorator


if __name__ == "__main__":
    async def main() -> None:
        # Test 1: Immediate success
        call_count_1 = 0

        @retry_with_backoff(max_retries=3, initial_delay=0.001, jitter=False)
        async def success_handler() -> str:
            nonlocal call_count_1
            call_count_1 += 1
            return "success"

        res1 = await success_handler()
        assert res1 == "success"
        assert call_count_1 == 1

        # Test 2: Transient failure recovered within retries
        call_count_2 = 0

        @retry_with_backoff(max_retries=3, initial_delay=0.001, jitter=False)
        async def transient_fail_handler() -> str:
            nonlocal call_count_2
            call_count_2 += 1
            if call_count_2 < 3:
                raise ValueError("Temporary service issue")
            return "recovered"

        res2 = await transient_fail_handler()
        assert res2 == "recovered"
        assert call_count_2 == 3

        # Test 3: Exhausted retries raises final exception
        call_count_3 = 0

        @retry_with_backoff(max_retries=2, initial_delay=0.001, jitter=False)
        async def permanent_fail_handler() -> None:
            nonlocal call_count_3
            call_count_3 += 1
            raise KeyError("Resource missing")

        caught = False
        try:
            await permanent_fail_handler()
        except KeyError:
            caught = True
        assert caught
        assert call_count_3 == 3  # Initial try + 2 retries

        print("FastAPI retry wrapper assertions verified successfully.")

    asyncio.run(main())
