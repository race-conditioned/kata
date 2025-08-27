# py: demonstrate numpy array creation, elementwise operations, and basic statistics

import numpy as np


def main():
    # Array creation
    arr = np.array([1, 2, 3, 4, 5])
    print("Array:", arr)

    zeros = np.zeros((2, 3))
    ones = np.ones((2, 3))
    rng = np.arange(0, 10, 2)

    print("Zeros:\n", zeros)
    print("Ones:\n", ones)
    print("Range:", rng)

    # Elementwise operations
    print("arr * 2:", arr * 2)
    print("arr + 10:", arr + 10)
    print("arr squared:", arr ** 2)

    # Vectorized operations between arrays
    arr2 = np.array([5, 4, 3, 2, 1])
    print("arr + arr2:", arr + arr2)
    print("arr * arr2:", arr * arr2)

    # Basic statistics
    print("Mean:", arr.mean())
    print("Std:", arr.std())
    print("Min:", arr.min())
    print("Max:", arr.max())
    print("Sum:", arr.sum())


if __name__ == "__main__":
    main()

