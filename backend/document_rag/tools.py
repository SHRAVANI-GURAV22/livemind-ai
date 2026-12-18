
from langchain_core.tools import tool

from backend.document_rag.retriever import search_documents


@tool
def search_uploaded_documents(question: str) -> str:
    """
    Search uploaded PDF documents for information relevant to a question.
    Use this tool for questions about uploaded documents, concepts,
    definitions, explanations, and document-specific information.
    """

    results = search_documents(question, top_k=4)

    if not results:
        return "No relevant information found in uploaded documents."

    formatted_results = []

    for index, result in enumerate(results, start=1):
        formatted_results.append(
            f"""
Result {index}
Source: {result['source']}
Page: {result['page']}
Similarity: {result['score']:.4f}

Content:
{result['text']}
"""
        )

    return "\n".join(formatted_results)


# Tools exposed to the LangGraph agent
document_tools = [search_uploaded_documents]


if __name__ == "__main__":

    question = "What is zero-shot prompting?"

    result = search_uploaded_documents.invoke({
        "question": question
    })

    print("\n========== DOCUMENT TOOL TEST ==========")
    print("Question:", question)
    print(result)
