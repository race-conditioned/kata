# py: use functools.singledispatch to overload a function for different types

from functools import singledispatch
from typing import Any


@singledispatch
def process(value: Any):
    print(f"Default handler: {value!r}")


@process.register
def _(value: int):
    print(f"Integer handler: {value} squared = {value ** 2}")


@process.register
def _(value: str):
    print(f"String handler: {value.upper()}")


@process.register
def _(value: list):
    print(f"List handler: length {len(value)}; contents = {value}")


def main():
    process(10)
    process("hello")
    process([1, 2, 3])
    process(3.14)  # falls back to default


if __name__ == "__main__":
    main()

