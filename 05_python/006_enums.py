# py: define an Enum of task statuses (PENDING, RUNNING, DONE), then use it in logic and iteration

from enum import Enum, auto


class Status(Enum):
    PENDING = auto()
    RUNNING = auto()
    DONE = auto()


def main():
    # Create variables with enum values
    task_status = Status.PENDING
    print(f"Initial status: {task_status}")

    # Transition through states
    if task_status == Status.PENDING:
        task_status = Status.RUNNING
        print(f"Now status: {task_status}")

    if task_status == Status.RUNNING:
        task_status = Status.DONE
        print(f"Now status: {task_status}")

    # Iterate over all enum members
    print("\nAll statuses:")
    for status in Status:
        print(f"- {status.name} = {status.value}")

    # Compare enums
    print("\nComparisons:")
    print(Status.DONE == Status.DONE)   # True
    print(Status.DONE == Status.RUNNING)  # False


if __name__ == "__main__":
    main()

