# py: implement the observer pattern where a Subject notifies multiple Observers when its state changes

from typing import List, Protocol


class Observer(Protocol):
    def update(self, message: str) -> None: ...


class Subject:
    def __init__(self):
        self._observers: List[Observer] = []

    def attach(self, observer: Observer):
        self._observers.append(observer)

    def detach(self, observer: Observer):
        self._observers.remove(observer)

    def notify(self, message: str):
        for obs in self._observers:
            obs.update(message)


# Concrete observers
class EmailNotifier:
    def update(self, message: str):
        print(f"[Email] {message}")


class SMSNotifier:
    def update(self, message: str):
        print(f"[SMS] {message}")


class SlackNotifier:
    def update(self, message: str):
        print(f"[Slack] {message}")


def main():
    subject = Subject()

    email = EmailNotifier()
    sms = SMSNotifier()
    slack = SlackNotifier()

    subject.attach(email)
    subject.attach(sms)
    subject.attach(slack)

    # Notify all observers
    subject.notify("New order has been placed.")
    subject.notify("Order has been shipped.")

    # Detach one observer
    subject.detach(sms)
    subject.notify("Order delivered successfully.")


if __name__ == "__main__":
    main()

