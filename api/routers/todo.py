from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from api.db import get_db
import api.cruds.todo as todo_crud
import api.schemas.todo as todo_schema

router = APIRouter()

@router.get("/todos", response_model=List[todo_schema.TodoResponse])
async def list_todos(db: Session = Depends(get_db)):
    return todo_crud.get_todos(db)

@router.post("/todos", response_model=todo_schema.TodoResponse)
async def create_todo(
    body: todo_schema.TodoCreate, db: Session = Depends(get_db)
):
    return todo_crud.create_todo(db, body)

from fastapi import HTTPException

# --- Todo更新の窓口 ---
@router.put("/todos/{todo_id}", response_model=todo_schema.TodoResponse)
async def update_todo(
    todo_id: int, body: todo_schema.TodoCreate, db: Session = Depends(get_db)
):
    todo = todo_crud.get_todo(db, todo_id=todo_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo_crud.update_todo(db, body, original=todo)

# --- Todo削除の窓口 ---
@router.delete("/todos/{todo_id}", response_model=None)
async def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = todo_crud.get_todo(db, todo_id=todo_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo_crud.delete_todo(db, original=todo)

# --- 完了マークをつける窓口 ---
@router.put("/todos/{todo_id}/done", response_model=todo_schema.TodoResponse)
async def update_todo_done(todo_id: int, db: Session = Depends(get_db)):
    todo = todo_crud.get_todo(db, todo_id=todo_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo_crud.update_done(db, original=todo)

# --- 完了マークを外す窓口 ---
@router.delete("/todos/{todo_id}/done", response_model=todo_schema.TodoResponse)
async def reset_todo_done(todo_id: int, db: Session = Depends(get_db)):
    todo = todo_crud.get_todo(db, todo_id=todo_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo_crud.reset_done(db, original=todo)

# --- 因数で渡された数字を２乗して返す ---
@router.post("/calc_pow", response_model=todo_schema.CalcPowResponse)
async def calc_pow(body:todo_schema.CalcPowCreate):
    return todo_schema.CalcPowResponse(ans=body.input ** 2)

# ---本日締め切りのTODOタスクの一覧を取得 ---
@router.get("/todos/due_today", response_model=list[todo_schema.TodoResponse])
async def list_todos_doe_today(db: Session = Depends(get_db)):
    return todo_crud.get_todos_due_today(db)