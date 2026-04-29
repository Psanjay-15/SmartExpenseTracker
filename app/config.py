import os
from dotenv import load_dotenv

load_dotenv()

def _required(name: str) -> str:
    value = os.getenv(name)
    if value is None:
        raise RuntimeError(f"Required environment variable {name} is not set")
    return value

OLLAMA_MODEL = _required("OLLAMA_MODEL")
DATABASE_URL = _required("DATABASE_URL")