# py: implement a custom iterator class called Countdown that counts down from n to 1

class Countdown:
    """Custom iterator that counts down from n to 1."""

    def __init__(self, n):
        self.current = n

    def __iter__(self):
        # The iterator protocol requires returning self
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


def main():
    countdown = Countdown(5)

    print("Iterating with for loop:")
    for num in countdown:
        print(num, end=" ")
    print()

    # Demonstrating manual iteration
    countdown2 = Countdown(3)
    print("\nIterating manually with next():")
    try:
        while True:
            print(next(countdown2), end=" ")
    except StopIteration:
        print("\nDone!")


if __name__ == "__main__":
    main()

