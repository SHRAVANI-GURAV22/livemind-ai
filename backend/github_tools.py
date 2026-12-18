
import json

import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client
from langchain_core.tools import tool

from backend.config import GITHUB_MCP_URL, GITHUB_USERNAME
from backend.github_service import (
    get_headers,
    extract_result,
    search_repositories,
    get_repository_file,
    list_repository_commits
)


async def get_github_client():
    """
    Create a connection to the GitHub MCP server.
    """

    headers = get_headers()

    http_client = httpx2.AsyncClient(
        headers=headers,
        timeout=httpx2.Timeout(30.0, read=300.0)
    )

    return http_client


async def execute_github_operation(operation, **kwargs):
    """
    Open an MCP connection, execute an operation,
    and close the connection safely.
    """

    async with await get_github_client() as http_client:

        transport = streamable_http_client(
            GITHUB_MCP_URL,
            http_client=http_client
        )

        async with Client(transport) as client:

            if operation == "search":
                result = await search_repositories(
                    client,
                    kwargs["username"]
                )

            elif operation == "read_file":
                result = await get_repository_file(
                    client,
                    kwargs["owner"],
                    kwargs["repo"],
                    kwargs.get("path", "README.md")
                )

            elif operation == "commits":
                result = await list_repository_commits(
                    client,
                    kwargs["owner"],
                    kwargs["repo"],
                    kwargs.get("limit", 5)
                )

            else:
                raise ValueError("Unknown GitHub operation")

            return json.dumps(result, default=str, ensure_ascii=False)


@tool
async def github_search_repositories():
    """Search repositories belonging to the configured GitHub user."""

    if not GITHUB_USERNAME:
        raise ValueError("GITHUB_USERNAME is missing in .env")

    return await execute_github_operation(
        "search",
        username=GITHUB_USERNAME
    )

@tool
async def github_read_repository_file(
    owner: str,
    repo: str,
    path: str = "README.md"
):
    """
    Read a file from a GitHub repository.
    Use README.md when the user asks about repository details.
    """

    return await execute_github_operation(
        "read_file",
        owner=owner,
        repo=repo,
        path=path
    )


@tool
async def github_get_recent_commits(
    owner: str,
    repo: str,
    limit: int = 5
):
    """
    Retrieve recent commits from a GitHub repository.
    """

    return await execute_github_operation(
        "commits",
        owner=owner,
        repo=repo,
        limit=limit
    )


github_tools = [
    github_search_repositories,
    github_read_repository_file,
    github_get_recent_commits
]
