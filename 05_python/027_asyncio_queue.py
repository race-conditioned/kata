# py: implement a producer-consumer pattern using asyncio.Queue

import asyncio
import random


async def producer(queue: asyncio.Queue, n: int):
    for i in range(n):
        await asyncio.sleep(random.uniform(0.1, 0.5))  # simulate work
        item = f"item-{i}"
        await queue.put(item)
        print(f"Produced {item}")
    # Signal consumers to stop
    await queue.put(None)


async def consumer(queue: asyncio.Queue, name: str):
    while True:
        item = await queue.get()
        if item is None:
            # Put None back for other consumers
            await queue.put(None)
            print(f"{name} exiting")
            break
        await asyncio.sleep(random.uniform(0.2, 0.6))  # simulate processing
        print(f"{name} consumed {item}")


async def main():
    queue = asyncio.Queue()
    producers = [asyncio.create_task(producer(queue, 5))]
    consumers = [
        asyncio.create_task(consumer(queue, "Consumer-1")),
        asyncio.create_task(consumer(queue, "Consumer-2")),
    ]

    await asyncio.gather(*producers)
    await asy

