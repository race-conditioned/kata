# py: use multiprocessing.Pool to parallelize a cpu-bound task like squaring numbers

import multiprocessing as mp
import os


def square(n: int) -> int:
    """CPU-bound task: return the square of a number."""
    print(f"Process {os.getpid()} squaring {n}")
    return n * n


def main():
    numbers = list(range(1, 11))  # 1..10

    # Create a pool of worker processes
    with mp.Pool(processes=4) as pool:
        results = pool.map(square, numbers)

    print("Results:", results)


if __name__ == "__main__":
    main()

