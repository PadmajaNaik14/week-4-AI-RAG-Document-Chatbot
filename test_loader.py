from src.pdf_loader import load_pdfs
from src.text_splitter import split_documents

pdfs = [
    "data/uploads/sample.pdf"
]

documents = load_pdfs(pdfs)

print(f"Pages Loaded: {len(documents)}")

chunks = split_documents(documents)

print(f"Chunks Created: {len(chunks)}")

print("\nFirst Chunk:\n")
print(chunks[0].page_content)

print("\nMetadata:")
print(chunks[0].metadata)