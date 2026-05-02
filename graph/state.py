from typing import List, TypedDict


class GraphState(TypedDict):

    """
    GraphState represents the state of the graph at a given point in time. It includes the question being asked, the generation of the graph,
     whether web search is enabled, and a list of documents that are relevant to the question.
    """
    question: str
    generation: str
    web_search: bool
    documents: List[str]