from fastapi import FastAPI
from api.routers import todo
from api.db import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(todo.router)

@app.get("/")
async def read_root():
    return {"Hello": "World"}