from pydantic import BaseModel
from datetime import date

class TodoBase(BaseModel):
    title: str
    due_date: date | None = None


class TodoCreate(TodoBase):
    pass

class TodoResponse(TodoBase):
    id: int
    done: bool = False

    class Config:
        orm_mode = True

class CalcPowCreate(BaseModel):
    input: int

class CalcPowResponse(BaseModel):
    ans: int