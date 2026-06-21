import os
import streamlit as st
from rag import create_chain

st.set_page_config(
    page_title="RAG PDF Chatbot",
    page_icon="📄"
)

st.title("📄 RAG PDF Chatbot")

# Create uploads folder if it doesn't exist
os.makedirs("uploads", exist_ok=True)

uploaded_file = st.file_uploader(
    "Upload a PDF",
    type="pdf"
)

if uploaded_file:

    path = os.path.join(
        "uploads",
        uploaded_file.name
    )

    with open(path, "wb") as f:
        f.write(
            uploaded_file.getbuffer()
        )

    st.success(
        "PDF uploaded successfully!"
    )

    # Process new PDF only once
    if (
        "current_file" not in st.session_state
        or st.session_state.current_file != uploaded_file.name
    ):

        with st.spinner(
            "Processing PDF..."
        ):

            st.session_state.chain = (
                create_chain(path)
            )

            st.session_state.current_file = (
                uploaded_file.name
            )

        st.success(
            "Document ready for questions!"
        )

question = st.chat_input(
    "Ask something about the document..."
)

if question:

    with st.chat_message("user"):
        st.write(question)

    if "chain" not in st.session_state:

        with st.chat_message("assistant"):
            st.error(
                "Please upload a PDF first."
            )

    else:

        answer = (
            st.session_state.chain.invoke(
                question
            )
        )

        with st.chat_message("assistant"):
            st.write(answer)