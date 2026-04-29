from fastapi import FastAPI
from contextlib import asynccontextmanager
from sqlalchemy import text
from app.api.router import api_router
from app.db import Base, engine

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        print("Database connection successful")
    except Exception as e:
        print(f"Database connection failed: {e}")
        raise e
    Base.metadata.create_all(bind=engine)
    print("Server starting")
    yield
    print("Server shutting down")
    engine.dispose()
        
app = FastAPI(lifespan=lifespan)

@app.get("/")
def read_root():
    return {"Hello"}

app.include_router(api_router)