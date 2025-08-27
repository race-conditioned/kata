# py: use functools.partial to pre-fill arguments of a function

from functools import partial


def power(base: int, exponent: int) -> int:
    return base ** exponent


def main():
    # Create a new function that always squares its input
    square = partial(power, exponent=2)

    # Create a new function that always cubes its input
    cube = partial(power, exponent=3)

    print("Square of 5:", square(5))  # power(5, 2)
    print("Cube of 4:", cube(4))      # power(4, 3)

    # Partial can also fix positional arguments
    double_power_of_two = partial(power, 2)  # fixes base=2
    print("2^10:", double_power_of_two(10))


if __name__ == "__main__":
    main()

