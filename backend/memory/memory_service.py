
from pymongo import MongoClient
from datetime import datetime, timezone

# Local MongoDB connection
MONGO_URI = "mongodb://127.0.0.1:27017/"

client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=5000
)

# Select database and collection
db = client["livemind_memory"]
memory_collection = db["memories"]


def check_connection():
    """Verify MongoDB connection."""
    try:
        client.admin.command("ping")
        return True
    except Exception as error:
        print("MongoDB connection error:", error)
        return False


def save_memory(user_id, memory_text, category="general"):
    """Save a memory for a user."""

    memory = {
        "user_id": user_id,
        "memory": memory_text,
        "category": category,
        "created_at": datetime.now(timezone.utc),
        "updated_at": datetime.now(timezone.utc)
    }

    result = memory_collection.insert_one(memory)

    return str(result.inserted_id)


def get_memories(user_id, limit=20):
    """Retrieve recent memories belonging to a user."""

    memories = memory_collection.find(
        {"user_id": user_id}
    ).sort("created_at", -1).limit(limit)

    return list(memories)


def delete_memory(memory_id, user_id):
    """Delete a specific memory belonging to a user."""

    from bson import ObjectId

    result = memory_collection.delete_one({
        "_id": ObjectId(memory_id),
        "user_id": user_id
    })

    return result.deleted_count > 0


if __name__ == "__main__":

    print("\n========== LIVEMIND MEMORY SERVICE ==========")

    if check_connection():
        print("MongoDB connected successfully!")

        memory_id = save_memory(
            user_id="test_user",
            memory_text="I am building LiveMind AI using Python and LangGraph.",
            category="project"
        )

        print("Memory saved. ID:", memory_id)

        memories = get_memories("test_user")

        print("\nStored memories:")

        for memory in memories:
            print("-", memory["memory"])

    else:
        print("Could not connect to MongoDB.")

    client.close()
