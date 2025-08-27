# py: implement a generator function that yields Fibonacci numbers, then consume it with next() and a for loop

def fibonacci_generator():
    """A generator that yields an infinite sequence of Fibonacci numbers."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def main():
    fib = fibonacci_generator()

    # Consume with next()
    print("Using next():")
    print(next(fib))  # 0
    print(next(fib))  # 1
    print(next(fib))  # 1
    print(next(fib))  # 2
    print(next(fib))  # 3

    # Consume with for loop
    print("\nUsing for loop (first 10 numbers):")
    fib = fibonacci_generator()
    for i, num in enumerate(fib):
        if i >= 10:
            break
        print(num, end=" ")
    print()


if __name__ == "__main__":
    main()

