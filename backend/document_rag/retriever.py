
from qdrant_client import QdrantClient

from backend.document_rag.embeddings import generate_embeddings
from backend.document_rag.vector_store import (
    QDRANT_PATH,
    COLLECTION_NAME
)


def search_documents(question, top_k=3):

    # Connect to the existing local Qdrant database
    client = QdrantClient(path=str(QDRANT_PATH))

    # Convert question into an embedding
    question_vector = generate_embeddings([question])[0]

    # Search for similar document vectors
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=question_vector.tolist(),
        limit=top_k,
        with_payload=True
    ).points

    client.close()

    retrieved_chunks = []

    for result in results:
        retrieved_chunks.append({
            "score": result.score,
            "text": result.payload["text"],
            "source": result.payload["source"],
            "page": result.payload["page"],
            "chunk": result.payload["chunk"]
        })

    return retrieved_chunks


if __name__ == "__main__":

    question = "What is zero-shot prompting?"

    results = search_documents(question)

    print("\n========== SEMANTIC SEARCH RESULTS ==========")
    print("Question:", question)

    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Similarity score:", round(result["score"], 4))
        print("Source:", result["source"])
        print("Page:", result["page"])
        print("Text:")
        print(result["text"][:500])
        print("-" * 60)
