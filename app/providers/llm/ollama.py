from pathlib import Path
from openai import OpenAI
from app.config import OLLAMA_MODEL

SYSTEM_PROMPT = (Path(__file__).parent / "prompt.md").read_text(encoding="utf-8")

client = OpenAI(base_url="http://localhost:11434/v1/", api_key="ollama")


def getLLMResponse(markdown: str):
    response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": markdown},
        ],
        model=OLLAMA_MODEL,
        response_format={"type": "json_object"},
        temperature=0.1,
    )
    print(response.choices[0].message.content)
    data = response.choices[0].message.content
    return data