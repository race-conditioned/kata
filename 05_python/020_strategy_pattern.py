# py: implement a strategy pattern for different payment methods

from typing import Protocol, Callable


# Define a Strategy interface using Protocol
class PaymentStrategy(Protocol):
    def pay(self, amount: float) -> None: ...


# Concrete strategies
class CreditCardPayment:
    def pay(self, amount: float) -> None:
        print(f"Paid ${amount:.2f} using Credit Card")


class PayPalPayment:
    def pay(self, amount: float) -> None:
        print(f"Paid ${amount:.2f} using PayPal")


class CryptoPayment:
    def pay(self, amount: float) -> None:
        print(f"Paid ${amount:.2f} using Bitcoin")


# Context that uses a strategy
class Checkout:
    def __init__(self, strategy: PaymentStrategy):
        self.strategy = strategy

    def process_order(self, amount: float):
        self.strategy.pay(amount)


def main():
    # Use CreditCard
    checkout1 = Checkout(CreditCardPayment())
    checkout1.process_order(100.0)

    # Use PayPal
    checkout2 = Checkout(PayPalPayment())
    checkout2.process_order(55.5)

    # Use Crypto
    checkout3 = Checkout(CryptoPayment())
    checkout3.process_order(250.0)


if __name__ == "__main__":
    main()

