from __future__ import annotations

import os
import uuid
from pathlib import Path
from typing import Any, List

from dotenv import load_dotenv
from fastapi import UploadFile
from langchain_community.document_loaders import Docx2txtLoader, PyPDFLoader, TextLoader
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parent.parent
UPLOAD_DIR = PROJECT_ROOT / "uploads"
PERSIST_DIR = PROJECT_ROOT / "chroma_db"
DATA_DIR = PROJECT_ROOT / "Data_center_RAG" / "data"
SUPPORTED_EXTENSIONS = {".txt", ".pdf", ".docx"}


def ensure_directories() -> None:
    """Create the directories required for file storage and vector persistence."""
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    PERSIST_DIR.mkdir(parents=True, exist_ok=True)


def validate_upload_file(file: UploadFile) -> str:
    """Validate that the uploaded file is supported and non-empty."""
    if not file.filename:
        raise ValueError("The uploaded file is missing a filename.")

    suffix = Path(file.filename).suffix.lower()
    if suffix not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported file type: {suffix}. Use TXT, PDF, or DOCX.")

    return suffix


def save_upload_file(file: UploadFile) -> Path:
    """Save the uploaded file to the uploads directory and return the path."""
    ensure_directories()
    suffix = Path(file.filename or "upload").suffix.lower()
    unique_name = f"{uuid.uuid4().hex}{suffix}"
    destination = UPLOAD_DIR / unique_name

    with destination.open("wb") as buffer:
        while True:
            chunk = file.file.read(1024 * 1024)
            if not chunk:
                break
            buffer.write(chunk)

    return destination


def load_documents_from_file(file_path: Path) -> List[Document]:
    """Load documents from a TXT, PDF, or DOCX file using LangChain loaders."""
    suffix = file_path.suffix.lower()

    if suffix == ".txt":
        loader = TextLoader(str(file_path), encoding="utf-8")
    elif suffix == ".pdf":
        loader = PyPDFLoader(str(file_path))
    elif suffix == ".docx":
        loader = Docx2txtLoader(str(file_path))
    else:
        raise ValueError(f"Unsupported file type: {suffix}")

    documents = loader.load()
    if not documents:
        raise ValueError("The uploaded file did not produce any readable content.")

    return documents


def split_documents(documents: List[Document]) -> List[Document]:
    """Split large documents into smaller chunks for embedding."""
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50, separators=[" "])
    return splitter.split_documents(documents)


def get_embeddings() -> HuggingFaceEmbeddings:
    """Create the embedding model used for vector generation."""
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


def process_uploaded_file(file: UploadFile) -> dict[str, Any]:
    """Save, parse, split, embed, and index a newly uploaded document."""
    validate_upload_file(file)
    saved_path = save_upload_file(file)

    documents = load_documents_from_file(saved_path)
    chunks = split_documents(documents)

    if not chunks:
        raise ValueError("The uploaded file did not contain any processable content.")

    from rag.retrieval import add_documents_to_vectorstore

    indexed_count = add_documents_to_vectorstore(chunks)

    return {
        "status": "success",
        "filename": saved_path.name,
        "original_filename": file.filename,
        "documents_added": indexed_count,
    }
