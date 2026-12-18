
from backend.document_rag.retriever import search_documents
from backend.llm_service import get_llm


def answer_document_question(question):

    # Step 1: Retrieve relevant document chunks
    results = search_documents(question, top_k=4)

    if not results:
        return "I couldn't find relevant information in the uploaded documents."

    # Step 2: Prepare context with source information
    context = ""

    for index, result in enumerate(results, start=1):
        context += f"""
        Context {index}
        Source: {result['source']}
        Page: {result['page']}
        Content: {result['text']}
        """

    # Step 3: Prepare the prompt
    prompt = f"""
    You are LiveMind AI, an intelligent document question-answering assistant.

    Answer the user's question using ONLY the provided document context.

    Instructions:
    1. Give a clear and accurate answer.
    2. Do not invent information.
    3. If the context does not contain the answer, say so.
    4. Mention the source PDF and page number.
    5. Explain technical concepts in simple language.

    DOCUMENT CONTEXT:
    {context}

    USER QUESTION:
    {question}

    ANSWER:
    """

    # Step 4: Generate the answer using Gemini
    llm = get_llm()
    response = llm.invoke(prompt)

    if isinstance(response.content, list):
        return "\n".join(
            block["text"]
            for block in response.content
            if isinstance(block, dict) and block.get("type") == "text"
            )
    return response.content


if __name__ == "__main__":

    question = "What is zero-shot prompting?"

    print("\n========== LIVEMIND AI DOCUMENT RAG ==========")
    print("Question:", question)

    answer = answer_document_question(question)

    print("\nGenerated Answer:\n")
    print(answer)
