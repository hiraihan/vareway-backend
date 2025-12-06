# app/main.py
from fastapi import FastAPI
from db.session import Base, engine
from models.user import User
from routers.auth import router as auth

app = FastAPI(title="FastAPI Auth Example")

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)


@app.get("/")
def read_root():
    return {"message": "FastAPI Auth with PostgreSQL & Docker"}
