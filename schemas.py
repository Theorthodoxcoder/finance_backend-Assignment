from datetime import date
from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    role: str

class RecordCreate(BaseModel):
    amount: float
    type: str        # income / expense
    category: str
    date: date
    notes: str