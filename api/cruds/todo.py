from sqlalchemy.orm import Session
from api.models.todo import Todo
from api.schemas.todo import TodoCreate

def get_todos(db: Session):
    return db.query(Todo).all()

def create_todo(db: Session, todo_create: TodoCreate):
    db_todo = Todo(title=todo_create.title)
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

# --- Todoを1件取得する ---
def get_todo(db: Session, todo_id: int):
    return db.query(Todo).filter(Todo.id == todo_id).first()

# --- Todoを更新する ---
def update_todo(db: Session, todo_create: TodoCreate, original: Todo):
    original.title = todo_create.title
    db.add(original)
    db.commit()
    db.refresh(original)
    return original

# --- Todoを削除する ---
def delete_todo(db: Session, original: Todo):
    db.delete(original)
    db.commit()

# --- Todoを完了（done=True）にする ---
def update_done(db: Session, original: Todo):
    original.done = True
    db.add(original)
    db.commit()
    db.refresh(original)
    return original

# --- Todoの完了を解除（done=False）にする ---
def reset_done(db: Session, original: Todo):
    original.done = False
    db.add(original)
    db.commit()
    db.refresh(original)
    return original