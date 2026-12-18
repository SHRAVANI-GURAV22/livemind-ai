
import asyncio
import os

import httpx
from dotenv import load_dotenv
from mcp import Client
from mcp.client.streamable_http import streamable_http_client

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_MCP_URL = os.getenv("GITHUB_MCP_URL")


async def test_github_connection():

    if not GITHUB_TOKEN:
        raise ValueError("GITHUB_TOKEN is missing from .env")

    if not GITHUB_MCP_URL:
        raise ValueError("GITHUB_MCP_URL is missing from .env")

    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "X-MCP-Toolsets": "repos"
    }

    async with httpx.AsyncClient(
        headers=headers,
        timeout=httpx.Timeout(30.0, read=300.0)
    ) as http_client:

        transport = streamable_http_client(
            GITHUB_MCP_URL,
            http_client=http_client
        )

        async with Client(transport) as client:

            result = await client.list_tools()

            print("\nGITHUB MCP CONNECTION SUCCESSFUL!")
            print("\nAvailable GitHub tools:")

            for tool in result.tools:

                print(f"\nTool: {tool.name}")
                print(f"Description: {tool.description}")

                if tool.name in [
                    "search_repositories",
                    "get_file_contents",
                    "list_commits"
                ]:
                    print("Input parameters:")
                    print(
                        tool.model_dump(by_alias=True).get(
                            "inputSchema", {}
                        )
                    )


if __name__ == "__main__":
    asyncio.run(test_github_connection())
