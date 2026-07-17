from __future__ import annotations

from typing import Any

from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

from rag.llm import get_llm
from rag.retrieval import build_retriever, initialize_seed_documents


def get_rag_chain() -> Any:
    """Construct the retrieval and generation chain used for Q&A."""
    initialize_seed_documents()

    llm = get_llm()
    retriever = build_retriever(k=3)

    system_prompt = """You are a helpful assistant for a data center operations team.
Use the retrieved context to answer the user's question.
If the context does not contain enough information, say that clearly.
Keep the answer concise and practical.

Context: {context}"""

    prompt = ChatPromptTemplate(
        [
            ("system", system_prompt),
            ("human", "{input}"),
        ]
    )

    document_chain = create_stuff_documents_chain(llm, prompt)
    return create_retrieval_chain(retriever, document_chain)


def ask_question(question: str) -> str:
    """Answer a question using the retrieval chain and return the answer text."""
    if not question or not question.strip():
        raise ValueError("The question cannot be empty.")

    rag_chain = get_rag_chain()
    response = rag_chain.invoke({"input": question})
    answer = response.get("answer") if isinstance(response, dict) else None
    if not answer:
        raise RuntimeError("The retrieval pipeline did not return an answer.")
    return str(answer)
