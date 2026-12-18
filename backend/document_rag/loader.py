
from pathlib import Path
from pypdf import PdfReader


# Project document directory
DOCUMENTS_DIR = Path("data/documents")


def load_pdf(file_path):

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {file_path}"
        )

    if file_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    reader = PdfReader(str(file_path))

    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text and text.strip():

            extracted_pages.append({
                "page": page_number,
                "text": text.strip()
            })

    return extracted_pages


def load_all_pdfs():

    if not DOCUMENTS_DIR.exists():
        raise FileNotFoundError(
            f"Document directory not found: {DOCUMENTS_DIR}"
        )

    pdf_files = list(DOCUMENTS_DIR.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            "No PDF files found in data/documents."
        )

    all_documents = []

    for pdf_file in pdf_files:

        pages = load_pdf(pdf_file)

        for page in pages:
            all_documents.append({
                "source": pdf_file.name,
                "page": page["page"],
                "text": page["text"]
            })

    return all_documents


if __name__ == "__main__":

    documents = load_all_pdfs()

    print("\n========== PDF EXTRACTION ==========\n")
    print(f"Total pages extracted: {len(documents)}")

    for document in documents[:3]:

        print("\nSource:", document["source"])
        print("Page:", document["page"])
        print("Text preview:")
        print(document["text"][:500])
        print("-" * 60)
