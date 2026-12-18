
import asyncio

from backend.github_tools import (
    github_search_repositories,
    github_read_repository_file,
    github_get_recent_commits
)


async def main():

    print("\n===== SEARCH REPOSITORIES =====")

    repositories = await github_search_repositories.ainvoke({
        "username": "SHRAVANI-GURAV22"
    })

    print(repositories[:2000])

    print("\n===== READ README =====")

    readme = await github_read_repository_file.ainvoke({
        "owner": "SHRAVANI-GURAV22",
        "repo": "Multi-agent-research-system",
        "path": "README.md"
    })

    print(readme[:2000])

    print("\n===== RECENT COMMITS =====")

    commits = await github_get_recent_commits.ainvoke({
        "owner": "SHRAVANI-GURAV22",
        "repo": "Multi-agent-research-system",
        "limit": 5
    })

    print(commits[:2000])


if __name__ == "__main__":
    asyncio.run(main())
