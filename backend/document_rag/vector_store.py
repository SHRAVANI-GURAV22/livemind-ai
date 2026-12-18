
from pathlib import Path
from uuid import uuid4

from qdrant_client import QdrantClient, models

from backend.document_rag.loader import load_all_pdfs
from backend.document_rag.chunker import create_chunks
from backend.document_rag.embeddings import generate_embeddings


# Store Qdrant data locally inside the project
QDRANT_PATH = Path("data/qdrant_db")
COLLECTION_NAME = "livemind_documents"
VECTOR_SIZE = 384


def create_vector_store():
    QDRANT_PATH.mkdir(parents=True, exist_ok=True)

    client = QdrantClient(path=str(QDRANT_PATH))

    # Create the collection if it does not already exist
    if not client.collection_exists(COLLECTION_NAME):
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(
                size=VECTOR_SIZE,
                distance=models.Distance.COSINE
            )
        )
        print("Qdrant collection created!")

    return client


def store_documents():
    print("\nLoading documents...")
    documents = load_all_pdfs()

    print("Creating chunks...")
    chunks = create_chunks(documents)

    print("Generating embeddings...")
    texts = [chunk["text"] for chunk in chunks]
    embeddings = generate_embeddings(texts)

    print("\nConnecting to Qdrant...")
    client = create_vector_store()

    points = []

    for chunk, embedding in zip(chunks, embeddings):
        points.append(
            models.PointStruct(
                id=str(uuid4()),
                vector=embedding.tolist(),
                payload={
                    "text": chunk["text"],
                    **chunk["metadata"]
                }
            )
        )

    print("Uploading vectors...")
    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print("\n========== QDRANT STORAGE ==========")
    print("Documents loaded:", len(documents))
    print("Chunks stored:", len(points))
    print("Vector dimensions:", VECTOR_SIZE)

    collection_info = client.get_collection(COLLECTION_NAME)
    print("Vectors in Qdrant:", collection_info.points_count)

    client.close()


if __name__ == "__main__":
    store_documents()
