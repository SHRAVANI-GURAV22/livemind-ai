
from langchain_text_splitters import RecursiveCharacterTextSplitter

from backend.document_rag.loader import load_all_pdfs


def create_chunks(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = []

    for document in documents:

        page_chunks = text_splitter.split_text(
            document["text"]
        )

        for chunk_number, chunk_text in enumerate(
            page_chunks, start=1
        ):

            chunks.append({
                "text": chunk_text,
                "metadata": {
                    "source": document["source"],
                    "page": document["page"],
                    "chunk": chunk_number
                }
            })

    return chunks


if __name__ == "__main__":

    documents = load_all_pdfs()

    chunks = create_chunks(documents)

    print("\n========== DOCUMENT CHUNKING ==========\n")
    print("Total pages:", len(documents))
    print("Total chunks:", len(chunks))

    for index, chunk in enumerate(chunks[:3], start=1):

        print(f"\nChunk {index}")
        print("Metadata:", chunk["metadata"])
        print("Text preview:")
        print(chunk["text"][:300])
        print("-" * 60)

