from langchain_community.document_loaders import PyPDFLoader


def load_pdfs(pdf_paths):
    documents = []

    for path in pdf_paths:
        try:
            loader = PyPDFLoader(path)
            docs = loader.load()

            for doc in docs:
                text = doc.page_content.strip()

                if text:
                    documents.append(doc)

        except Exception as e:
            print(f"Error loading {path}: {e}")

    return documents