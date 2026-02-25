from fastapi import FastAPI
from database import engine
from models import Base
from routers import computers

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Computer API")


app.include_router(computers.router)

@app.get("/")
def root():
    return {"message": "Computer API is running"}