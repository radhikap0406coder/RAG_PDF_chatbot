# RAG PDF Chatbot

A Retrieval-Augmented Generation (RAG) based PDF Question Answering system that allows users to upload PDF documents and ask questions about their contents.

---

# Features

- Upload any text-based PDF.
- Ask questions about the uploaded document.
- Context-aware question answering.
- Chroma vector database for retrieval.
- HuggingFace embeddings for semantic search.
- Gemini LLM for answer generation.
- Streamlit user interface.
- Prevents hallucination by answering only from document context.

---

# Supported Documents

- College Notes
- Research Papers
- Company Reports
- Technical Documentation
- Books
- User Manuals
- Study Material
- Resumes

---

# Tech Stack

- Python
- Streamlit
- LangChain
- Chroma DB
- HuggingFace Embeddings
- Google Gemini
- PyPDF
- Sentence Transformers

---

# Project Architecture

```text
User Uploads PDF
        │
        ▼
PyPDFLoader
        │
        ▼
Text Splitting
        │
        ▼
Embeddings
        │
        ▼
Chroma Vector Database
        │
        ▼
Retriever
        │
        ▼
Gemini LLM
        │
        ▼
Answer Generation
```

---

# Project Structure

```text
pdf_chatbot/
│
├── app.py
├── rag.py
├── requirements.txt
├── README.md
├── .env
│
├── uploads/
└── chroma_db/
```

---

# Installation

## Clone the Repository

```bash
git clone https://github.com/your-username/pdf-chatbot.git
cd pdf-chatbot
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment (Git Bash)

```bash
source venv/Scripts/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Create .env File

```env
GOOGLE_API_KEY=your_api_key
```

## Run the Application

```bash
streamlit run app.py
```

---

# Example Questions

- What is machine learning?
- Explain supervised learning.
- Summarize chapter 3.
- What are the main findings?
- What skills are mentioned?

---

# Limitations

- Supports only text-based PDFs.
- Does not support scanned PDFs.
- Does not support handwritten documents.
- Answers are generated only from document content.

---

# Future Improvements

- OCR support
- Multiple PDF support
- Chat history
- Source citations
- Conversational memory

---

# Author

**Radhika Patel**  
B.Tech CSE (AI/ML)  
IPS Academy, Indore