import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import streamlit as st

from ingest import load_and_split_document
from embeddings import get_embedding_model
from vector_store import create_vector_store
from rag_pipeline import build_rag_chain


# ---------------------------
# Streamlit UI
# ---------------------------
st.set_page_config(page_title="AI Document Assistant", layout="centered")

st.title("📄 AI Document Assistant")
st.write("Upload a PDF and ask questions from it.")


# ---------------------------
# File upload
# ---------------------------
uploaded_file = st.file_uploader(
    "Upload a PDF file",
    type=["pdf"]
)

if uploaded_file:
    st.success("Document uploaded")

    # Load & split document
    with st.spinner("Reading and chunking document..."):
        documents = load_and_split_document(uploaded_file)

    # Create embeddings
    with st.spinner("Creating embeddings (local)..."):
        embeddings = get_embedding_model()
        vectorstore = create_vector_store(documents, embeddings)

    # Build RAG chain
    qa_chain = build_rag_chain(vectorstore)

    # Question input
    st.markdown("### Ask a question from the document")
    question = st.text_input(label="Question",
                             label_visibility="collapsed")


    if question:
        with st.spinner("Generating answer..."):
            response = qa_chain.invoke(question)

        st.markdown("### Answer")
        st.write(response)