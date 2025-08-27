# py: spawn multiple threads that each do some simulated work, then wait for them to finish

import threading
import time


def worker(name: str, duration: float):
    """Simulate work by sleeping for `duration` seconds."""
    print(f"[{name}] starting work for {duration} seconds")
    time.sleep(duration)
    print(f"[{name}] finished work")


def main():
    threads = []

    # Create 3 worker threads
    for i, dur in enumerate([1, 2, 3], start=1):
        t = threading.Thread(target=worker, args=(f"Worker-{i}", dur))
        threads.append(t)
        t.start()

    # Wait for all threads to complete
    for t in threads:
        t.join()

    print("All threads have completed.")


if __name__ == "__main__":
    main()

