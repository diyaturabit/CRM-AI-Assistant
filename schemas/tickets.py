from pydantic import BaseModel

from typing import Optional,Literal

class CreateTicketInput(BaseModel):
    email:str
    title:str
    priority:Literal["Low","Medium","High"]
    description:Optional[str]=None


class CreateTicketOutput(BaseModel):
    ticket_id:int
    message:str


class ViewTicketsOutput(BaseModel):
    company:str
    status: Optional[Literal["open", "Inprogress","closed"]] = None
    priority: Optional[Literal["Low", "Medium", "High"]] = None

class TicketItem(BaseModel):
    ticket_id: str
    title: str
    status: str
    priority: str

class ViewTicketOutput(BaseModel):
    tickets:list[TicketItem]