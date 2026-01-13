from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Todo API", version="1.0.0")

# Data Model
class Todo(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None
    completed: bool = False    

db: List[Todo] = []

# 1. POST 
@app.post("/todos", response_model=Todo, status_code=201) 
async def create_todo(todo: Todo):
    todo.id = len(db) + 1
    db.append(todo)
    return todo

@app.get("/todos", response_model=List[Todo])
async def get_all_todos():
    return db

# 2. GET 
@app.get("/todos/{todo_id}", response_model=Todo)
async def get_todo_by_id(todo_id: int): # Yahan :int lagaya
    for todo in db:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")
    
# 3. PUT 
@app.put("/todos/{todo_id}", response_model=Todo)
async def update_todo(todo_id: int, updated_todo: Todo): 
    for i, t in enumerate(db):
        if t.id == todo_id:
            updated_todo.id = todo_id 
            db[i] = updated_todo
            return updated_todo
    raise HTTPException(status_code=404, detail="Todo not found")

# 4. DELETE
@app.delete("/todos/{todo_id}", status_code=204)
async def delete_todo(todo_id: int):
    for i, t in enumerate(db):
        if t.id == todo_id:
            db.pop(i)
            return 
    raise HTTPException(status_code=404, detail="Todo not found")



