# py: use getattr, setattr, hasattr, and dir for runtime reflection

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hi, I'm {self.name} and I'm {self.age} years old."


def main():
    p = Person("Alice", 30)

    # getattr
    print("Name via getattr:", getattr(p, "name"))
    print("Greet via getattr:", getattr(p, "greet")())

    # hasattr
    print("Has 'age'?", hasattr(p, "age"))
    print("Has 'address'?", hasattr(p, "address"))

    # setattr
    setattr(p, "age", 31)
    print("Updated age:", p.age)

    setattr(p, "city", "New York")  # add new attribute dynamically
    print("New attribute city:", p.city)

    # dir
    print("\nAll attributes via dir:")
    print(dir(p))


if __name__ == "__main__":
    main()

