from fastapi import FastAPI
import models
from database import engine
from routers import employees, documents

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(employees.router)
app.include_router(documents.router)