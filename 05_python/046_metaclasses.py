# py: define a custom metaclass that automatically adds a greet() method to every class

class AutoGreetMeta(type):
    def __new__(mcs, name, bases, namespace):
        # If greet is not defined, add a default one
        if "greet" not in namespace:
            def greet(self):
                return f"Hello from {self.__class__.__name__}!"
            namespace["greet"] = greet
        return super().__new__(mcs, name, bases, namespace)


# Classes using the metaclass
class Person(metaclass=AutoGreetMeta):
    def __init__(self, name):
        self.name = name


class Robot(metaclass=AutoGreetMeta):
    def greet(self):  # override the default
        return "Beep boop 🤖"


def main():
    p = Person("Alice")
    r = Robot()

    print(p.greet())  # default greet added by metaclass
    print(r.greet())  # custom greet defined manually


if __name__ == "__main__":
    main()

