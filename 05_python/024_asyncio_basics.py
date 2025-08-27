# py: write two async tasks with asyncio that run concurrently and print messages

import asyncio


async def task_one():
    print("Task one: starting")
    await asyncio.sleep(1)
    print("Task one: finished")


async def task_two():
    print("Task two: starting")
    await asyncio.sleep(2)
    print("Task two: finished")


async def main():
    # Schedule tasks concurrently
    await asyncio.gather(
        task_one(),
        task_two(),
    )


if __name__ == "__main__":
    asyncio.run(main())

