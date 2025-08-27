# py: use __slots__ to restrict attributes on a class, show difference with a normal class

class NormalPoint:
    """Normal class, can have arbitrary attributes."""
    def __init__(self, x, y):
        self.x = x
        self.y = y


class SlottedPoint:
    """Class with __slots__, only allows predefined attributes."""
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


def main():
    # Normal class
    p1 = NormalPoint(1, 2)
    p1.z = 3   # Works fine
    print(f"NormalPoint: ({p1.x}, {p1.y}, {p1.z})")

    # Slotted class
    p2 = SlottedPoint(4, 5)
    try:
        p2.z = 6   # Raises AttributeError
    except AttributeError as e:
        print("Error assigning new attribute on SlottedPoint:", e)

    # Memory comparison (slotted is usually smaller)
    import sys
    print("NormalPoint size:", sys.getsizeof(p1.__dict__))
    print("SlottedPoint has no __dict__:", hasattr(p2, "__dict__"))


if __name__ == "__main__":
    main()

