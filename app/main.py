from fastapi import FastAPI

from app.api import router
from app.db import Base, engine
from app import models 

app = FastAPI(title="Habit Tracker")


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


app.include_router(router)


@app.get("/health")
def health():
    return {"status": "ok"}
