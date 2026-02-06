from pydantic import BaseModel
from typing import Optional

class CreateCustomerInput(BaseModel):
    email:str
    name:str
    company:Optional[str]

class CreateCustomerOutput(BaseModel):
    customer_id:int
    message:str

class ViewCustomerInput(BaseModel):
    email: Optional[str] = None
    customer_id: Optional[str] = None


class ViewCustomerOutput(BaseModel):
    customer_id: str
    name: str
    email: str
    company: Optional[str] = None
    phone: Optional[str] = None
