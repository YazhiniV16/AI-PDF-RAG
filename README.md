# 📚 AI PDF RAG – Intelligent Document Question Answering System

An AI-powered application that allows users to upload PDF documents, ask questions in natural language, and receive answers based on the document content using Retrieval-Augmented Generation (RAG).

## 🚀 Project Overview

Working with lengthy PDF documents can make it difficult to find specific information quickly.

To address this, I developed **AI PDF RAG**, a Python-based application that combines document processing, semantic search, vector storage, and Large Language Models (LLMs) to make document interaction easier.

Users can upload multiple PDF documents, select a document, ask questions, generate summaries, and explore information through an interactive Streamlit interface.

The application uses a RAG pipeline to retrieve relevant document content before generating answers, helping keep responses grounded in the uploaded documents.

## ✨ Key Features

- **Multiple PDF Uploads:** Upload and process multiple PDF documents through the application.
- **PDF Text Extraction:** Extract text from PDF documents using PyMuPDF.
- **Document Chunking:** Split extracted text into smaller chunks with overlapping content for better retrieval.
- **Embedding Generation:** Convert text chunks into numerical vector representations using Sentence Transformers.
- **Vector Database:** Store document embeddings and metadata in ChromaDB.
- **Semantic Search:** Retrieve relevant document content based on the meaning of user questions.
- **AI-Powered Question Answering:** Generate context-based responses using the Qwen 2.5 language model through Ollama.
- **Source References:** Display the source PDF filename and page numbers used to generate answers.
- **Document Dashboard:** View uploaded PDF count, total pages, and total chunks.
- **Document Summarization:** Generate and download summaries of uploaded documents.
- **Suggested Questions:** Use predefined questions to explore document content.
- **Chat History:** Maintain conversation history for individual documents during the application session.

##Screenshots

![Application Dashboard](Screenshots/Application_Dashboard.png)
![Application Dashboard](Screenshots/Uploaded_Documents.png)
![Application Dashboard](Screenshots/Questioning&Answering.png)
![Application Dashboard](Screenshots/Document_Generation.png)


## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| PDF Processing | PyMuPDF |
| Embedding Model | Sentence Transformers |
| Embedding Model Name | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Large Language Model | Qwen 2.5 (3B) |
| LLM Integration | Ollama |
| Core Concepts | RAG, Semantic Search, Vector Embeddings |

## ⚙️ Application Workflow

The application follows a Retrieval-Augmented Generation workflow consisting of two major stages.

### 1. Document Ingestion

1. Users upload PDF documents through Streamlit.
2. PyMuPDF extracts text from each page.
3. Extracted text is divided into smaller chunks.
4. Sentence Transformers generates embeddings for each chunk.
5. ChromaDB stores the embeddings along with document metadata, including document ID, filename, and page number.

### 2. Question Answering

1. The user selects an uploaded PDF and enters a question.
2. The question is converted into an embedding using the same embedding model.
3. ChromaDB performs similarity search to retrieve the most relevant document chunks.
4. Retrieved chunks are combined to create the context.
5. The context and question are passed to the Qwen 2.5 model through Ollama.
6. The LLM generates an answer based on the retrieved document content.
7. The application displays the answer along with relevant source page references.

## 🏗️ RAG Architecture

```text
             PDF Upload
                  |
                  v
          Text Extraction
             (PyMuPDF)
                  |
                  v
            Text Chunking
          (500 characters,
           100 overlap)
                  |
                  v
         Embedding Generation
       (Sentence Transformers)
                  |
                  v
           ChromaDB Storage
                  |
                  |
             User Question
                  |
                  v
          Query Embedding
                  |
                  v
          Semantic Search
             (ChromaDB)
                  |
                  v
         Relevant Text Chunks
                  |
                  v
          Context Generation
                  |
                  v
           Qwen 2.5 LLM
              (Ollama)
                  |
                  v
          Context-Based Answer
                  |
                  v
          Streamlit Interface
```

## 📂 Project Structure

```text
AI-PDF-RAG/
│
├── .streamlit/
│
├── src/
│   ├── __init__.py
│   ├── document_processor.py
│   ├── embedding_generator.py
│   ├── llm.py
│   ├── pdf_processor.py
│   ├── rag_pipeline.py
│   ├── text_chunker.py
│   └── vector_store.py
│
├── data/
│   └── uploads/
│
├── app.py
├── ingest_pdf.py
├── requirements.txt
├── .gitignore
│
├── test_chunking.py
├── test_embeddings.py
├── test_llm.py
├── test_pdf.py
├── test_pdf_chunking.py
├── test_pdf_search.py
├── test_rag.py
├── test_similarity.py
├── test_vector_store.py
├── verify_vector_db.py
│
└── README.md
```

## 💻 Installation and Setup

Follow these steps to run the application locally.

### Prerequisites

- Python 3.12
- Git
- Ollama
- Qwen 2.5 (3B) model

### 1. Clone the repository

```bash
git clone https://github.com/YazhiniV16/AI-PDF-RAG.git
cd AI-PDF-RAG
```

### 2. Create a virtual environment

```bash
py -3.12 -m venv venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and configure Ollama

Download and install Ollama from:

https://ollama.com/

Pull the Qwen 2.5 model:

```bash
ollama pull qwen2.5:3b
```

Ensure Ollama is running before starting the application.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 📖 Key Learning Outcomes

Through this project, I gained practical experience in:

- Building an end-to-end Retrieval-Augmented Generation pipeline.
- Processing unstructured PDF documents using Python.
- Implementing text chunking and overlapping strategies.
- Generating vector embeddings using Sentence Transformers.
- Working with ChromaDB for vector storage and similarity search.
- Integrating locally hosted Large Language Models using Ollama.
- Building modular and reusable Python components.
- Developing interactive applications using Streamlit.
- Understanding how document retrieval and LLM generation work together.

## 🔮 Future Enhancements

- Improve retrieval accuracy using advanced retrieval strategies.
- Add persistent conversation history.
- Support additional document formats.
- Implement hybrid search using keyword and semantic retrieval.
- Deploy the application to a cloud platform.
- Add authentication and user-specific document management.

## 👩‍💻 Author

**Yazhini Vasu**

Data Engineer | Python | SQL | AWS | Generative AI

Interested in building data engineering solutions and AI-powered applications.

**GitHub:** https://github.com/YazhiniV16
