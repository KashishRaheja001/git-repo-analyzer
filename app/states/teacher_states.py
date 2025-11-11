from typing import TypedDict , List , Optional , Annotated , Dict , Any
from pydantic import BaseModel

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class GenerateTopic(TypedDict , total= False):
    topic : str
    messages : Annotated[List[BaseMessage] , add_messages]
    lessons : Dict[str , Any]
    user_level : str

class Levelblock(BaseModel):
    tittle : str 
    concepts: List[str]
    explanation: str
    examples: List[str]

class PractiseItem(BaseModel):
    kind : str 
    prompt: str 
    excpected_answer : Optional[str] =None

class Lesson(BaseModel):
    topic : str
    overview : str
    prerequisites : List[str]
    levels : List[Levelblock]
    practise : List[PractiseItem]
    pro_tips : List[str]
    summary : str 
    suggested_next : List[str]
    citations : Optional[List[str]] = None