# py: add type hints to functions and variables, then demonstrate static checking with mypy

from typing import List, Dict, Optional


def add(x: int, y: int) -> int:
    """Add two integers."""
    return x + y


def greet(name: Optional[str] = None) -> str:
    """Return a greeting, handling None with a default."""
    if name is None:
        return "Hello, stranger!"
    return f"Hello, {name}!"


def average(values: List[float]) -> float:
    """Compute the average of a list of floats."""
    return sum(values) / len(values)


def main():
    # Typed variables
    count: int = 5
    pi: float = 3.14159
    user_roles: Dict[str, int] = {"alice": 1, "bob": 2}

    print(add(3, 4))
    print(greet("Alice"))
    print(greet())
    print(average([1.0, 2.0, 3.0]))

    # This would pass at runtime but mypy would warn:
    # print(add("a", "b"))


if __name__ == "__main__":
    main()

