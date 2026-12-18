
from langchain_google_genai import ChatGoogleGenerativeAI
from backend.config import GEMINI_API_KEY


def get_llm():
    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY is missing in .env")

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.1-flash-lite",
        google_api_key=GEMINI_API_KEY,
        temperature=0.2
    )

    return llm


if __name__ == "__main__":
    llm = get_llm()

    response = llm.invoke(
        "Introduce yourself as the language model powering LiveMind AI."
    )

    print("\nGemini Response:")
    print(response.content)
