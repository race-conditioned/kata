# py: use functools.lru_cache to optimize a recursive fibonacci function

from functools import lru_cache
import time


@lru_cache(maxsize=None)  # cache unlimited results
def fib(n: int) -> int:
    """Return the nth Fibonacci number using recursion and caching."""
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


def main():
    n = 35

    # Without cache (simulate by clearing cache)
    fib.cache_clear()
    start = time.perf_counter()
    print(f"fib({n}) =", fib(n))
    end = time.perf_counter()
    print(f"Time with cache on first run: {end - start:.6f} seconds")

    # With cache (subsequent calls are instant)
    start = time.perf_counter()
    print(f"fib({n}) =", fib(n))
    end = time.perf_counter()
    print(f"Time with cache on second run: {end - start:.6f} seconds")

    # Show cache info
    print("Cache info:", fib.cache_info())


if __name__ == "__main__":
    main()

