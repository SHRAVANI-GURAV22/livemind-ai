
from langchain_core.tools import tool

from backend.memory.memory_service import (
    save_memory,
    get_memories
)


@tool
def save_user_memory(
    memory_text: str,
    category: str = "general"
) -> str:
    """
    Save useful user information into persistent MongoDB memory.

    Use this tool when the user explicitly asks to remember
    information or save a useful long-term preference or fact.
    """

    user_id = "demo_user"

    memory_id = save_memory(
        user_id=user_id,
        memory_text=memory_text,
        category=category
    )

    return f"Memory saved successfully. Memory ID: {memory_id}"


@tool
def search_user_memories(
    query: str = ""
) -> str:
    """
    Retrieve previously stored user memories from MongoDB.

    Use this tool when previous user information or preferences
    may help answer the current question.
    """

    user_id = "demo_user"

    memories = get_memories(user_id, limit=20)

    if not memories:
        return "No saved memories found."

    if query:
        query_words = query.lower().split()

        matching_memories = [
            memory for memory in memories
            if any(
                word in memory["memory"].lower()
                for word in query_words
            )
        ]

        memories = matching_memories

    if not memories:
        return "No matching memories found."

    output = []

    for memory in memories:
        output.append(
            f"Category: {memory['category']}\n"
            f"Memory: {memory['memory']}"
        )

    return "\n\n".join(output)


memory_tools = [
    save_user_memory,
    search_user_memories
]
