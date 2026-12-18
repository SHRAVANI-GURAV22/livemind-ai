
import asyncio
import json

import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client

from backend.config import (
    GITHUB_TOKEN,
    GITHUB_MCP_URL,
    validate_config
)


# --------------------------------------------------
# 1. GITHUB CONNECTION CONFIGURATION
# --------------------------------------------------

def get_headers():
    validate_config()

    return {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "X-MCP-Toolsets": "repos"
    }


# --------------------------------------------------
# 2. PROCESS MCP TOOL RESULTS
# --------------------------------------------------

def extract_result(result):
    """
    Normalize MCP responses into usable Python data.

    Supports:
    1. Structured content
    2. Normal text blocks
    3. Nested resource blocks
    """

    if result.is_error:
        raise RuntimeError(
            f"GitHub MCP tool failed: {result.content}"
        )

    # First, inspect structured content.
    data = result.structured_content

    if data is not None:

        # Handle dictionary responses
        if isinstance(data, dict):

            extracted_parts = []

            for item in data.get("content", []):

                # Normal text block
                if isinstance(item, dict) and "text" in item:
                    extracted_parts.append(item["text"])

                # Nested resource block
                elif isinstance(item, dict) and "resource" in item:
                    resource = item["resource"]

                    if isinstance(resource, dict):
                        resource_text = resource.get("text")

                        if resource_text:
                            extracted_parts.append(resource_text)

            if extracted_parts:
                return "\n".join(extracted_parts)

        # Return other structured data unchanged
        return data

    # Fallback: inspect normal MCP content blocks
    extracted_parts = []

    for item in result.content:

        if hasattr(item, "text"):
            extracted_parts.append(item.text)

        elif hasattr(item, "resource"):
            resource = item.resource

            if hasattr(resource, "text"):
                extracted_parts.append(resource.text)

    if not extracted_parts:
        return []

    combined_text = "\n".join(extracted_parts)

    try:
        return json.loads(combined_text)
    except json.JSONDecodeError:
        return combined_text




# --------------------------------------------------
# 3. GITHUB REPOSITORY SEARCH
# --------------------------------------------------

async def search_repositories(client, username: str):

    result = await client.call_tool(
        "search_repositories",
        {
            "query": f"user:{username}",
            "perPage": 10,
            "minimal_output": True
        }
    )

    return extract_result(result)


# --------------------------------------------------
# 4. GET REPOSITORY FILE
# --------------------------------------------------


async def get_repository_file(
    client,
    owner: str,
    repo: str,
    path: str = "README.md"
):
    result = await client.call_tool(
        "get_file_contents",
        {
            "owner": owner,
            "repo": repo,
            "path": path
        }
    )

    content = extract_result(result)

    # Remove MCP download-status metadata
    if isinstance(content, str):
        first_line, separator, remaining = content.partition("\n")

        if first_line.startswith("successfully downloaded text file"):
            content = remaining if separator else ""

    return content.strip() if isinstance(content, str) else content


# --------------------------------------------------
# 5. GET REPOSITORY COMMITS
# --------------------------------------------------

async def list_repository_commits(
    client,
    owner: str,
    repo: str,
    limit: int = 5
):

    result = await client.call_tool(
        "list_commits",
        {
            "owner": owner,
            "repo": repo,
            "perPage": limit
        }
    )

    return extract_result(result)


# --------------------------------------------------
# 6. MANUAL TESTING
# --------------------------------------------------

async def main():

    username = input(
        "Enter your GitHub username: "
    ).strip()

    if not username:
        print("Username cannot be empty.")
        return

    repo = input(
        "Enter repository name: "
    ).strip()

    if not repo:
        print("Repository name cannot be empty.")
        return

    headers = get_headers()

    # Create ONE HTTP connection
    async with httpx2.AsyncClient(
        headers=headers,
        timeout=httpx2.Timeout(30.0, read=300.0)
    ) as http_client:

        transport = streamable_http_client(
            GITHUB_MCP_URL,
            http_client=http_client
        )

        # Create ONE MCP client
        async with Client(transport) as client:

            # Test 1: Search repositories
            repositories = await search_repositories(
                client,
                username
            )

            print("\n========== GITHUB REPOSITORIES ==========\n")
            print(json.dumps(
                repositories,
                indent=4,
                default=str
            ))

            # Test 2: Read README
            readme = await get_repository_file(
                client,
                username,
                repo,
                "README.md"
            )

            print("\n========== REPOSITORY README ==========\n")
            print(json.dumps(
                readme,
                indent=4,
                default=str
            ))

            # Test 3: Retrieve commits
            commits = await list_repository_commits(
                client,
                username,
                repo,
                limit=5
            )

            print("\n========== REPOSITORY COMMITS ==========\n")
            print(json.dumps(
                commits,
                indent=4,
                default=str
            ))


if __name__ == "__main__":
    asyncio.run(main())
