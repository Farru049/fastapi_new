from fastapi import FastAPI
from app.routers import Persons, dept

app = FastAPI()

app.include_router(Persons.router)
app.include_router(dept.router)

@app.get("/")
def read_root():
    return {"message": "Server is running successfully!"}
