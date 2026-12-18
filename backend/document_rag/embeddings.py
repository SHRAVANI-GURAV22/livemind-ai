
from sentence_transformers import SentenceTransformer

# Load a lightweight, locally running embedding model
MODEL_NAME = "all-MiniLM-L6-v2"

print("Loading embedding model...")
embedding_model = SentenceTransformer(MODEL_NAME)
print("Embedding model loaded successfully!")


def generate_embeddings(texts):
    """
    Convert a list of text chunks into numerical vectors.
    """
    embeddings = embedding_model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    return embeddings


if __name__ == "__main__":
    sample_texts = [
        "What is prompt engineering?",
        "How do we write effective prompts?"
    ]

    vectors = generate_embeddings(sample_texts)

    print("\n========== EMBEDDING TEST ==========")
    print("Number of texts:", len(sample_texts))
    print("Embedding shape:", vectors.shape)
    print("Vector dimensions:", vectors.shape[1])
    print("First 5 values:", vectors[0][:5])
