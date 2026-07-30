from sqlalchemy import Column, Integer, String, Boolean
from api.db import Base

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(length=1024))
    done = Column(Boolean, default=False)