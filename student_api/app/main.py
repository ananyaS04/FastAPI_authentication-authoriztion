from fastapi import FastAPI

from .database import Base, engine
from . import models
from .routers import users, auth

app = FastAPI(
    title="Student Management API"
)

Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(auth.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management API"
    }