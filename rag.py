from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_chroma import Chroma

from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.prompts import PromptTemplate

from langchain_core.runnables import (
    RunnableParallel,
    RunnableLambda,
    RunnablePassthrough
)

from langchain_core.output_parsers import StrOutputParser

load_dotenv()

def create_chain(pdf_path):

    # Load PDF
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    # Split documents
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(docs)

    # Embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Chroma Vector Database
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="chroma_db"
    )

    # Retriever
    retriever = vector_store.as_retriever(
        search_kwargs={"k": 5}
    )

    # Gemini
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash"
    )

    # Prompt
    prompt = PromptTemplate(
        template="""
You are an AI assistant helping users understand documents.

Use ONLY the provided context.

If the answer is not available, say:
"I don't have enough information in the document."

Context:
{context}

Question:
{question}

Answer:
""",
        input_variables=["context", "question"]
    )

    # Formatting documents
    def format_docs(docs):
        return "\n\n".join(
            doc.page_content
            for doc in docs
        )

    # LCEL Chain
    chain = (
        RunnableParallel(
            {
                "context":
                    retriever
                    | RunnableLambda(format_docs),

                "question":
                    RunnablePassthrough()
            }
        )
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain