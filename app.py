import os
import shutil
import hashlib

import streamlit as st

from src.pdf_loader import load_pdfs
from src.text_splitter import split_documents
from src.vector_store import (
    create_vector_store,
    clear_vector_store
)
from src.rag_chatbot import ask_question


UPLOAD_DIR = "data/uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="RAG Document Chat",
    page_icon="📄",
    layout="centered"
)
st.markdown(
    """
    <style>
    .stApp {
        background: #ffffff;
        color: #171717;
    }

    .block-container {
        max-width: 820px;
        padding-top: 3.5rem;
        padding-bottom: 4rem;
    }

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    .app-title {
        font-size: 2rem;
        font-weight: 650;
        letter-spacing: -0.035em;
        color: #111111;
        margin-bottom: 0.3rem;
    }

    .app-subtitle {
        color: #737373;
        font-size: 0.95rem;
        margin-bottom: 2.8rem;
    }


    .section-title {
        font-size: 0.72rem;
        font-weight: 650;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        color: #737373;
        margin-top: 1.5rem;
        margin-bottom: 0.9rem;
    }

    .document-row {
        display: flex;
        align-items: center;
        gap: 12px;

        padding: 12px 14px;

        background: #ffffff;

        border: 1px solid #e5e5e5;

        border-radius: 7px;

        margin-bottom: 8px;

        transition: border-color 0.15s ease;
    }

    .document-row:hover {
        border-color: #cfcfcf;
    }

    .document-icon {
        font-size: 1rem;
        filter: grayscale(100%);
    }

    .document-name {
        color: #333333;
        font-size: 0.9rem;
    }

    .divider {
        height: 1px;
        background: #eeeeee;
        margin: 2.2rem 0;
    }
    .user-label,
    .assistant-label {

        font-size: 0.68rem;

        font-weight: 650;

        color: #737373;

        text-transform: uppercase;

        letter-spacing: 0.09em;

        margin-bottom: 0.45rem;
    }

    .assistant-label {
        margin-top: 1.8rem;
    }

    [data-testid="stMarkdownContainer"] p {
        color: #242424;
        line-height: 1.65;
    }

    [data-testid="stFileUploader"] {

        background: #ffffff;

        border: 1px dashed #d4d4d4;

        border-radius: 8px;

        padding: 8px;

    }

    [data-testid="stFileUploader"]:hover {
        border-color: #a3a3a3;
    }


    /* Remove uploader colored elements */

    [data-testid="stFileUploaderDropzone"] {
        background: #ffffff !important;
        border: none !important;
    }
    .stButton > button {

        background: #ffffff !important;

        color: #222222 !important;

        border: 1px solid #d4d4d4 !important;

        border-radius: 7px !important;

        font-size: 0.85rem;

        font-weight: 500;

        box-shadow: none !important;

        transition:
            background 0.15s ease,
            border-color 0.15s ease;

    }

    .stButton > button:hover {

        background: #f7f7f7 !important;

        border-color: #a3a3a3 !important;

        color: #111111 !important;

    }

    .stButton > button:focus {

        box-shadow: none !important;

        outline: none !important;

    }
    [data-testid="stChatInput"] {

        background: #ffffff;

    }

    [data-testid="stChatInput"] textarea {

        background: #ffffff !important;

        color: #222222 !important;

        border: 1px solid #d4d4d4 !important;

        border-radius: 8px !important;

    }

    [data-testid="stChatInput"] textarea:focus {

        border-color: #999999 !important;

        box-shadow: none !important;

    }

    [data-testid="stChatInput"] button {

        background: #222222 !important;

        color: #ffffff !important;

        border: none !important;

    }

    [data-testid="stChatInput"] button:hover {

        background: #000000 !important;

    }
    [data-testid="stAlert"] {

        background: #f7f7f7 !important;

        color: #333333 !important;

        border: 1px solid #e5e5e5 !important;

        border-radius: 7px !important;

    }

    *:focus {

        outline-color: #999999 !important;

    }

    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# Session state
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "documents" not in st.session_state:
    st.session_state.documents = []

if "processed_signature" not in st.session_state:
    st.session_state.processed_signature = None


# --------------------------------------------------
# Header
# --------------------------------------------------

st.markdown(
    '<div class="app-title">RAG Document Chat</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="app-subtitle">'
    'Ask questions about the information contained in your documents.'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# Documents
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Documents</div>',
    unsafe_allow_html=True
)


uploaded_files = st.file_uploader(
    "Add PDF documents",
    type=["pdf"],
    accept_multiple_files=True,
    label_visibility="collapsed"
)

if uploaded_files:

    # Create a unique signature based on uploaded files
    signature_data = []

    for file in uploaded_files:

        file_bytes = file.getvalue()

        file_hash = hashlib.md5(
            file_bytes
        ).hexdigest()

        signature_data.append(
            f"{file.name}:{file_hash}"
        )

    current_signature = "|".join(
        sorted(signature_data)
    )


    if (
        current_signature
        != st.session_state.processed_signature
    ):

        try:

            with st.spinner(
                "Processing your documents..."
            ):

                # Remove previous uploaded files

                if os.path.exists(UPLOAD_DIR):

                    shutil.rmtree(
                        UPLOAD_DIR
                    )

                os.makedirs(
                    UPLOAD_DIR,
                    exist_ok=True
                )


                pdf_paths = []


                # Save uploaded PDFs

                for file in uploaded_files:

                    save_path = os.path.join(
                        UPLOAD_DIR,
                        file.name
                    )

                    with open(
                        save_path,
                        "wb"
                    ) as f:

                        f.write(
                            file.getbuffer()
                        )

                    pdf_paths.append(
                        save_path
                    )


                # Extract PDF text

                documents = load_pdfs(
                    pdf_paths
                )


                if not documents:

                    st.error(
                        "No readable text was found "
                        "in the uploaded PDF."
                    )

                    st.stop()


                # Split text into chunks

                chunks = split_documents(
                    documents
                )


                if not chunks:

                    st.error(
                        "The PDF could not be "
                        "converted into text chunks."
                    )

                    st.stop()


                # Remove old vector database

                clear_vector_store()


                # Create new vector database

                create_vector_store(
                    chunks
                )


                # Update session state

                st.session_state.documents = [
                    file.name
                    for file in uploaded_files
                ]

                st.session_state.processed_signature = (
                    current_signature
                )

                # New documents = new conversation

                st.session_state.messages = []


            st.success(
                "Documents processed successfully."
            )


        except Exception as e:

            st.error(
                f"Could not process the documents: {e}"
            )


for name in st.session_state.documents:

    st.markdown(
        f"""
        <div class="document-row">
            <div class="document-icon">📄</div>
            <div class="document-name">{name}</div>
        </div>
        """,
        unsafe_allow_html=True
    )
st.markdown(
    '<div class="divider"></div>',
    unsafe_allow_html=True
)


st.markdown(
    '<div class="section-title">Conversation</div>',
    unsafe_allow_html=True
)


for message in st.session_state.messages:

    if message["role"] == "user":

        st.markdown(
            '<div class="user-label">You</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            message["content"]
        )

    else:

        st.markdown(
            '<div class="assistant-label">Assistant</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            message["content"]
        )


question = st.chat_input(
    "Ask a question about your documents..."
)


if question:

    # Store user message

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )


    try:

        with st.spinner(
            "Searching your documents..."
        ):

            result = ask_question(
                question,
                st.session_state.messages[:-1]
            )


        # Store assistant response

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": result["answer"]
            }
        )


        st.rerun()


    except Exception as e:

        st.error(
            f"Unable to answer the question: {e}"
        )

if st.session_state.messages:

    st.markdown(
        '<div class="divider"></div>',
        unsafe_allow_html=True
    )

    if st.button(
        "Clear conversation",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.rerun()
