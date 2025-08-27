# py: write a decorator that measures and prints the execution time of a function, then use it on two sample functions

import time
from functools import wraps


def timing_decorator(func):
    """A decorator that prints how long a function took to run."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"Function {func.__name__!r} took {end - start:.6f} seconds")
        return result
    return wrapper


@timing_decorator
def slow_add(a, b):
    """A function that simulates slow work with sleep."""
    time.sleep(0.5)
    return a + b


@timing_decorator
def compute_sum(n):
    """Compute the sum of numbers 1..n."""
    return sum(range(1, n + 1))


def main():
    print(slow_add(2, 3))
    print(compute_sum(1000000))


if __name__ == "__main__":
    main()

