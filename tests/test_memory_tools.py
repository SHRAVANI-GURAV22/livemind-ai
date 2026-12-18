
from backend.memory.memory_tools import (
    save_user_memory,
    search_user_memories
)

print("\n========== TESTING MEMORY TOOLS ==========")

# Test saving memory
save_result = save_user_memory.invoke({
    "memory_text": "I am developing LiveMind AI with GitHub MCP, Qdrant and MongoDB.",
    "category": "project"
})

print("\nSave result:")
print(save_result)

# Test retrieving memory
search_result = search_user_memories.invoke({
    "query": "LiveMind AI"
})

print("\nRetrieved memories:")
print(search_result)
