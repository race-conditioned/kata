# py: use collections.namedtuple to define a simple Point with x,y, then show field access, tuple unpacking, and immutability

from collections import namedtuple


# Define a namedtuple type
Point = namedtuple("Point", ["x", "y"])


def main():
    # Create a point
    p = Point(10, 20)

    # Access by field name
    print(f"Point.x = {p.x}, Point.y = {p.y}")

    # Access by index (like a normal tuple)
    print(f"Index access: {p[0]}, {p[1]}")

    # Tuple unpacking
    x, y = p
    print(f"Unpacked: x={x}, y={y}")

    # Namedtuples are immutable
    try:
        p.x = 99
    except AttributeError as e:
        print("Immutable:", e)

    # Namedtuples have helper methods
    print("As dict:", p._asdict())
    print("Replace field:", p._replace(y=30))


if __name__ == "__main__":
    main()

