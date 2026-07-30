from pydantic import BaseModel

class TodoBase(BaseModel):
    title: str

class TodoCreate(TodoBase):
    pass

class TodoResponse(TodoBase):
    id: int
    done: bool = False

    class Config:
        orm_mode = True