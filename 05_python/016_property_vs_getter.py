# py: compare using a traditional getter method vs using @property for attribute access

class CircleWithGetter:
    """Circle using a traditional getter method."""
    def __init__(self, radius: float):
        self._radius = radius

    def get_area(self) -> float:
        from math import pi
        return pi * self._radius ** 2


class CircleWithProperty:
    """Circle using @property for cleaner syntax."""
    def __init__(self, radius: float):
        self._radius = radius

    @property
    def area(self) -> float:
        from math import pi
        return pi * self._radius ** 2


def main():
    c1 = CircleWithGetter(3)
    print("CircleWithGetter area:", c1.get_area())  # explicit method call

    c2 = CircleWithProperty(3)
    print("CircleWithProperty area:", c2.area)      # accessed like an attribute


if __name__ == "__main__":
    main()

