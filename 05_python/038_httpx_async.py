# py: use httpx with asyncio to make multiple async requests concurrently

import asyncio
import httpx


async def fetch(client: httpx.AsyncClient, url: str):
    response = await client.get(url)
    response.raise_for_status()
    print(f"Fetched {url}: {len(response.text)} chars")
    return response.text


async def main():
    urls = [
        "https://httpbin.org/get",
        "https://httpbin.org/uuid",
        "https://httpbin.org/ip",
    ]

    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(*(fetch(client, url) for url in urls))

    print("Got", len(results), "responses")


if __name__ == "__main__":
    asyncio.run(main())

