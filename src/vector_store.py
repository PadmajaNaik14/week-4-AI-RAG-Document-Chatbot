import shutil
import os

from langchain_chroma import Chroma

from src.embeddings import get_embedding_model


DB_PATH = "chroma_db"


def create_vector_store(chunks):
    """
    Creates a new Chroma vector database from document chunks.
    """

    embeddings = get_embedding_model()

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=DB_PATH
    )

    return vector_store


def load_vector_store():
    """
    Loads an existing Chroma vector database.
    """

    embeddings = get_embedding_model()

    vector_store = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embeddings
    )

    return vector_store


def similarity_search(query, k=4):
    """
    Returns the top-k most relevant document chunks.
    """

    vector_store = load_vector_store()

    results = vector_store.similarity_search(
        query=query,
        k=k
    )

    return results


def clear_vector_store():
    """
    Deletes the Chroma database.
    """

    if os.path.exists(DB_PATH):
        shutil.rmtree(DB_PATH)