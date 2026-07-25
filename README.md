# 📚 Research Paper Summarization AI

An AI-powered Research Paper Summarization system built using **Generative AI (GenAI), Large Language Models (LLMs), and Retrieval-Augmented Generation (RAG)**. The system helps students and researchers understand lengthy research papers by generating concise summaries and providing context-aware answers.

## ✨ Features

* User registration and authentication
* Research paper PDF upload
* Automatic PDF text extraction
* Document text chunking
* Text embedding generation
* Vector store for document retrieval
* AI-powered research paper summarization
* Retrieval-Augmented Generation (RAG)
* Context-aware question answering
* Chat with research papers
* User-friendly Streamlit interface
* Database management

## 🛠️ Technologies Used

* Python
* Generative AI (GenAI)
* Large Language Models (LLMs)
* Natural Language Processing (NLP)
* Retrieval-Augmented Generation (RAG)
* LangChain
* Embedding Models
* Vector Store
* FastAPI
* Streamlit
* SQLite
* SQLAlchemy
* PDF Processing Libraries
* Python-dotenv

## 🏗️ System Architecture

1. User uploads a research paper.
2. The frontend sends the PDF to the backend.
3. The PDF text is extracted and processed.
4. The extracted text is divided into smaller chunks.
5. Embeddings are generated from the text chunks.
6. Embeddings are stored in the Vector Store.
7. RAG retrieves relevant content from the research paper.
8. The retrieved information is provided to the LLM.
9. The LLM generates a summary or context-aware answer.
10. The result is displayed to the user.

## 🔄 Project Workflow

**Upload PDF → Extract Text → Text Chunking → Generate Embeddings → Store in Vector Store → RAG Retrieval → LLM Processing → Generate Summary/Answer → Display Result**

## 📂 Project Structure

```text
research_project/
│
├── app/
│   ├── database/
│   │   ├── db.py
│   │   └── models.py
│   │
│   ├── routes/
│   │   ├── auth.py
│   │   ├── chat.py
│   │   ├── summary.py
│   │   └── upload.py
│   │
│   ├── services/
│   │   ├── chunk_service.py
│   │   ├── embedding_service.py
│   │   ├── llm_service.py
│   │   ├── pdf_service.py
│   │   └── rag_service.py
│   │
│   ├── utils/
│   │   └── auth_utils.py
│   │
│   └── main.py
│
├── frontend/
│   └── streamlit_app.py
│
├── uploads/
├── vector_store/
├── .env
├── requirements.txt
└── research_paper.db
```

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/research-paper-summarization-ai.git
cd research_project
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/Mac:**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

### Start the Backend

```bash
python -m app.main
```

### Start the Streamlit Frontend

```bash
streamlit run frontend/streamlit_app.py
```

## 📊 Applications

* Academic Research
* Literature Review
* Research Paper Analysis
* Student Research
* Research Document Summarization
* Research Paper Question Answering
* Knowledge Extraction
* Academic Content Analysis

## 🔮 Future Enhancements

* Multi-language research paper summarization
* Research paper comparison
* Automatic citation extraction
* Literature review generation
* Research paper recommendation
* Voice-based interaction
* Research trend analysis
* Automatic presentation generation

## 👩‍💻 Author

**Gokavalasa Sumanjali**

B.Tech Computer Science and Engineering

**Artificial Intelligence & Machine Learning Enthusiast**
