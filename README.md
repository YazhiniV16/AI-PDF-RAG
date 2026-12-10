
# AI PDF RAG - Document Question Answering System

## Project Overview

AI PDF RAG is a document question-answering application that allows users to upload PDF documents and ask questions based on their content.

The application uses Retrieval Augmented Generation (RAG) to retrieve relevant information from uploaded documents and generate context-based answers using an AI language model.

## Features

- Upload PDF documents.
- Extract text from PDF files.
- Split extracted text into smaller chunks.
- Generate embeddings for document content.
- Retrieve relevant information based on user questions.
- Generate answers using a Large Language Model.
- Interactive interface built with Streamlit.

## Technologies Used

- Python
- Streamlit
- Ollama
- LangChain (if used)
- FAISS (if used)
- PDF processing libraries
- Retrieval Augmented Generation (RAG)

## Project Structure

```text
AI_PDF_RAG/
│
├── data/
│   └── uploads/
│
├── src/
│   ├── __init__.py
│   └── pdf_processor.py
│
├── app.py
├── test_pdf.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-PDF-RAG.git
cd AI-PDF-RAG
```

### 2. Create a virtual environment

```bash
py -3.12 -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

## Learning Objectives

- Understand Retrieval Augmented Generation.
- Learn PDF text extraction.
- Understand document chunking and embeddings.
- Learn semantic search and vector databases.
- Build a practical Generative AI application.

## Future Improvements

- Support multiple PDF documents.
- Improve retrieval accuracy.
- Add chat history.
- Add document summarization.
- Improve answer generation.

## Author

Data Engineer | Python | SQL | AWS | Generative AI
