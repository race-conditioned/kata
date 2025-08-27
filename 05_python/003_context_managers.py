# py: implement a custom context manager twice: once with a class using __enter__/__exit__, and once with contextlib.contextmanager

import contextlib


class FileManager:
    """A context manager implemented with __enter__ and __exit__."""

    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        print(f"Opening file: {self.filename}")
        self.file = open(self.filename, self.mode, encoding="utf-8")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type:
            print(f"An exception occurred: {exc_value}")
        print(f"Closing file: {self.filename}")
        if self.file:
            self.file.close()
        # returning False propagates exceptions, True would suppress them
        return False


@contextlib.contextmanager
def managed_file(filename, mode):
    """A context manager implemented with @contextmanager."""
    print(f"Opening file: {filename}")
    f = open(filename, mode, encoding="utf-8")
    try:
        yield f
    finally:
        print(f"Closing file: {filename}")
        f.close()


def main():
    # Using the class-based context manager
    with FileManager("example_003.txt", "w") as f:
        f.write("Hello from __enter__/__exit__!\n")

    # Using the contextlib context manager
    with managed_file("example_003.txt", "a") as f:
        f.write("Hello from contextlib!\n")


if __name__ == "__main__":
    main()

