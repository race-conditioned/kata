# py: use the inspect module to examine functions, signatures, and source code

import inspect


def example_function(a: int, b: str = "default", *args, **kwargs) -> str:
    """An example function for inspection."""
    return f"a={a}, b={b}, args={args}, kwargs={kwargs}"


class MyClass:
    def method(self, x):
        return x * 2


def main():
    # Get signature
    sig = inspect.signature(example_function)
    print("Signature:", sig)

    # Get docstring
    print("Docstring:", inspect.getdoc(example_function))

    # Get source code
    print("\nSource code of example_function:")
    print(inspect.getsource(example_function))

    # Get module info
    print("Defined in module:", inspect.getmodule(example_function).__name__)

    # Inspect a class
    print("\nMembers of MyClass:")
    for name, member in inspect.getmembers(MyClass):
        if inspect.isfunction(member):
            print("-", name, "->", member)


if __name__ == "__main__":
    main()

