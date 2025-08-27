# py: use contextlib.contextmanager to temporarily change the working directory

import os
from contextlib import contextmanager


@contextmanager
def change_dir(destination: str):
    """Temporarily change the working directory."""
    prev_dir = os.getcwd()
    try:
        print(f"Changing dir from {prev_dir} to {destination}")
        os.chdir(destination)
        yield
    finally:
        print(f"Reverting back to {prev_dir}")
        os.chdir(prev_dir)


def main():
    print("Initial dir:", os.getcwd())

    # Using the context manager
    with change_dir("/tmp"):
        print("Inside context:", os.getcwd())

    print("Outside context:", os.getcwd())


if __name__ == "__main__":
    main()

