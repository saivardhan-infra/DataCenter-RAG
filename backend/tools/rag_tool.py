from langchain_core.tools import tool

from rag.pipeline import ask_question


@tool
def rag_search(question: str) -> str:
    """
    Search the EPC project documents using the RAG pipeline.
    """

    print("=" * 50)
    print("RAG TOOL CALLED")
    print(question)
    print("=" * 50)


    result = ask_question(question)


    return result["answer"]