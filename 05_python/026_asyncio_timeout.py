# py: wrap an async task with asyncio.wait_for to enforce a timeout

import asyncio


async def slow_task():
    print("Slow task: starting (will take 5s)")
    await asyncio.sleep(5)
    print("Slow task: finished")
    return "done"


async def main():
    try:
        # Enforce a 2-second timeout
        result = await asyncio.wait_for(slow_task(), timeout=2.0)
        print("Result:", result)
    except asyncio.TimeoutError:
        print("The task timed out!")


if __name__ == "__main__":
    asyncio.run(main())

