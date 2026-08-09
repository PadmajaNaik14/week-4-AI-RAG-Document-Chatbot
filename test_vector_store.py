from src.pdf_loader import load_pdfs
from src.text_splitter import split_documents
from src.vector_store import (
    create_vector_store,
    similarity_search
)

documents = load_pdfs(
    ["data/uploads/sample.pdf"]
)

chunks = split_documents(documents)

create_vector_store(chunks)

print("Vector database created.\n")

results = similarity_search(
    "What is Artificial Intelligence?"
)

print("Retrieved Chunks\n")

for i, doc in enumerate(results, start=1):
    print("=" * 50)
    print(f"Result {i}")
    print(doc.metadata)
    print(doc.page_content[:300])