import os

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

from src.vector_store import similarity_search

load_dotenv()


def get_llm():
    """
    Returns the Gemini LLM.
    """

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found.")

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.3
    )

    return llm


def ask_question(question,history):
    """
    Retrieves relevant document chunks and generates an answer.
    """

    docs = similarity_search(question, k=4)

    if not docs:
        return {
            "answer": "I couldn't find relevant information in the uploaded documents.",
            "sources": []
        }

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    prompt = PromptTemplate.from_template(
        """
You are a helpful AI assistant.

Answer ONLY using the provided document context.

If the answer is not found in the context, say:

"I couldn't find that information in the uploaded documents."

Context:
{context}

Question:
{question}

Answer:
"""
    )

    llm = get_llm()

    chain = prompt | llm

    response = chain.invoke(
        {
            "context": context,
            "question": question
        }
    )

    sources = []

    for doc in docs:
        sources.append(
            {
                "source": os.path.basename(
                    doc.metadata.get("source", "")
                ),
                "page": doc.metadata.get("page", 0) + 1
            }
        )

    return {
        "answer": response.content,
        "sources": sources
    }