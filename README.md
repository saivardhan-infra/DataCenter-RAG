# 🚀 DataCenter-RAG  
## AI EPC Project Intelligence Platform

An AI-powered engineering document intelligence platform that uses **Retrieval Augmented Generation (RAG)** and **multi-agent architecture** to answer questions from EPC (Engineering, Procurement, and Construction) project documents.

The platform allows users to upload engineering documents, automatically extract knowledge, store it in a vector database, and interact with specialized AI agents for project intelligence.

---

# 📌 Overview

Large-scale EPC projects contain huge amounts of unstructured information:

- Engineering documents
- SOPs
- Incident reports
- Compliance documents
- Commissioning procedures
- Project schedules

Finding relevant information manually is slow and error-prone.

**DataCenter-RAG solves this problem by combining:**

- Large Language Models (LLMs)
- Retrieval Augmented Generation
- Vector Search
- LangGraph Agents
- Document Intelligence

---

# ✨ Features

## 📄 Intelligent Document Upload

- Upload engineering documents (PDF/DOCX/TXT)
- Automatic document processing
- Text extraction
- Semantic chunking
- Embedding generation


## 🔍 RAG-Based Question Answering

The system answers questions only from uploaded project documents.

Pipeline:


Document
|
↓
Loader
|
↓
Text Splitter
|
↓
Embeddings
|
↓
ChromaDB
|
↓
Retriever
|
↓
LLM Response


---

# 🤖 Multi-Agent Architecture

The platform uses a supervisor-based agent architecture.

                User
                 |
                 ↓
          Supervisor Agent
                 |
    --------------------------------
    |              |              |
    ↓              ↓              ↓

QA Agent Compliance Agent Schedule Agent
| | |
--------------------------------
|
↓
RAG Tool
|
↓
ChromaDB


## Available Agents

### 🔹 QA Agent
Handles general project questions.

### 🔹 Compliance Agent
Handles compliance and regulatory questions.

### 🔹 Schedule Agent
Handles project timeline and planning information.

### 🔹 Commissioning Agent
Handles commissioning procedures.

---

# 🏗️ System Architecture

             React Frontend
                   |
                   |
                   ↓
             FastAPI Backend
                   |
      ----------------------------
      |                          |
      ↓                          ↓
Upload API                  Chat API
      |                          |
      ↓                          ↓

Document Processing Supervisor Agent
| |
↓ -------------------------
ChromaDB | | |
↓ ↓ ↓
QA Compliance Schedule
|
↓
RAG Tool
|
↓
Vector Search
|
↓
LLM


---

# 🛠️ Tech Stack

## Frontend

- React.js
- Vite
- JavaScript
- HTML/CSS


## Backend

- FastAPI
- Python
- REST APIs


## AI / RAG

- LangChain
- LangGraph
- HuggingFace Embeddings
- ChromaDB
- Retrieval Augmented Generation


## LLM

- Ollama
- Local LLM models


## Document Processing

- PyPDFLoader
- Docx2txtLoader
- TextLoader
- RecursiveCharacterTextSplitter


---

# 📂 Project Structure


DataCenter-RAG/

├── backend/
│ ├── agents/
│ │ ├── compliance/
│ │ ├── qa/
│ │ ├── schedule/
│ │ └── supervisor/
│ │
│ ├── app/
│ │ └── api/
│ │
│ ├── tools/
│ │ └── rag_tool.py
│ │
│ └── schemas/
│
├── rag/
│ ├── ingestion.py
│ ├── retrieval.py
│ ├── pipeline.py
│ └── llm.py
│
├── frontend/
│ ├── src/
│ └── package.json
│
├── requirements.txt
├── README.md
└── .gitignore


---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/DataCenter-RAG.git

cd DataCenter-RAG
Backend Setup

Create virtual environment:

python -m venv .venv

Activate:

Windows:

.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Run backend:

uvicorn backend.app.main:app --reload --port 8000

Backend runs at:

http://localhost:8000

Swagger API:

http://localhost:8000/docs
Frontend Setup

Navigate:

cd frontend

Install packages:

npm install

Run:

npm run dev

Frontend:

http://localhost:3000
🔄 Application Workflow
1. Upload Document

User uploads:

PDF
 |
 ↓
FastAPI Upload API
 |
 ↓
Document Loader
 |
 ↓
Text Chunking
 |
 ↓
Embedding Model
 |
 ↓
ChromaDB
2. Ask Question

Example:

How to handle a server outage incident?

Flow:

Question
   |
   ↓
Supervisor Agent
   |
   ↓
Specialized Agent
   |
   ↓
RAG Tool
   |
   ↓
Vector Retrieval
   |
   ↓
Context + LLM
   |
   ↓
Answer
📸 Screenshots

(Add screenshots here)

Upload Document

AI Response

🔐 Security Notes

The following files are excluded:

.env
uploads/
chroma_db/
.venv/
node_modules/

Sensitive information and generated vector databases are not committed.

🚀 Future Enhancements
Docker containerization
Kubernetes deployment
AWS deployment
Prometheus monitoring
User authentication
Document management dashboard
Source citation display
Multi-project knowledge bases
👨‍💻 Author

Karri Sai Vardhan
