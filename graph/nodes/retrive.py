from typing import Any, Dict, List, TypedDict

from graph.state import GraphState
from retrieval.ingestion import retriever


def retrieve(state: GraphState) -> Dict[str, Any]:
    print("Retrieving relevant documents for the question...")
    print(state)
    retrieved_docs = retriever.invoke(state["question"])
    return {
        "documents": retrieved_docs,
        "question": state["question"],  #optional
    }
