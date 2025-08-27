# py: implement a closure in python, call it make_counter, then increment it 3 times and print the results

def make_counter():
    """Closure that captures an internal counter value."""
    count = 0

    def increment():
        nonlocal count  # tell Python we want to use the outer variable
        count += 1
        return count

    return increment


def main():
    counter = make_counter()

    print(counter())  # 1
    print(counter())  # 2
    print(counter())  # 3


if __name__ == "__main__":
    main()
