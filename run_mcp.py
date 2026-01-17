import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient

async def main():
    client = MultiServerMCPClient(
        {
            "area": {
                "transport": "stdio",
                "command": "python",
                "args": ["mcp_server.py"]
            }
        }
    )

    tools = await client.get_tools()
    print(tools)

    asyncio.run(main())