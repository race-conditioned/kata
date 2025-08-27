# py: demonstrate map, filter, and reduce on a list of numbers

from functools import reduce


def main():
    nums = [1, 2, 3, 4, 5, 6]

    # map: square each number
    squares = list(map(lambda x: x * x, nums))
    print("Squares:", squares)

    # filter: keep only even numbers
    evens = list(filter(lambda x: x % 2 == 0, nums))
    print("Evens:", evens)

    # reduce: compute the product of all numbers
    product = reduce(lambda x, y: x * y, nums)
    print("Product:", product)

    # combine: sum of squares of even numbers
    sum_squares_evens = reduce(lambda acc, x: acc + x * x, filter(lambda n: n % 2 == 0, nums), 0)
    print("Sum of squares of evens:", sum_squares_evens)


if __name__ == "__main__":
    main()

