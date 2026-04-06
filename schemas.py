from pydantic import BaseModel
from datetime import date

class UserCreate(BaseModel):
    name: str
    email: str
    role: str

class RecordCreate(BaseModel):
    user_id: int
    amount: float
    type: str
    category: str
    date: date
    notes: str
