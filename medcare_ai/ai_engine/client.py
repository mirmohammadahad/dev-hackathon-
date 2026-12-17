import os
from pathlib import Path
from anthropic import Anthropic
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
MODEL = "claude-sonnet-5-5"


def load_prompt(name):
    path = BASE_DIR / "ai_engine" / "prompts" / f"{name}.txt"
    return path.read_text(encoding="utf-8")


def ask_claude(messages, prompt_name, max_tokens=1000):
    response = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        system=load_prompt(prompt_name),
        messages=messages,
    )
    return response.content[0].text
