# Data Center RAG Application

This project wraps an existing LangChain RAG pipeline in a production-style FastAPI application with file uploads and a small React frontend.

## Run the backend

```bash
uvicorn app:app --reload
```

## Run the frontend

Open the file in a browser or serve it with a simple static server:

```bash
python -m http.server 3000 --directory frontend
```

Then visit http://127.0.0.1:3000/
# DataCenter-RAG
