from __future__ import annotations

from typing import Any

from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate

from rag.llm import get_llm
from rag.retrieval import build_retriever, initialize_seed_documents


def get_rag_chain() -> Any:

    llm = get_llm()
    retriever = build_retriever(k=3)

    system_prompt = """
You are an AI EPC Project Intelligence Assistant.

You MUST answer ONLY from the retrieved context.

Rules:
- Never use your own knowledge.
- If the answer is not present in the retrieved documents, reply:
"The information is not available in the uploaded project documents."

Context:
{context}
"""

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{input}"),
        ]
    )

    document_chain = create_stuff_documents_chain(
        llm,
        prompt,
    )

    return create_retrieval_chain(
        retriever,
        document_chain,
    )


def retrieve_context(question: str) -> list[Document]:
    

    retriever = build_retriever(k=3)

    return retriever.invoke(question)


def ask_question(question: str) -> dict:

    rag_chain = get_rag_chain()

    response = rag_chain.invoke(
        {
            "input": question,
        }
    )

    print("\n========== RAG RESPONSE ==========")
    print(response)
    print("==================================\n")


    answer = response["answer"]


    sources = []

    for doc in response["context"]:
        sources.append(
            doc.metadata
        )


    return {
        "answer": answer,
        "sources": sources
    }