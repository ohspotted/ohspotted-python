"""Use the asyncio client."""

import asyncio

from ohspotted import AsyncOhSpottedClient


async def main() -> None:
    async with AsyncOhSpottedClient() as client:  # reads OHSPOTTED_API_KEY
        response = await client.add_target(url="https://www.linkedin.com/company/linkedin")
        print(response.data)


asyncio.run(main())
