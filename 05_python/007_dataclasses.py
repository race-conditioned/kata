# py: replace a verbose class with a @dataclass that auto-generates __init__, __repr__, and comparison methods

from dataclasses import dataclass


# Traditional verbose class
class PointVerbose:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"PointVerbose(x={self.x}, y={self.y})"

    def __eq__(self, other):
        if isinstance(other, PointVerbose):
            return self.x == other.x and self.y == other.y
        return False


# Equivalent dataclass
@dataclass
class Point:
    x: int
    y: int


def main():
    # Using the verbose class
    p1 = PointVerbose(1, 2)
    p2 = PointVerbose(1, 2)
    print(p1)               # custom __repr__
    print(p1 == p2)         # custom __eq__

    # Using the dataclass
    p3 = Point(3, 4)
    p4 = Point(3, 4)
    print(p3)               # auto __repr__
    print(p3 == p4)         # auto __eq__

    # Dataclasses also give you ordering if enabled
    from dataclasses import dataclass

    @dataclass(order=True)
    class OrderedPoint:
        x: int
        y: int

    p5 = OrderedPoint(1, 2)
    p6 = OrderedPoint(2, 2)
    print(p5 < p6)          # True, compares by fields


if __name__ == "__main__":
    main()

