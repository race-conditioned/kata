# py: explore cpython internals with sys.getsizeof, id, and disassembly

import sys
import dis


def add(a, b):
    return a + b


def main():
    # Object identity
    x = 42
    y = 42
    print("id(x):", id(x))
    print("id(y):", id(y))
    print("Same object?", x is y)

    # Memory size of objects
    print("\nSize of int(42):", sys.getsizeof(42), "bytes")
    print("Size of empty list:", sys.getsizeof([]), "bytes")
    print("Size of list with 100 elements:", sys.getsizeof([0] * 100), "bytes")

    # Disassemble bytecode
    print("\nDisassembly of add function:")
    dis.dis(add)

    # Interned strings
    s1 = "hello"
    s2 = "hello"
    print("\nInterned strings s1 is s2:", s1 is s2)


if __name__ == "__main__":
    main()

