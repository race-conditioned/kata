# py: run multiple async tasks with asyncio.gather and collect their results

import asyncio
import random


async def compute_square(n: int) -> int:
    """Simulate async work by squaring a number after a random delay."""
    delay = random.uniform(0.5, 1.5)
    await asyncio.sleep(delay)
    print(f"Square of {n} computed after {delay:.2f}s")
    return n * n


async def main():
    numbers = [1, 2, 3, 4, 5]

    # Run tasks concurrently and gather results
    results = await asyncio.gather(*(compute_square(n) for n in numbers))
    print("Results:", results)


if __name__ == "__main__":
    asyncio.run(main())

