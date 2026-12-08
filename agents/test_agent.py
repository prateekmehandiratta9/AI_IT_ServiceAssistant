
import asyncio
from agents.it_support_agent import get_it_support_response


async def main():
    response = await get_it_support_response(
        "My VPN is not connecting. Help me troubleshoot."
    )

    print("\nAgent response:\n")
    print(response)


if __name__ == "__main__":
    asyncio.run(main())
