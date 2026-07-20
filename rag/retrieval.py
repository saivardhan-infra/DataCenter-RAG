from __future__ import annotations

from pathlib import Path
from typing import Any, List

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_core.documents import Document
#from langchain_huggingface import HuggingFaceEmbeddings

from rag.ingestion import DATA_DIR, PERSIST_DIR, get_embeddings, split_documents, load_documents_from_file

load_dotenv()


def get_vectorstore() -> Chroma:
    """Return a persistent Chroma vector store connected to the project database."""
    embedding_model = get_embeddings()
    return Chroma(
        collection_name="data_center_rag",
        embedding_function=embedding_model,
        persist_directory=str(PERSIST_DIR),
        create_collection_if_not_exists=True,
    )


def add_documents_to_vectorstore(documents: List[Document]) -> int:
    """Add document chunks to the persistent Chroma vector store."""
    vectorstore = get_vectorstore()
    vectorstore.add_documents(documents)
    return len(documents)


def initialize_seed_documents() -> int:
    """Index the existing project documents if the vector store is still empty."""
    vectorstore = get_vectorstore()
    if vectorstore._collection.count() > 0:
        return int(vectorstore._collection.count())

    if not DATA_DIR.exists():
        return 0

    indexed_files = []
    for file_path in sorted(DATA_DIR.rglob("*.txt")):
        indexed_files.append(file_path)
    for file_path in sorted(DATA_DIR.rglob("*.pdf")):
        indexed_files.append(file_path)
    for file_path in sorted(DATA_DIR.rglob("*.docx")):
        indexed_files.append(file_path)

    all_chunks: List[Document] = []
    for file_path in indexed_files:
        try:
            documents = load_documents_from_file(file_path)
            all_chunks.extend(split_documents(documents))
        except Exception:
            continue

    if all_chunks:
        add_documents_to_vectorstore(all_chunks)
        return len(all_chunks)

    return 0


def build_retriever(k: int = 3) -> Any:
    """Create a retriever that searches the persisted vector store."""
    vectorstore = get_vectorstore()
    return vectorstore.as_retriever(search_kwargs={"k": k})
