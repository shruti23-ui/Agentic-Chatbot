from typing_extensions import TypedDict,List
from langgraph.graph.message import add_messages


class State(TypedDict):
    """
    Represent the structure of the state used in graph
    """
    message: Annotated[List,add_messages]