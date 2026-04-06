from fastapi import FastAPI
from database import engine
from routers import user
from routers import record
from routers import dashboard
import models


app = FastAPI()

# Create tables
models.Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Backend running 🚀"}


app.include_router(user.router)
app.include_router(record.router)
app.include_router(dashboard.router)